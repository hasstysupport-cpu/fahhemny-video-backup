import sys,subprocess,os,shutil,json
import numpy as np
from PIL import Image,ImageDraw
# usage: taprun.py SRC OUT [--slow 0.8]
src,out=sys.argv[1],sys.argv[2]
slow=0.8
d='tf_'+os.path.basename(out);shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
df=d+'_d';shutil.rmtree(df,ignore_errors=True);os.makedirs(df)
# detection pass at 10fps small
subprocess.run(['ffmpeg','-v','error','-i',src,'-vf','fps=10,scale=140:-1',df+'/%05d.jpg'],check=True)
fs=sorted(os.listdir(df))
prev=None;energy=[];regions=[]
for f in fs:
    a=np.asarray(Image.open(df+'/'+f).convert('L'),dtype=np.int16)
    if prev is None:energy.append(0);regions.append(None)
    else:
        dd=np.abs(a-prev);energy.append(int(dd.sum()))
        m=dd>40
        if m.sum()>30:
            ys,xs=np.nonzero(m);regions.append((float(xs.mean()),float(ys.mean())))
        else:regions.append(None)
    prev=a
import statistics
def is_spike(i):
    lo=max(0,i-30);base=statistics.median(energy[lo:i] or [0])
    return energy[i]>base*1.45+40000
# scale factor from detect-res to full-res
full=Image.open(src, ) if False else None
probe=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')
W,H=int(probe[0]),int(probe[1])
sm=Image.open(df+'/'+fs[0]);sx=W/sm.size[0];sy=H/sm.size[1]
taps=[];last=-9
for i,e in enumerate(energy):
    t=i/10
    if is_spike(i) and regions[i] and t-last>0.9:
        # look back up to 0.4s for earliest localized change (the tap feedback)
        j=i;best=i
        while j>0 and (i-j)<=4 and regions[j]:best=j;j-=1
        x,y=regions[best];taps.append((max(0,t-(i-best)/10-0.05),x*sx,y*sy));last=t
json.dump(taps,open(d+'_taps.json','w'))
# render pass at 30fps (jpg, touch only frames with an active marker)
subprocess.run(['ffmpeg','-v','error','-i',src,'-vf','fps=30','-q:v','3',d+'/%05d.jpg'],check=True)
fs2=sorted(x for x in os.listdir(d) if x.endswith('.jpg'))
active={}
for tt,x,y in taps:
    for n in range(int(tt*30),int((tt+0.75)*30)+1):active.setdefault(n,[]).append((tt,x,y))
for i,f in enumerate(fs2):
    if i not in active:continue
    t=i/30;im=Image.open(d+'/'+f).convert('RGB');g=ImageDraw.Draw(im,'RGBA')
    for tt,x,y in active[i]:
        u=(t-tt)/0.7
        if 0<=u<=1:
            a2=int(255*(1-u*u));r=16+46*u
            g.ellipse((x-r,y-r,x+r,y+r),outline=(232,117,53,a2),width=7)
            r2=14;g.ellipse((x-r2,y-r2,x+r2,y+r2),fill=(232,117,53,int(a2*0.85)))
    im.save(d+'/'+f,quality=92)
fpsout=int(round(30*slow))
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(fpsout),'-i',d+'/%05d.jpg','-c:v','libx264','-pix_fmt','yuv420p','-crf','22',out],check=True)
shutil.rmtree(df)
print(len(fs2),'frames,',len(taps),'taps, speed',slow)
