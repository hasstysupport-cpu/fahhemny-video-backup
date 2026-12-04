import sys,json,wave,numpy as np
sys.path.insert(0,'/downloads/v3/full')
import sfxlib as S
from sfxlib import SR,lpf,tt,rng
import hook as O
import hook3 as H3
f32=np.float32
def hp(x,a):return x-lpf(x,a)
def mouse():
    t=tt(.09);n=rng.standard_normal(len(t))
    return .55*(hp(n,.4)*np.exp(-t*130)+np.sin(2*np.pi*1500*t)*np.exp(-t*110)*.5)
def camclick():
    t=tt(.07);return .5*np.sin(2*np.pi*3400*t)*np.exp(-t*160)+.3*hp(rng.standard_normal(len(t)),.5)*np.exp(-t*140)
def shutter():
    y=np.zeros(int(.26*SR))
    for d,g in((0,1),(.11,.8)):
        s=camclick()*g+.4*np.sin(2*np.pi*(700)*tt(.07))*np.exp(-tt(.07)*90);i=int(d*SR);y[i:i+len(s)]+=s
    return y
def charging():
    y=np.zeros(int(.5*SR))
    for d,f in((0,1174.7),(.13,1568)):
        t=tt(.3);s=(np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t))*np.exp(-t*9)*.25*np.minimum(1,t*400);i=int(d*SR);y[i:i+len(s)]+=s
    return y
def gear(n=5):
    y=np.zeros(int((n*.07+.1)*SR))
    for k in range(n):
        t=tt(.05);s=.35*(np.sin(2*np.pi*(900+60*k)*t)*np.exp(-t*100)+hp(rng.standard_normal(len(t)),.4)*np.exp(-t*80)*.6);i=int(k*.07*SR);y[i:i+len(s)]+=s
    return y
def mactype(n=7):
    y=np.zeros(int((n*.065+.12)*SR))
    for k in range(n):
        t=tt(.05);f=rng.uniform(700,1300);s=.4*(np.sin(2*np.pi*f*t)*np.exp(-t*110)+hp(rng.standard_normal(len(t)),.3)*np.exp(-t*90)*.5);i=int((k*.065+rng.uniform(0,.015))*SR);y[i:i+len(s)]+=s
    return y
def riser(dur,g=.4):
    t=tt(dur);f=300*np.exp(np.log(5200/300)*(t/dur)**1.3);ph=2*np.pi*np.cumsum(f)/SR
    y=np.sin(ph)+.5*np.sin(ph*2.01)+.5*hp(rng.standard_normal(len(t)),.15)*(t/dur)
    y*=(t/dur)**1.6;return g*y/np.abs(y).max()
def impact():
    t=tt(2.2);f=38+110*np.exp(-t*14);b=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.6)
    n=lpf(rng.standard_normal(len(t)),.2)*np.exp(-t*3.2)*.7
    c=hp(rng.standard_normal(len(t)),.3)*np.exp(-t*30)*.8
    y=b+n+c;y*=np.minimum(1,t*800);return .9*y/np.abs(y).max()
import subprocess
def ld(id,a=0,b=None,fade=.01):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/sfx/{id}.mp3','-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(r,dtype='<f4').copy()
    x=x[int(a*24000):int((b if b else 99)*24000)]
    # trim leading silence
    k=np.argmax(np.abs(x)>.02*np.abs(x).max());x=x[k:]
    x=x/np.abs(x).max()*.8
    n=int(fade*24000);x[-n:]*=np.linspace(1,0,n)
    return x.astype(np.float32)
TI=json.load(open('/downloads/v3/full/hk/timing.json'))
off=[];t0_=0.0
for d in TI:off.append(t0_);t0_+=round(d['dur']*30)/30
TOT=H3.TOT;N=int(TOT*SR)+SR
voice=np.zeros(N,f32)
for k,w in enumerate(O.O.WAV):
    x,sr=O.rd(w+'.wav');i=int(off[k]*SR);voice[i:i+len(x)]+=(x*.96).astype(f32)

camclick=lambda:ld(1133)
shutter=lambda:ld(1432,0,.6,.05)
charging=lambda:ld(3116,0,1.0,.08)
_g=[2857,2858]
def gear(n=6):
    y=np.zeros(int(.9*SR),np.float32)
    for k in range(n):
        s_=ld(_g[k%2],0,.2,.01)*.8;i=int(k*.13*SR);y[i:i+len(s_)]+=s_[:len(y)-i]
    return y
mactype=lambda n=7:ld(2531,1.0,1.9,.05)
riser=lambda dur,g=.4:ld(790,0,None,.002)
impact=lambda:ld(788,0,3.0,.4)
class _D:pass
DING=lambda:ld(938,0,1.6,.15)
B=H3.B;KEY=H3.KEY;strip=H3.strip
ev=[];log=[]
def add(t,name,fn,g=1.0):ev.append((t,fn(),g));log.append((round(t,2),name))
add(0.0,'camera click',camclick)
alt=0
for i,b in enumerate(B):
    first=i==0 or B[i-1]['k']!=b['k']
    if i:
        if first:add(b['st'],'camera shutter (section start)',shutter,.9)
        else:
            add(b['st'],'camera click (cut)',camclick,1.0)
    for wt,w in b['ws']:
        s=strip(w)
        if any(x in s for x in KEY[b['k']]):
            if b['k'] in(2,):add(wt,'iPhone charging chime (key word)',charging,.8)
            elif s=='حاجتين':add(wt+.14,'ding (counter 2)',DING,.7)
            else:add(wt,'ding (key word)',DING,.55)
        if s=='حاجتين':add(wt+.3,'mac typing burst',mactype,.8)
add(H3.TI_k3[0]+.8,'gear (route line)',lambda:gear(6),1.0)
add(H3.TI_k3[0]+3.0,'gear (route line)',lambda:gear(6),1.0)
# climax
bi=[i for i,b in enumerate(B) if any('نكتشف' in strip(w) for _,w in b['ws'])][0]
T=B[bi]['st']
add(0.5-.5+ .0+0.0,'metallic riser (intro)',lambda:riser(1.0,.3),.7) if False else None
add(T-.06-len(riser(0))/SR,'metallic riser',lambda:riser(0),.9)
add(T,'cinematic impact (climax on "نكتشف" beat)',impact,1.0)
# punch stop: riser cut before impact (gap at T-.05..T)
add(TOT-1.0-0.0,'ding (end card)',DING,.8) if False else None
add(H3.END,'ding (end card)',DING,.8)
add(H3.END-.0,'punch stop riser (end card lead-in)',lambda:riser(.35,.25),.0) if False else None
fx=np.zeros(N,f32)
for t,s,g in ev:
    i=int(t*SR)
    if 0<=i<N:s=(s*g).astype(f32)[:N-i];fx[i:i+len(s)]+=s
# punch-stop: hard gate the riser right before the impact
gi=int((T-.06)*SR);fx[gi:gi+int(.06*SR)]*=f32(.0)
# restore impact start after gate (impact starts at T, gate ends at T)
k_=int(.08*SR);env=np.convolve(np.abs(voice),np.ones(k_,f32)/k_,'same');vo=np.clip(env/.04,0,1)
out=(voice+fx*f32(.6)*(1-.35*vo))[:int(TOT*SR)]
pk=float(np.abs(out).max());print('peak',pk)
if pk>.97:out*=f32(.97/pk)
o=wave.open('/downloads/v3/full/hk3/a5.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((out*32767).astype('<i2').tobytes());o.close()
json.dump(sorted(log),open('/downloads/v3/full/hk3/sfxlog5.json','w'),ensure_ascii=False)
from collections import Counter;print(Counter(n for _,n in log))
