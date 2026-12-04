import numpy as np, subprocess, wave
sr=44100
def mp3(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout
    return np.frombuffer(r,dtype=np.float32).copy()
def wav(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout
    return np.frombuffer(r,dtype=np.float32).copy()
TOT=9.75
out=np.zeros(int(TOT*sr),np.float32)
def put(x,t,g=1.0):
    i=int(t*sr); x=x[:max(0,len(out)-i)]; out[i:i+len(x)]+=x*g
def fade(x,a=0.01,b=0.05):
    x=x.copy(); na=int(a*sr); nb=int(b*sr); x[:na]*=np.linspace(0,1,na); x[-nb:]*=np.linspace(1,0,nb); return x
def ease(u):
    u=min(max(u,0),1); return 3*u*u-2*u**3
T0,TD=0.25,1.85
def tk(k): # time when p reaches k (p=6*ease)
    lo,hi=T0,T0+TD
    for _ in range(40):
        m=(lo+hi)/2
        if 6*ease((m-T0)/TD)<k: lo=m
        else: hi=m
    return lo
VA=wav('/downloads/speech-20261204-182854-8903e585.wav'); VB=wav('/downloads/speech-20261204-182901-dfc51060.wav')
VA*=0.9/abs(VA).max(); VB*=0.9/abs(VB).max()
voice=np.zeros_like(out)
i=int(0.83*sr); voice[i:i+len(VA)]+=VA
i=int(1.57*sr); voice[i:i+len(VB)]+=VB
fx=np.zeros_like(out)
def putf(x,t,g=1.0):
    i=int(t*sr); x=x[:max(0,len(fx)-i)]; fx[i:i+len(x)]+=x*g
# 1061 clock ticker single: first tick
t1=mp3('/tmp/sfx/1061.mp3'); on=int(0.185*sr); t1=fade(t1[on-200:on+int(0.30*sr)],0.002,0.1)
KT=[0.25,0.55,0.72,0.86,0.95,1.55,2.21]
for t in KT[:-1]: putf(t1,t-0.005,2.4)
w1=mp3('/tmp/sfx/1490.mp3'); putf(fade(w1[:int(1.2*sr)],0.02,0.3),0.12,0.45)
w2=mp3('/tmp/sfx/2903.mp3'); putf(fade(w2[:int(2.2*sr)],0.01,0.4),2.21-0.85,0.55)
putf(t1,2.21,2.8)
w3=mp3('/tmp/sfx/1492.mp3'); putf(fade(w3[:int(1.1*sr)],0.02,0.15),2.7,0.5)
# camera click on each content cut
ck=mp3('/tmp/sfx/1133.mp3'); print('click len',len(ck)/sr)
ck=fade(ck[:int(0.6*sr)],0.002,0.15)
cuts=[3.05,3.93,5.41,6.19,7.03,7.79,8.75]
for t in cuts: putf(ck,t-0.02,0.9)
# duck fx under voice
k=int(.08*sr); env=np.convolve(np.abs(voice),np.ones(k,np.float32)/k,'same'); vo=np.clip(env/.04,0,1)
mix=voice+fx*0.6*(1-.35*vo)
mix*=0.97/max(1,abs(mix).max()*1.0/0.97) if abs(mix).max()>0.97 else 1
print('peak',abs(mix).max())
w=wave.open('/downloads/v3/counter2/a.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
