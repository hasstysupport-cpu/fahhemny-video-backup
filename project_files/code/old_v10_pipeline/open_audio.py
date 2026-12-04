import sys,json,wave,numpy as np
sys.path.insert(0,'/downloads/v3/full')
import sfxlib as S
from sfxlib import SR,K,lpf
import opener as O
f32=np.float32
TI=json.load(open('/downloads/v3/full/open/timing.json'))
off=[];t=0.0
for d in TI:off.append(t);t+=round(d['dur']*30)/30
TOT=t;N=int(TOT*SR)+SR
voice=np.zeros(N,f32)
for k,w in enumerate(O.WAV):
    x,sr=O.rd(O.SP+w+'.wav');assert sr==SR,sr
    i=int(off[k]*SR);voice[i:i+len(x)]+=(x*.92).astype(f32)
ev=[]
for k,d in enumerate(TI):
    o=off[k];ev.append((o,'whoosh'))
    if k in(0,5):ev.append((o+.04,'thump'))
    for b in d['bounds'][1:-1]:ev.append((o+b,'swipe'))
    cyc=['pop','sparkle','pop'];n=0
    for tm,ic,lab in d['terms']:
        ev.append((o+tm,'shimmer' if ic in('git-compare',) else cyc[n%3]));n+=1
    for ch in d['chunks'][::2]:ev.append((o+ch[0][0],'tick'))
    if k==3:ev.append((o+2.2,'click'))
    if k==5:ev.append((o+d['dur']-3,'ding'))
fx=np.zeros(N,f32)
for t0,kk in sorted(ev):
    s=K[kk]() if kk!='pop' else S.pop(S.rng.uniform(.85,1.35));i=int(t0*SR)
    if 0<=i<N:s=s[:N-i].astype(f32);fx[i:i+len(s)]+=s
ch=[(220,261.6,329.6),(174.6,220,261.6),(261.6,329.6,392),(196,246.9,293.7)];L=4.0
m=np.zeros(N,f32)
for q in range(int(TOT/L)+1):
    i0=int(q*L*SR);n_=min(int(L*SR),N-i0)
    if n_<=0:break
    tl=np.arange(n_)/SR;env=np.sin(np.pi*tl/L)**1.2;y=np.zeros(n_)
    for f in ch[q%4]:y+=np.sin(2*np.pi*f*(tl+q*L))*env*.33+np.sin(2*np.pi*f*2*(tl+q*L))*env*.05
    m[i0:i0+n_]+=y.astype(f32)
m=lpf(m.astype(float),.25).astype(f32);tt=np.arange(N,dtype=f32)/SR
m*=np.clip(tt/1.5,0,1)*np.clip((TOT-tt)/2.5,0,1);m/=np.abs(m).max()
k_=int(.08*SR);env=np.convolve(np.abs(voice),np.ones(k_,f32)/k_,'same');vo=np.clip(env/.04,0,1)
out=(voice+m*f32(.05)*(1-.6*vo)+fx*f32(.5)*(1-.4*vo))[:int(TOT*SR)]
pk=float(np.abs(out).max());print('peak',pk,TOT,len(ev))
if pk>.97:out*=f32(.97/pk)
o=wave.open('/downloads/v3/full/open/open.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((out*32767).astype('<i2').tobytes());o.close()
json.dump(off,open('/downloads/v3/full/open/off.json','w'));print(off)
