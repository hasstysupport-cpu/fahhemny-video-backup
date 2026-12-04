import sys,json,wave,numpy as np
sys.path.insert(0,'/downloads/v3/full')
import sfxlib as S
from sfxlib import SR,K,lpf
import hook as O
import hook3 as H3
f32=np.float32
TI=json.load(open('/downloads/v3/full/hk/timing.json'))
off=[];t=0.0
for d in TI:off.append(t);t+=round(d['dur']*30)/30
TOT=H3.TOT;N=int(TOT*SR)+SR
voice=np.zeros(N,f32)
for k,w in enumerate(O.O.WAV):
    x,sr=O.rd(w+'.wav');assert sr==SR,sr
    i=int(off[k]*SR);voice[i:i+len(x)]+=(x*.96).astype(f32)
ev=[tuple(x) for x in json.load(open('/downloads/v3/full/hk3/events.json'))]
fx=np.zeros(N,f32)
for t0,kk in sorted(ev):
    s=K[kk]() if kk!='pop' else S.pop(S.rng.uniform(.85,1.35));i=int(t0*SR)
    if 0<=i<N:s=s[:N-i].astype(f32);fx[i:i+len(s)]+=s
k_=int(.08*SR);env=np.convolve(np.abs(voice),np.ones(k_,f32)/k_,'same');vo=np.clip(env/.04,0,1)
out=(voice+fx*f32(.55)*(1-.35*vo))[:int(TOT*SR)]
pk=float(np.abs(out).max());print('peak',pk,TOT,len(ev))
if pk>.97:out*=f32(.97/pk)
o=wave.open('/downloads/v3/full/hk3/a.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((out*32767).astype('<i2').tobytes());o.close()
print('wrote hk3/a.wav')
