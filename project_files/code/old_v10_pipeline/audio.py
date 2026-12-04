import sys,json,wave,numpy as np,glob,re
sys.path.insert(0,'/downloads/v3')
from parts import M
SR=24000;rng=np.random.default_rng(11)
def tt(d):return np.arange(int(d*SR))/SR
def lpf(x,a):
    n=int(min(len(x),8/a)+1);k=a*(1-a)**np.arange(n)
    if len(x)<200000:return np.convolve(x,k)[:len(x)]
    o=np.zeros(len(x),x.dtype)
    for b in range(0,len(x),SR*20):
        seg=x[max(0,b-n):b+SR*20];r=np.convolve(seg,k)[:len(seg)];st=b-max(0,b-n);o[b:b+SR*20]=r[st:st+SR*20]
    return o
def whoosh(dur=.42,g=.45):
    t=tt(dur);n=rng.standard_normal(len(t));y=lpf(n,.12);y=y-lpf(y,.03);y*=np.sin(np.pi*t/dur)**1.5;return g*y/np.abs(y).max()
def swipe():
    t=tt(.22);n=rng.standard_normal(len(t));y=lpf(n,.3)-lpf(n,.05);y*=np.sin(np.pi*t/.22)**1.2;return .22*y/np.abs(y).max()
def pop(p=1.0):
    t=tt(.16);f=(950*np.exp(-t*24)+260)*p;ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*28)*.45+np.sin(2*np.pi*3200*p*t)*np.exp(-t*60)*.1
def click():
    t=tt(.06);n=rng.standard_normal(len(t))*np.exp(-t*120)*.4;return n+.4*np.sin(2*np.pi*1800*t)*np.exp(-t*90)
def tick():
    f=rng.uniform(1900,3000);t=tt(.05);return .1*(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*85)
def thump():
    t=tt(.35);f=40+90*np.exp(-t*18);return .6*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def shimmer():
    t=tt(.9);y=sum(np.sin(2*np.pi*f*t+rng.uniform(0,6))*np.exp(-t*5) for f in (2093,2637,3136,4186));return .1*y*np.minimum(1,t*40)
def sparkle():
    y=np.zeros(int(.7*SR))
    for k,f in enumerate((1568,1976,2349,3136)):
        t=tt(.45);s=np.sin(2*np.pi*f*t)*np.exp(-t*9)*.12;i=int(k*.06*SR);y[i:i+len(s)]+=s[:len(y)-i]
    return y
def ding():
    t=tt(1.1);return .3*(np.sin(2*np.pi*1318.5*t)+.3*np.sin(2*np.pi*2637*t)+.15*np.sin(2*np.pi*3951*t))*np.exp(-t*4.5)*np.minimum(1,t*300)
def bell():
    t=tt(2.2);y=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((880,.3,2.2),(1760,.18,3),(2640,.1,4),(1170,.12,2.5)));return y*np.minimum(1,t*400)
def typing(n=14):
    y=np.zeros(int((n*.075+.2)*SR))
    for k in range(n):
        s=click()*.5;i=int((k*.075+rng.uniform(0,.02))*SR);y[i:i+len(s)]+=s
    return y
K=dict(whoosh=whoosh,swipe=swipe,pop=pop,click=click,tick=tick,thump=thump,shimmer=shimmer,sparkle=sparkle,ding=ding,bell=bell,typing=typing)
T=json.load(open('timing.json'))
BADL={'أجنت','IBM','Rendering','Server-Side','اختبارات','Codespaces','POST'}
# offsets
off={};t=0.0;V9=49.533333
off[0]=0.0;t=V9
for i in range(1,40):
    off[i]=t;t+=round(T[str(i)]['dur']*30)/30
TOT=t
N=int(TOT*SR)+SR*3
f32=np.float32
voice=np.zeros(N,f32)
w=wave.open('/downloads/v3/mix9.wav');mix9=(np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(f32)/32768)[:int(V9*SR)]
for i in range(1,40):
    w=wave.open(f'/downloads/{M[i]}.wav');x=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(f32)/32768
    s_=int(off[i]*SR);voice[s_:s_+len(x)]+=x*f32(0.92)
ev=[]
for i in range(1,40):
    d=T[str(i)];o=off[i]
    ev.append((o,'whoosh'))
    if i in(1,14,20,31,39):ev.append((o+.04,'thump'))
    for b in d['bounds'][1:-1]:ev.append((o+b,'swipe'))
    cyc=['pop','sparkle','pop'];n=0
    for x in d['terms']:
        if x[3] in BADL or x[0]>d['dur']-1:continue
        k='shimmer' if x[1]=='brand' else cyc[n%3];n+=1
        ev.append((o+x[0],k))
    for ch in d['chunks'][::2]:ev.append((o+ch[0][0],'tick'))
    if i==16:ev.append((o+3.0,'typing'))
    if i in(31,36):ev.append((o+1.0,'ding'))
    if i==30:ev.append((o+d['dur']-4,'ding'))
    if i==39:
        for t0,wd in d['words']:
            if 'الجرس' in wd or 'جرز' in wd or 'التنبيهات' in wd:ev.append((o+t0,'bell'));break
fx=np.zeros(N,f32)
for t0,k in sorted(ev):
    s_=K[k]() if k!='pop' else pop(rng.uniform(.85,1.35));i=int(t0*SR)
    if i<0 or i>=N:continue
    s_=s_[:N-i].astype(f32);fx[i:i+len(s_)]+=s_
ch=[(220,261.6,329.6),(174.6,220,261.6),(261.6,329.6,392),(196,246.9,293.7)]
m=np.zeros(N,f32);L=4.0
for q in range(int((TOT-V9)/L)+2):
    a_=V9+q*L;i0=int(a_*SR);n_=int(L*SR)
    if i0>=N:break
    tl=np.arange(n_)/SR;env=np.sin(np.pi*tl/L)**1.2;y=np.zeros(n_)
    for f in ch[q%4]:y+=np.sin(2*np.pi*f*(tl+a_))*env*.33+np.sin(2*np.pi*f*2*(tl+a_))*env*.05
    y=y[:N-i0];m[i0:i0+len(y)]+=y.astype(f32)
m=lpf(m.astype(float),.25).astype(f32)
tt_=np.arange(N,dtype=f32)/SR
m*=np.clip((tt_-V9)/2.0,0,1)*np.clip((TOT-tt_)/3.0,0,1);del tt_
m/=np.abs(m).max()
out=np.zeros(int(TOT*SR),f32)
B=SR*30;k=int(.08*SR)
for b0 in range(0,len(out),B):
    b1=min(len(out),b0+B);v=voice[b0:b1]
    env=np.convolve(np.abs(v),np.ones(k,f32)/k,'same');vo=np.clip(env/0.04,0,1)
    out[b0:b1]=v+m[b0:b1]*f32(.05)*(1-.6*vo)+fx[b0:b1]*f32(.5)*(1-.4*vo)
out[:len(mix9)]+=mix9
pk=float(np.abs(out).max());print('peak',pk,len(ev),'events',TOT)
if pk>0.97:out*=f32(0.97/pk)
o=wave.open('/downloads/v3/full/mix_full.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((out*32767).astype('<i2').tobytes());o.close()
json.dump(off,open('offsets.json','w'))
