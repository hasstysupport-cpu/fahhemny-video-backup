import base64, json, os, pathlib, subprocess, sys, wave, math
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
PUBLIC.mkdir(exist_ok=True)
episode = json.loads(pathlib.Path(sys.argv[1]).read_text())
scenes = episode.get("scenes", [])
if not 3 <= len(scenes) <= 8 or not episode.get("title") or not episode.get("sources"):
    raise SystemExit("Episode requires title, sources and 3–8 scenes")
for s in scenes:
    if not s.get("text") or not s.get("headline") or len(s["headline"]) > 45:
        raise SystemExit("Each scene requires text and a short headline")
narration = " ".join(s["text"] for s in scenes)
if len(narration) > 4500:
    raise SystemExit("Narration too long")
recording = episode.get("recording")
if "recording" in episode:
    import shutil, re, hashlib
    if not isinstance(recording, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}-[12]", recording):
        raise SystemExit("Invalid recording ID")
    folder = ROOT.parent / "short for YouTube" / "audio"
    source = (folder / recording / "narration-algieba.wav").resolve(strict=True)
    if folder.resolve() not in source.parents or hashlib.sha256(source.read_bytes()).hexdigest() != episode["wavSha256"]:
        raise SystemExit("Recording mismatch")
    shutil.copyfile(source, PUBLIC / "voice.wav")
    if episode.get("inserts"):
        from pauses import mix
        mix(PUBLIC / "voice.wav", episode["inserts"])
elif os.environ.get("MOCK_AUDIO"):
    import shutil
    shutil.copyfile(os.environ["MOCK_AUDIO"], PUBLIC / "voice.wav")
else:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not key:
        raise SystemExit("Missing GEMINI_API_KEY")
    request = {"model":"gemini-3.8-flash-tts","input":[{"type":"user_input","content":[{"type":"text","text":narration,"annotations":[{"type":"speech_metadata","style":"Warm deep male Saudi Gulf Arabic narrator, natural conversational documentary storytelling, clear and relaxed, no music."}]}]}],"response_format":{"type":"audio"},"generation_config":{"speech_config":[{"voice":"Algieba"}]}}
    proc = subprocess.run(["curl","--silent","--show-error","--max-time","180","--output","-","--write-out","\\n%{http_code}","-H","x-goog-api-key: " + key,"-H","Content-Type: application/json","--data-binary","@-","https://generativelanguage.googleapis.com/v1beta/interactions"],input=json.dumps(request,ensure_ascii=False).encode(),capture_output=True)
    if proc.returncode:
        raise SystemExit("Gemini request failed or timed out")
    body, status = proc.stdout.rsplit(b"\n",1)
    if status != b"200":
        raise SystemExit("Gemini HTTP " + status.decode())
    result = json.loads(body)
    parts = [base64.b64decode(c["data"]) for step in result.get("steps",[]) if step.get("type") == "model_output" for c in step.get("content",[]) if c.get("type") == "audio" and c.get("data")]
    raw = b"".join(parts)
    if not raw:
        raise SystemExit("Gemini returned no audio")
    if raw.startswith(b"RIFF"):
        (PUBLIC / "voice.wav").write_bytes(raw)
    else:
        with wave.open(str(PUBLIC / "voice.wav"),"wb") as w:
            w.setparams((1,2,24000,0,"NONE","not compressed")); w.writeframes(raw)
with wave.open(str(PUBLIC / "voice.wav"),"rb") as w:
    seconds = w.getnframes()/w.getframerate()
if not 3 <= seconds <= 180:
    raise SystemExit("Unexpected audio length")
duration = math.ceil(seconds * 30) + 12
if recording:
    if not 40 <= seconds <= 60: raise SystemExit("Unexpected duration")
    for i, scene in enumerate(scenes):
        lines = scene["lines"]
        if " ".join(line[1] for line in lines).split() != scene["text"].split():
            raise SystemExit("Narration and caption mismatch")
        start = round(lines[0][0]*30)
        end = round(scenes[i+1]["lines"][0][0]*30) if i+1<len(scenes) else duration
        if i == 0 and start != 0: raise SystemExit("Missing first frame")
        scene.update(start=start,frames=end-start)
        scene["captions"] = []
        for k,(when,words) in enumerate(lines):
            a=round(when*1000)
            b=round(lines[k+1][0]*1000) if k+1<len(lines) else round(end*1000/30)
            if b <= a or len(words)>42: raise SystemExit("Invalid cue: "+words)
            scene["captions"].append(dict(text=words,startMs=a,endMs=b,timestampMs=None,confidence=None))
weights = [max(1,len(s["text"].split())) for s in scenes]
total = sum(weights)
position = 0
prepared = []
for i,s in enumerate(scenes):
    end = duration if i == len(scenes)-1 else round(duration * sum(weights[:i+1])/total)
    if recording:
        prepared.append(s)
        continue
    if end <= position: raise SystemExit("Scene timing too short")
    prepared.append({"text":s["text"],"headline":s["headline"],"visual":s.get("visual", ["question","memory","habit","clock","choice"][i%5]),"start":position,"frames":end-position})
    position = end
(PUBLIC / "props.json").write_text(json.dumps({"title":episode["title"],"duration":duration,"scenes":prepared},ensure_ascii=False))
(ROOT / "out").mkdir(exist_ok=True)
(ROOT / "out" / "metadata.json").write_text(json.dumps(episode,ensure_ascii=False,indent=2))
print("Prepared", round(seconds,2), "seconds,", len(scenes), "scenes")
