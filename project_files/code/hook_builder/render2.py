import numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1920,1080,30
DUR=9.75; N=int(FPS*DUR)
FB='/downloads/v3/fonts/IBMPlexSansArabic-Bold.ttf'
def F(sz): return ImageFont.truetype(FB,sz,layout_engine=ImageFont.Layout.RAQM)
INK=np.array([0x11,0x12,0x16],np.float32)/255; PAPER=np.array([0xF4,0xF3,0xEF],np.float32)/255
COB=np.array([0x24,0x58,0xD8],np.float32)/255; DEEP=np.array([0x18,0x2A,0x77],np.float32)/255; ORG=np.array([0xE8,0x75,0x35],np.float32)/255
rng=np.random.default_rng(3)
# ---- year strip images (gray masks)
BW,BH=1920,900; P=520; CY=640; BY0=CY-BH//2
yf=F(430); years=[2026,2025,2024,2023,2022,2021,2020]
def year_mask(y):
    im=Image.new('L',(1100,620),0); d=ImageDraw.Draw(im); s=str(y)
    bb=d.textbbox((0,0),s,font=yf); w,h=bb[2]-bb[0],bb[3]-bb[1]
    d.text(((1100-w)//2-bb[0],(620-h)//2-bb[1]),s,font=yf,fill=255)
    return np.asarray(im,np.float32)/255
YM=[year_mask(y) for y in years]
KT=[0.25,0.55,0.72,0.86,0.95,1.55,2.21]
def prog(t):
    if t<=KT[0]: return 0.0
    if t>=KT[-1]: return 6.0
    for k in range(6):
        if KT[k]<=t<KT[k+1]:
            u=(t-KT[k])/(KT[k+1]-KT[k]); return k+(3*u*u-2*u**3)
def smooth_text(txt,size,color_mask=False):
    f=F(size); im=Image.new('L',(1800,size*2),0); d=ImageDraw.Draw(im)
    bb=d.textbbox((0,0),txt,font=f); w,h=bb[2]-bb[0],bb[3]-bb[1]
    d.text(((1800-w)//2-bb[0],(size*2-h)//2-bb[1]),txt,font=f,fill=255)
    return np.asarray(im,np.float32)/255
# ---- smoke bg
def noise(h,w,octs):
    out=np.zeros((h,w),np.float32); amp=1;tot=0
    for o in octs:
        n=rng.random((h//o+1,w//o+1)).astype(np.float32)
        out+=amp*np.asarray(Image.fromarray(n).resize((w,h),Image.BICUBIC)); tot+=amp; amp*=.55
    return out/tot
S1=noise(540,1920,[120,60,30,15]); S2=noise(540,1920,[160,80,40])
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
vig=np.clip(1-0.7*(((xx-W/2)/(W/2))**2*0.7+((yy-H/2)/(H/2))**2*0.9),0,1)
rad=np.clip(1-np.sqrt(((xx-W/2)/(W*0.55))**2+((yy-CY)/(H*0.6))**2),0,1)**2
def bg(t):
    ox=int(t*30); oy=int(t*8)
    a=np.roll(S1,(-oy,-ox),(0,1))[:540,:960]; b=np.roll(S2,(oy//2,ox//2),(0,1))[:540,:960]
    s=np.asarray(Image.fromarray((a*.6+b*.4).astype(np.float32)).resize((W,H),Image.BICUBIC))
    s=np.clip((s-0.42)*2.2,0,1)**1.6*vig
    return INK+(DEEP*0.9)[None,None,:]*rad[...,None]*0.55*vig[...,None]+ (s*0.16)[...,None]*np.array([0.8,0.86,1.0],np.float32)
def blur(a,r):
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
    return np.asarray(im.resize((a.shape[1]//4,a.shape[0]//4),Image.BILINEAR).filter(ImageFilter.GaussianBlur(r/4)).resize((a.shape[1],a.shape[0]),Image.BICUBIC),np.float32)/255
def place(frame,mask,x0,y0,color,gain=1.0):
    h,w=mask.shape; xs=max(0,x0); ys=max(0,y0); xe=min(W,x0+w); ye=min(H,y0+h)
    if xe<=xs or ye<=ys: return
    m=mask[ys-y0:ye-y0,xs-x0:xe-x0][...,None]*gain
    frame[ys:ye,xs:xe]=frame[ys:ye,xs:xe]*(1-m)+color*m
def glow(frame,mask,x0,y0,color,r,gain):
    g=blur(mask,r); h,w=g.shape; xs=max(0,x0); ys=max(0,y0); xe=min(W,x0+w); ye=min(H,y0+h)
    if xe>xs and ye>ys: frame[ys:ye,xs:xe]+=g[ys-y0:ye-y0,xs-x0:xe-x0][...,None]*color*gain
def zoom_band(m,z):
    if abs(z-1)<1e-3: return m
    h,w=m.shape; im=Image.fromarray(m).resize((int(w*z),int(h*z)),Image.BICUBIC); a=np.asarray(im,np.float32)
    nh,nw=a.shape; out=np.zeros_like(m)
    ys=(nh-h)//2; xs=(nw-w)//2
    if z>=1: return a[ys:ys+h,xs:xs+w]
    out[-ys:-ys+nh,-xs:-xs+nw]=a; return out
# ---- text rows
TXT={k:smooth_text(v,s) for k,(v,s) in {'phr':('من كام سنة؟',210),'fi':('في سنة',210)}.items()}
PH=TXT['phr']; _cols=np.where(PH.max(0)>0.05)[0]; _gaps=np.diff(_cols); _gi=int(np.argmax(_gaps)); SPLIT=int(_cols[_gi]+_gaps[_gi]//2)
def row_pop(frame,name,t0,t,color,cy=235,xshift=0,fade_out=None):
    u=(t-t0)/0.14
    if u<=0: return
    u=min(u,1); a=1-(1-u)**3
    z=0.82+0.18*a
    m=TXT[name].copy()
    if name=='phr' and t<1.3: m[:,:SPLIT]=0
    if abs(z-1)>1e-3:
        m=np.asarray(Image.fromarray(m).resize((int(m.shape[1]*z),int(m.shape[0]*z)),Image.BICUBIC),np.float32)
    al=a
    if fade_out and t>fade_out: al*=max(0,1-(t-fade_out)/0.12)
    if al<=0: return
    x0=W//2-m.shape[1]//2+xshift; y0=cy-m.shape[0]//2
    glow(frame,m,x0,y0,COB,40,1.0*al); place(frame,m,x0,y0,color,al)
# ---- content segments
SEG=[(3.05,3.93,'c06','عشان تعمل','موقع'),(3.93,5.41,'c08','كنت محتاج','كذا حاجة'),(5.41,6.19,'c02','','مبرمج'),(6.19,7.03,'50598','','مصمم'),(7.03,7.79,'23282','','سيرفر'),(7.79,8.75,'28893','','وقت كبير'),(8.75,DUR,'18296','','فلوس')]
CLIPS='/downloads/v3/counter2/clips/'
def reader(name,n):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',CLIPS+name+'.mp4','-vf',f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    return p
def next_frame(p):
    b=p.stdout.read(W*H*3)
    return None if len(b)<W*H*3 else np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32)/255
SEGT={}
for (a,b,c,l1,l2) in SEG:
    SEGT[c]=(a,b,l1,l2)
    SEGT[c]=SEGT[c]
SEGMASKS={}
for (a,b,c,l1,l2) in SEG:
    SEGMASKS[c]=(smooth_text(l1,130) if l1 else None, smooth_text(l2,250 if len(l2)<9 else 215))
ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-b:v','7M','-maxrate','9M','-bufsize','14M','-preset','medium','-pix_fmt','yuv420p','/downloads/v3/counter2/part_%s.mp4'%sys.argv[1]],stdin=subprocess.PIPE)
cur=None; rd=None; last_last=None
F0,F1=int(sys.argv[2]),int(sys.argv[3])
for f in range(F0,min(F1,N)):
    t=f/FPS
    if t<3.05:
        frame=bg(t).astype(np.float32)
        p=prog(t); pv=(prog(t+0.01)-prog(t-0.01))/0.02  # speed in pitches/s
        # reel window lines + markers
        for sgn in(-1,1):
            ly=CY+sgn*int(P*0.5)
            frame[ly-2:ly+2,360:1560]=frame[ly-2:ly+2,360:1560]*0.5+COB*0.5
        band=np.zeros((BH,BW),np.float32)
        for k,y in enumerate(years):
            d=(p-k)*P
            if abs(d)>0.62*P+ (P*0.1): continue
            a=np.clip(1-abs(d)/(0.62*P),0,1)**1.2
            mk=YM[k]
            y0=int(BH//2+d-mk.shape[0]//2); x0=BW//2-mk.shape[1]//2
            acc=np.zeros((BH,BW),np.float32)
            ys=max(0,y0); ye=min(BH,y0+mk.shape[0])
            if ye>ys: acc[ys:ye,x0:x0+mk.shape[1]]=mk[ys-y0:ye-y0]
            L=int(min(abs(pv)*P/FPS*0.9,150))
            if L>=3:
                cs=np.cumsum(np.pad(acc,((L,L),(0,0))),axis=0)
                acc=(cs[2*L:2*L+BH]-cs[0:BH])/(2*L)*1.0
                acc=np.clip(acc*1.6,0,1)
            band=np.maximum(band,acc*a)
        # landing punch/shake/zoom
        z=1.0; sx=sy=0
        if t>=KT[-1]:
            dt=t-KT[-1]; z=1.0+0.07*np.exp(-dt*10)+0.10*min(dt/0.65,1)**1.5
            k_=np.exp(-dt*14); sx=int(k_*np.sin(dt*90)*14); sy=int(k_*np.cos(dt*70)*10)
        if t>2.82:
            u=(t-2.82)/0.23; z*=1+1.6*min(u,1)**2.2
        band=zoom_band(band,z)
        mix=np.clip((t-2.1)/0.12,0,1) if t>=2.1 else 0.0
        col=PAPER*(1-mix)+ORG*mix
        gcol=COB*(1-mix)+ORG*mix
        x0=sx; y0=BY0+sy
        fade=1.0 if t<2.9 else max(0,1-(t-2.9)/0.15)
        glow(frame,band,x0,y0,DEEP,70,1.4*fade); glow(frame,band,x0,y0,gcol,26,0.9*fade)
        place(frame,band,x0,y0,col,fade)
        # top row
        if t<1.85:
            row_pop(frame,'phr',0.90,t,PAPER,fade_out=1.72)
        if 1.28<=t<1.85:
            pass
        if t>=1.85 and t<2.9: row_pop(frame,'fi',1.85,t,PAPER)
        # orange tick markers beside center line
        if 0.2<t<2.9:
            for sgn in(-1,1):
                cx=W//2+sgn*640; 
                frame[CY-30:CY+30,cx-8:cx+8]=ORG
        frame=frame*np.clip((t)/0.2,0,1)
        if 0.98>0: pass
        fl=0
        if abs(t-KT[-1])<0.08: fl=0.06*(1-abs(t-KT[-1])/0.08)
        frame=frame+fl*(ORG-frame*0.0)*0.6
    else:
        # content
        for (a,b,c,l1,l2) in SEG:
            if a<=t<b: break
        if cur!=c:
            if rd: rd.kill()
            rd=reader(c,int((b-a)*FPS)+4); cur=c; last_last=None
            for _ in range(int(round((t-a)*FPS))): next_frame(rd)
        fr=next_frame(rd)
        if fr is None: fr=last_last
        last_last=fr
        u=(t-a)
        zz=1.0+0.07*(u/max(b-a,0.1))+0.07*np.exp(-u*14)
        im=Image.fromarray((fr*255).astype(np.uint8)).resize((int(W*zz),int(H*zz)),Image.BILINEAR)
        arr=np.asarray(im,np.float32)/255; ox=(arr.shape[1]-W)//2; oy=(arr.shape[0]-H)//2
        frame=arr[oy:oy+H,ox:ox+W]*0.62
        m1,m2=SEGMASKS[c]
        pop=1-(1-min(u/0.16,1))**3; zt=0.8+0.2*pop
        def rs(m):
            return np.asarray(Image.fromarray(m).resize((int(m.shape[1]*zt),int(m.shape[0]*zt)),Image.BICUBIC),np.float32)
        base=620 if m1 is None else 640
        sh=0
        if m1 is not None:
            r1=rs(m1); x1=W//2-r1.shape[1]//2; y1=base-190-r1.shape[0]//2
            sm=blur(r1,22); place(frame,sm,x1,y1+10,INK,0.7*pop); place(frame,r1,x1,y1,PAPER,pop)
        r2=rs(m2); x2=W//2-r2.shape[1]//2; y2=base+(10 if m1 is not None else 0)-r2.shape[0]//2+ (0 if m1 is not None else 40)
        sm=blur(r2,26); place(frame,sm,x2,y2+12,INK,0.75*pop); place(frame,r2,x2,y2,ORG,pop)
        frame=frame*(vig[...,None]*0.35+0.65)
    frame=frame+rng.normal(0,0.006,(H,W,1)).astype(np.float32)
    ff.stdin.write((np.clip(frame,0,1)*255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
