import sys,json,wave,numpy as np,glob,re
sys.path.insert(0,'/downloads/v3')
M=None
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
