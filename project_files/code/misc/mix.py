import json, subprocess, sys
k=sys.argv[1]; a=json.load(open(f'audio{k}.json')); T=float(k)
VO={'30':'/downloads/speech-20261204-104647-489e0185.wav','60':'/downloads/speech-20261204-104704-467d2bd4.wav'}[k]
S='/downloads/kit/mcv-tiktok-video/kit/public/sfx/'
ins=['-i',f'/downloads/v3/v{k}_silent.mp4','-i',VO,'-i',S+'bed.mp3','-i',S+'whoosh.wav','-i',S+'impact.wav','-i',S+'sting.wav']
fc=[f"[1:a]volume=1.6,adelay={int(a['V']*1000)}|{int(a['V']*1000)},apad=whole_dur={T}[vo]",
    f"[2:a]atrim=0:{T},volume=0.16,afade=t=in:d=1,afade=t=out:st={T-2}:d=2[bed]",
    "[5:a]volume=0.9,adelay=100|100[st]"]
labels=['[vo]','[bed]','[st]']
n=0
for t in a['whoosh']:
    fc.append(f"[3:a]volume=0.7,adelay={int(max(0,t-0.1)*1000)}|{int(max(0,t-0.1)*1000)}[w{n}]"); labels.append(f'[w{n}]'); n+=1
for t in a['impact']:
    fc.append(f"[4:a]volume=0.8,adelay={int(t*1000)}|{int(t*1000)}[i{n}]"); labels.append(f'[i{n}]'); n+=1
fc.append(''.join(labels)+f"amix=inputs={len(labels)}:normalize=0:dropout_transition=0,alimiter=limit=0.95,atrim=0:{T}[aout]")
subprocess.check_call(['ffmpeg','-y','-v','error']+ins+['-filter_complex',';'.join(fc),'-map','0:v','-map','[aout]','-c:v','copy','-c:a','aac','-b:a','160k','-shortest',f'/downloads/v3/fahhemny_landscape_{k}s.mp4'])
