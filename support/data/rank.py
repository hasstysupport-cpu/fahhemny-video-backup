import wave,glob,numpy as np,os
from scipy.signal import butter,sosfilt,fftconvolve
sr=44100
def load(p):
    w=wave.open(p); d=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float); w.close(); return d
sos=butter(2,2000,'hp',fs=sr,output='sos')
hp=lambda x:sosfilt(sos,x)
x=hp(load('/tmp/b/hook_full.wav'))
ev=[3.9,5.4,6.17,7.0,7.77,8.73,9.7,17.57,18.87,21.7,23.77,26.1,35.47,37.87,39.87,45.5,46.97]
wins=[x[int((t-0.15)*sr):int((t+0.6)*sr)] for t in ev]
res=[]
for p in sorted(glob.glob('/tmp/b/lib/mp/*.wav')):
    raw=load(p); t=hp(raw[:int(0.9*sr)])
    if np.abs(t).max()<1: continue
    t=t/np.sqrt((t**2).sum()); sc=[]
    for w in wins:
        c=fftconvolve(w,t[::-1],'valid'); e=np.sqrt(fftconvolve(w**2,np.ones(len(t)),'valid').clip(0))+1e-6
        sc.append(float((np.abs(c)/e).max()))
    res.append((float(np.median(sc)),max(sc),os.path.basename(p),len(raw)/sr))
res.sort(reverse=True)
for r in res[:12]: print('id %s dur %.2fs median_ncc %.2f max %.2f'%(r[2],r[3],r[0],r[1]))
for r in res:
    if r[2] in('1490.wav','2568.wav','1133.wav'): print('ref',r)
print('median of all',np.median([r[0] for r in res]))
print('per-event ncc (event time: score @ offset from visual change)')
for nm in ['1133','1124','1128','2568','1490']:
    raw=load(f'/tmp/b/lib/mp/{nm}.wav'); t=hp(raw[:int(0.9*sr)]); t=t/np.sqrt((t**2).sum()); out=[]
    for tt,w in zip(ev,wins):
        c=np.abs(fftconvolve(w,t[::-1],'valid')); e=np.sqrt(fftconvolve(w**2,np.ones(len(t)),'valid').clip(0))+1e-6
        r=c/e; i=int(r.argmax()); out.append(f'{tt}:{r[i]:.2f}@{i/sr-0.15:+.2f}')
    print(nm,' '.join(out))
