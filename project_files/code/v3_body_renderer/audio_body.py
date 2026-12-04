import sys, json, subprocess, wave, numpy as np
sys.path.insert(0,'/downloads/v3'); sys.path.insert(0,'/downloads/v3/full')
from parts import M
from render import BADL
sr=44100
T=json.load(open('/downloads/v3/full/timing.json'))
def rd(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout
    return np.frombuffer(r,dtype=np.float32).copy()
HOOK=1448/30
hook=rd('/downloads/v3/counter2/a3.wav')[:int(HOOK*sr)]
starts={}; t=HOOK
for i in range(1,40):
    starts[i]=t; t+=round(T[str(i)]['dur']*30)/30
TOTAL=t
out=np.zeros(int((TOTAL+0.3)*sr),np.float32); out[:len(hook)]=hook
voice=np.zeros_like(out); fx=np.zeros_like(out)
vb=rd('/downloads/speech-20261204-182901-dfc51060.wav'); ref=np.sqrt((vb[np.abs(vb)>0.02]**2).mean())
def put(arr,x,t,g=1.0):
    i=int(t*sr)
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,len(arr)-i)]; arr[i:i+len(x)]+=x*g
def fade(x,a=0.01,b=0.05):
    x=x.copy(); na=int(a*sr); nb=int(b*sr); x[:na]*=np.linspace(0,1,na); x[-nb:]*=np.linspace(1,0,nb); return x
S={k:rd(f'/downloads/v3/b2/sfx/{k}.mp3') for k in (1490,1133,2568,1109)}
wh=fade(S[1490][:int(1.0*sr)],0.02,0.3); ck=fade(S[1133][:int(0.6*sr)],0.002,0.15)
pop=fade(S[2568][:int(0.2*sr)],0.001,0.05)
for i in range(1,40):
    a=rd(f'/downloads/{M[i]}.wav'); seg=a*(ref/np.sqrt((a[np.abs(a)>0.02]**2).mean())); seg=np.clip(seg,-0.97,0.97)
    s0=starts[i]; put(voice,fade(seg,0.01,0.03),s0)
    put(fx,wh,s0-0.12,0.35); put(fx,ck,s0-0.02,0.7)
    for x in T[str(i)]['terms']:
        if x[3] in BADL or x[0]<0.9: continue
        put(fx,pop,s0+x[0]-0.02,0.5)
k=int(.08*sr); env=np.convolve(np.abs(voice),np.ones(k,np.float32)/k,'same'); vo=np.clip(env/.04,0,1)
mix=out+voice+fx*0.6*(1-.4*vo)
pk=abs(mix).max(); print('peak',pk,'total',TOTAL)
if pk>0.97: mix*=0.97/pk
w_=wave.open('/downloads/v3/b2/audio_full.wav','wb'); w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(sr); w_.writeframes((mix*32767).astype(np.int16).tobytes()); w_.close()
json.dump({'starts':starts,'total':TOTAL},open('/downloads/v3/b2/starts.json','w'))
