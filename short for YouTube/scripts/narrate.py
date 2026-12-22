#!/usr/bin/env python3
"""Build the narration for one Lesh scenario file.

Same settings as project/scripts/prepare.py: Gemini 3.8 Flash TTS, voice Algieba,
the Saudi-Gulf narrator style line, one request per episode, 24 kHz mono WAV.
Writes narration-algieba.wav, narration.txt and narration.srt (timed to the
pauses in the audio, not word-perfect) into the given folder.

usage: narrate.py <scenario.json> <outdir> [--force]
"""
import base64, json, os, re, sys, urllib.request, urllib.error, wave

MODEL = "gemini-3.8-flash-tts"
VOICE = "Algieba"
STYLE = ("Warm deep male Saudi Gulf Arabic narrator, natural conversational "
         "documentary storytelling, clear and relaxed, no music.")
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/interactions"


def narration_of(ep):
    scenes = ep.get("scenes") or []
    if not scenes:
        raise SystemExit("scenario has no scenes")
    text = " ".join((s.get("text") or "").strip() for s in scenes).strip()
    if not text:
        raise SystemExit("scenario scenes have no text")
    if len(text) > 4500:
        raise SystemExit("narration too long (%d chars)" % len(text))
    return text


def tts(text, key, voice=VOICE, style=STYLE, model=MODEL):
    body = {
        "model": model,
        "input": [{"type": "user_input", "content": [
            {"type": "text", "text": text,
             "annotations": [{"type": "speech_metadata", "style": style}]}]}],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": voice}]},
    }
    req = urllib.request.Request(
        ENDPOINT, data=json.dumps(body, ensure_ascii=False).encode(),
        headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        msg = e.read().decode("utf-8", "replace")[:600]
        raise SystemExit("Gemini HTTP %s: %s" % (e.code, msg))
    parts = [base64.b64decode(c["data"])
             for step in data.get("steps", []) if step.get("type") == "model_output"
             for c in step.get("content", [])
             if c.get("type") == "audio" and c.get("data")]
    raw = b"".join(parts)
    if not raw:
        raise SystemExit("Gemini returned no audio")
    return raw


def write_wav(raw, path):
    if raw.startswith(b"RIFF"):
        open(path, "wb").write(raw)
    else:
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000)
            w.writeframes(raw)
    with wave.open(path, "rb") as w:
        return w.getnframes() / w.getframerate()


def gaps(path):
    with wave.open(path, "rb") as w:
        n, sr = w.getnframes(), w.getframerate()
        frames = w.readframes(n)
    samples = memoryview(frames).cast("h")
    win = int(sr * 0.02)
    count = len(samples) // win
    level = []
    for i in range(count):
        chunk = samples[i * win:(i + 1) * win]
        acc = 0
        for v in chunk:
            acc += v * v
        level.append((acc / win) ** 0.5)
    peak = max(level) or 1
    thr = max(peak * 0.02, 120)
    out, i = [], 0
    while i < count:
        if level[i] < thr:
            j = i
            while j < count and level[j] < thr:
                j += 1
            if (j - i) * 0.02 >= 0.22:
                out.append((i * 0.02, j * 0.02))
            i = j
        else:
            i += 1
    return out, n / sr


def clauses(text):
    parts = [p.strip() for p in re.split(r"(?<=[\.؟!،])\s+", text) if p.strip()]
    merged = []
    for p in parts:
        if merged and (len(merged[-1]) < 18 or len(p) < 10):
            merged[-1] = merged[-1] + " " + p
        else:
            merged.append(p)
    return merged


def stamp(t):
    h, m = int(t // 3600), int((t % 3600) // 60)
    s = int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    if ms == 1000:
        ms, s = 0, s + 1
    return "%02d:%02d:%02d,%03d" % (h, m, s, ms)


def srt(text, wav, path):
    pauses, dur = gaps(wav)
    mids = [(a + b) / 2 for a, b in pauses]
    cues = clauses(text)
    total = sum(len(c) for c in cues) or 1
    bounds, acc = [], 0
    for c in cues[:-1]:
        acc += len(c)
        bounds.append(dur * acc / total)
    snapped, prev = [], 0.0
    for b in bounds:
        best = None
        for g in mids:
            if g > prev + 0.5 and abs(g - b) <= 0.9 and (best is None or abs(g - b) < abs(best - b)):
                best = g
        if best is not None:
            prev = best
            snapped.append(best)
        else:
            prev = b
            snapped.append(b)
    starts = [0.0] + snapped
    ends = snapped + [dur]
    with open(path, "w", encoding="utf-8") as f:
        for i, (c, s, e) in enumerate(zip(cues, starts, ends), 1):
            f.write("%d\n%s --> %s\n%s\n\n" % (i, stamp(s), stamp(e), c))
    return len(cues)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if len(args) != 2:
        raise SystemExit(__doc__)
    src, outdir = args
    ep = json.load(open(src, encoding="utf-8"))
    text = narration_of(ep)
    wav = os.path.join(outdir, "narration-algieba.wav")
    if os.path.exists(wav) and not force:
        print("skip %s (audio already exists)" % outdir)
        return
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not key:
        raise SystemExit("Missing GEMINI_API_KEY")
    os.makedirs(outdir, exist_ok=True)
    if ep.get("voice") == "Fenrir":
        style = ("Speak in authentic colloquial Saudi Arabic, young adult male, like a witty friend challenging the viewer in a cafe. Punchy conversational rhythm. No intro or music. Start instantly. Dramatic, excited, with sharp contrast, a smile in your voice. Never shout. Pronounce each word clearly. Pause briefly at punctuation, sound curious on questions.")
        for i,scene in enumerate(ep['scenes']):
            target = os.path.join(outdir, "Fenrir-%02d.wav" % (i+1))
            if os.path.exists(target) and not force: continue
            model = "gemini-3.8-flash-lite-tts" if ep.get("lite") is True else MODEL
            import time
            if i and i%3==0: time.sleep(63)
            try:
                raw = tts(scene['text'],key,"Fenrir",style,model)
            except SystemExit as ex:
                if "HTTP 429" not in str(ex): raise
                if "per minute" in str(ex):
                    time.sleep(65)
                    raw = tts(scene['text'],key,"Fenrir",style,model)
                else:
                    print("Daily quota reached. Keeping finished scenes.")
                    return
            dur = write_wav(raw,target)
            print(i+1, round(dur,2))
        return
    if ep.get("voiceAudition") is True:
        if len(text)>250: raise SystemExit("Auditions are short samples only")
        for voice in ("Puck", "Fenrir"):
            target = os.path.join(outdir, "preview-" + voice + ".wav")
            if os.path.exists(target) and not force: continue
            style = ("Speak in authentic colloquial Saudi Arabic, young adult male, like a witty friend challenging the viewer in a cafe. Punchy conversational rhythm, about ten seconds. No intro or music. Start instantly. Playful first question, warm gift, fast cheeky offer, sudden short startled refusal, then curious and softer. Never shout. " + ("Smiling and mischievous." if voice=="Puck" else "Dramatic, excited, with sharp contrast."))
            dur = write_wav(tts(text,key,voice,style), target)
            print(voice, round(dur,2))
            srt(text,target,os.path.join(outdir,voice+".srt"))
        return
    dur = write_wav(tts(text, key), wav)
    if not 3 <= dur <= 180:
        raise SystemExit("unexpected audio length %.1fs" % dur)
    open(os.path.join(outdir, "narration.txt"), "w", encoding="utf-8").write(text + "\n")
    n = srt(text, wav, os.path.join(outdir, "narration.srt"))
    print("%s: %.2fs, %d cues" % (outdir, dur, n))


if __name__ == "__main__":
    main()
