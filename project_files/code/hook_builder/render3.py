import numpy as np, subprocess, sys, json
sys.path.insert(0,'/downloads/v3/counter2')
import mg
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1920,1080,30
FB='/downloads/v3/fonts/IBMPlexSansArabic-Bold.ttf'
def F(sz): return ImageFont.truetype(FB,sz,layout_engine=ImageFont.Layout.RAQM)
INK=np.array([0x11,0x12,0x16],np.float32)/255; PAPER=np.array([0xF4,0xF3,0xEF],np.float32)/255; ORG=np.array([0xE8,0x75,0x35],np.float32)/255
rng=np.random.default_rng(11)
SH=json.load(open('shots.json')); shots=SH['shots']; TOTAL=SH['total']
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
vig=np.clip(1-0.7*(((xx-W/2)/(W/2))**2*0.7+((yy-H/2)/(H/2))**2*0.9),0,1)
def fit(txt,mx,maxw=1650):
    sz=mx
    while True:
        f=F(sz); im=Image.new('L',(1800,sz*2),0); d=ImageDraw.Draw(im); bb=d.textbbox((0,0),txt,font=f)
        if bb[2]-bb[0]<=maxw or sz<60: break
        sz-=8
    w,h=bb[2]-bb[0],bb[3]-bb[1]; d.text(((1800-w)//2-bb[0],(sz*2-h)//2-bb[1]),txt,font=f,fill=255)
    return np.asarray(im,np.float32)/255
def blur(a,r):
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
    return np.asarray(im.resize((a.shape[1]//4,a.shape[0]//4),Image.BILINEAR).filter(ImageFilter.GaussianBlur(r/4)).resize((a.shape[1],a.shape[0]),Image.BICUBIC),np.float32)/255
def place(frame,mask,x0,y0,color,gain=1.0):
    h,w=mask.shape; xs=max(0,x0); ys=max(0,y0); xe=min(W,x0+w); ye=min(H,y0+h)
    if xe<=xs or ye<=ys: return
    m=mask[ys-y0:ye-y0,xs-x0:xe-x0][...,None]*gain
    frame[ys:ye,xs:xe]=frame[ys:ye,xs:xe]*(1-m)+color*m
MASK=[]
for s in shots:
    cap=s['clip'].startswith('mg:') and s['clip']!='mg:L2'
    m1=fit(s['l1'],72 if cap else 130) if s['l1'] else None
    m2=fit(s['key'],140 if cap else (250 if len(s['key'])<9 else 215))
    MASK.append((m1,m2))
CLIPS='/downloads/v3/counter2/'
def cpath(c): 
    import os
    for p in ('c2/%s.mp4'%c,'clips/%s.mp4'%c):
        if os.path.exists(CLIPS+p): return CLIPS+p
def dur(p):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
occ={}; OFF=[]
for s in shots:
    n=occ.get(s['clip'],0); occ[s['clip']]=n+1
    d=99.0 if s['clip'].startswith('mg:') else dur(cpath(s['clip'])); L=s['end']-s['start']
    OFF.append(max(0,min(n*3.2, d-L-0.3)))
def reader(i,n):
    s=shots[i]
    return subprocess.Popen(['ffmpeg','-v','error','-ss',f'{OFF[i]:.2f}','-i',cpath(s['clip']),'-vf',f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
def nf(p):
    b=p.stdout.read(W*H*3)
    return None if len(b)<W*H*3 else np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32)/255
tag=sys.argv[1]; F0=int(sys.argv[2]); F1=int(sys.argv[3]); BASE=292
ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-b:v','7M','-maxrate','9M','-bufsize','14M','-preset','medium','-pix_fmt','yuv420p',f'/downloads/v3/counter2/p3_{tag}.mp4'],stdin=subprocess.PIPE)
cur=-1; rd=None; last=None
NF=int(TOTAL*FPS)
for f in range(max(F0,BASE),min(F1,NF)):
    t=f/FPS
    i=next(k for k,s in enumerate(shots) if s['start']-1e-6<=t<s['end']+1e-6 or k==len(shots)-1) if t<shots[-1]['end'] else len(shots)-1
    for k,s in enumerate(shots):
        if s['start']<=t<s['end']: i=k;break
    s=shots[i]; a=s['start']; b=s['end']
    ismg=s['clip'].startswith('mg:')
    if ismg:
        ln=[k for k,x in enumerate(shots) if x['line']==s['line']]
        l0=shots[ln[0]]['start']; cuts=[shots[k]['start']-l0 for k in ln]
        fr=mg.SCENES[s['line']](t-l0,cuts).astype(np.float32); u=t-a
    else:
      if cur!=i:
        if rd: rd.kill()
        rd=reader(i,int((b-a)*FPS)+int((t-a)*FPS)+6); cur=i; last=None
        for _ in range(int(round((t-a)*FPS))): nf(rd)
      fr=nf(rd)
      if fr is None: fr=last
      last=fr; u=t-a
    if ismg:
        frame=np.clip(fr,0,1).astype(np.float32)
        if s['clip']!='mg:L2':
            sm=Image.fromarray((frame*255).astype(np.uint8)).resize((int(W*0.84),int(H*0.84)),Image.BILINEAR)
            bg=np.zeros_like(frame)+frame[2:4,2:4].mean(axis=(0,1))
            sa=np.asarray(sm,np.float32)/255; ox=(W-sa.shape[1])//2; bg[20:20+sa.shape[0],ox:ox+sa.shape[1]]=sa
            frame=bg
    else:
        zz=1.0+0.07*(u/max(b-a,0.1))+0.07*np.exp(-u*14)
        im=Image.fromarray((fr*255).astype(np.uint8)).resize((int(W*zz),int(H*zz)),Image.BILINEAR)
        arr=np.asarray(im,np.float32)/255; ox=(arr.shape[1]-W)//2; oy=(arr.shape[0]-H)//2
        frame=arr[oy:oy+H,ox:ox+W]*0.6
    m1,m2=MASK[i]
    pop=1-(1-min(u/0.16,1))**3; zt=0.8+0.2*pop
    def rs(m): return np.asarray(Image.fromarray(m).resize((int(m.shape[1]*zt),int(m.shape[0]*zt)),Image.BICUBIC),np.float32)
    cap=ismg and s['clip']!='mg:L2'
    base=(962 if m1 is not None else 980) if cap else (640 if m1 is not None else 660)
    if m1 is not None:
        r1=rs(m1); x1=W//2-r1.shape[1]//2; y1=base-(88 if cap else 190)-r1.shape[0]//2
        place(frame,blur(r1,22),x1,y1+10,INK,0.7*pop); place(frame,r1,x1,y1,PAPER,pop)
    r2=rs(m2); x2=W//2-r2.shape[1]//2; y2=base+(10 if m1 is not None else 0)-r2.shape[0]//2
    place(frame,blur(r2,26),x2,y2+12,INK,0.75*pop); place(frame,r2,x2,y2,ORG,pop)
    frame=frame*(vig[...,None]*0.35+0.65)
    # fade out at very end
    if t>TOTAL-0.35: frame*=max(0,(TOTAL-t)/0.35)
    frame=frame+rng.normal(0,0.006,(H,W,1)).astype(np.float32)
    ff.stdin.write((np.clip(frame,0,1)*255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
