import numpy as np, subprocess, wave, json
sr=44100
def rd(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout
    return np.frombuffer(r,dtype=np.float32).copy()
SH=json.load(open('shots.json')); TOTAL=SH['total']
base=rd('/downloads/v3/counter2/a.wav')
out=np.zeros(int((TOTAL+0.2)*sr),np.float32); n=int(9.73*sr); out[:n]=base[:n]
# fade tail of base fx beyond 9.73 is cut; short fade
out[n-int(.02*sr):n]*=np.linspace(1,0,int(.02*sr))
ref_rms=None
vb=rd('/downloads/speech-20261204-182901-dfc51060.wav'); ref=np.sqrt((vb[np.abs(vb)>0.02]**2).mean())
voice=np.zeros_like(out); fx=np.zeros_like(out)
def put(arr,x,t,g=1.0):
    i=int(t*sr); x=x[:max(0,len(arr)-i)]; arr[i:i+len(x)]+=x*g
def fade(x,a=0.01,b=0.05):
    x=x.copy(); na=int(a*sr); nb=int(b*sr); x[:na]*=np.linspace(0,1,na); x[-nb:]*=np.linspace(1,0,nb); return x
for L in SH['lines']:
    a=rd(L['file']); seg=a[int(L['i0']*sr):int(L['i1']*sr)]
    seg=seg*(ref/np.sqrt((seg[np.abs(seg)>0.02]**2).mean())); seg=np.clip(seg,-0.97,0.97)
    put(voice,fade(seg,0.01,0.03),L['start'])
ck=rd('/tmp/sfx/1133.mp3'); ck=fade(ck[:int(0.6*sr)],0.002,0.15)
for s in SH['shots']:
    put(fx,ck,s['start']-0.02,0.9)
# riser before last line, impact on last
r=rd('/tmp/sfx/790.mp3'); im=rd('/tmp/sfx/788.mp3')
tl=[s for s in SH['shots'] if s['line']=='L13'][0]['start']
rl=r[:int(1.6*sr)]; rl=fade(rl,0.05,0.04); put(fx,rl,tl-1.6-0.03,0.5)
put(fx,fade(im[:int(2.4*sr)],0.005,0.6),tl,0.7)
ding=rd('/tmp/sfx/938.mp3'); put(fx,fade(ding[:int(1.2*sr)],0.005,0.4),tl+0.05,0.5)
# whoosh at line starts (soft)
w=rd('/tmp/sfx/1490.mp3'); w=fade(w[:int(1.0*sr)],0.02,0.3)
for L in SH['lines']:
    if L['name'] in('L2','L6','L8'): put(fx,w,L['start']-0.2,0.35)
k=int(.08*sr); env=np.convolve(np.abs(voice),np.ones(k,np.float32)/k,'same'); vo=np.clip(env/.04,0,1)
mix=out+voice+fx*0.6*(1-.35*vo)
pk=abs(mix).max(); print('peak',pk)
if pk>0.97: mix*=0.97/pk
w_=wave.open('/downloads/v3/counter2/a3.wav','wb'); w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(sr); w_.writeframes((mix*32767).astype(np.int16).tobytes()); w_.close()
