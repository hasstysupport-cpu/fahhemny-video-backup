import numpy as np
import json,math,bisect,os
from PIL import Image,ImageDraw,ImageFilter
W,H=1280,720;FPS=30
d=json.load(open('log4.json'));log=d['log'];ts=d['ts'];T=d['T']
lt=[l[0] for l in log]
def cpos(t):
    i=bisect.bisect_right(lt,t)
    if i==0:return (W*0.8,H*0.9)
    if i>=len(log):return (log[-1][1],log[-1][2])
    return (log[i-1][1],log[i-1][2])
clicks=[l for l in log if l[3]=='click'];keys=[l[0] for l in log if l[3]=='key']
moves=[l for l in log if l[3] is None]
# zoom windows: from 1.0s before click to hold end
ev_clicks=[l[0] for l in clicks]
raw=[(c-1.4,c+1.5) for c in ev_clicks]
# typing runs
runs=[];cur_run=None
for k in keys:
    if cur_run and k-cur_run[1]<0.6:cur_run[1]=k
    else:
        if cur_run:runs.append(cur_run)
        cur_run=[k,k]
if cur_run:runs.append(cur_run)
raw+= [(r[0]-0.2,r[1]+0.8) for r in runs]
raw.sort();wins=[]
for w in raw:
    if wins and w[0]<=wins[-1][1]+0.5:wins[-1]=(wins[-1][0],max(wins[-1][1],w[1]))
    else:wins.append(w)
def sm(u):u=max(0,min(1,u));return u*u*(3-2*u)
def zoom(t):
    z=1.0
    for a,b in wins:
        z=max(z,1+0.75*min(sm((t-a)/0.8),1-sm((t-b)/0.8)))
    return z
def arrow(sz):
    im=Image.new('RGBA',(sz,sz),(0,0,0,0));g=ImageDraw.Draw(im);s=sz/40
    p=[(2*s,2*s),(2*s,30*s),(10*s,23*s),(16*s,36*s),(22*s,33*s),(16*s,21*s),(27*s,21*s)]
    g.polygon([(x+1.5*s,y+1.5*s) for x,y in p],fill=(0,0,0,110))
    g.polygon(p,fill=(255,255,255,255),outline=(20,20,20,255))
    g.line(p+[p[0]],fill=(232,117,53,255),width=max(2,int(2.5*s)))
    return im
AR=arrow(54)
os.makedirs('out4',exist_ok=True)
cur_log=[];N=int(T*FPS);cx,cy=W/2,H/2;cache={}
def frame(i):
    if i not in cache:cache.clear();cache[i]=Image.open(f'fr4/{i:05d}.jpg').convert('RGB')
    return cache[i]
for n in range(N):
    t=n/FPS;i=max(0,bisect.bisect_right(ts,t)-1);im=frame(i).copy()
    x,y=cpos(t)
    ov=Image.new('RGBA',(W,H),(0,0,0,0));g=ImageDraw.Draw(ov)
    for ck in clicks:
        u=(t-ck[0])/0.7
        if 0<=u<=1:
            r=14+60*u;g.ellipse((ck[1]-r,ck[2]-r,ck[1]+r,ck[2]+r),outline=(232,117,53,int(255*(1-u))),width=6)
    im=Image.alpha_composite(im.convert('RGBA'),ov);im.alpha_composite(AR,(int(x-4),int(y-4)))
    z=zoom(t);sp=min(1,(z-1)/0.75);cx=W/2+(x-W/2)*sp;cy=H/2+(y-H/2)*sp
    cw,ch=W/z,H/z;l=cx-cw/2;tp=cy-ch/2
    im=im.convert('RGB')
    if z>1.0:
        P=400;arr=np.pad(np.asarray(im),((P,P),(P,P),(0,0)),mode='edge');im=Image.fromarray(arr);l+=P;tp+=P
    im=im.crop((int(l),int(tp),int(l+cw),int(tp+ch))).resize((W,H),Image.LANCZOS)
    im.save(f'out4/{n:05d}.jpg',quality=88);cur_log.append((n,z,x,y,l,tp,cw,ch))
print(N)

json.dump(cur_log,open('cam4.json','w'))
