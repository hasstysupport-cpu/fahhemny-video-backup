import sys,os,re,json,subprocess,glob,time,math
sys.path.insert(0,'/downloads/v3')
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from data import TITLES
W,H=1920,1080
FB='/downloads/v3/fonts/IBMPlexSansArabic-Bold.ttf';FM='/downloads/v3/fonts/IBMPlexSansArabic-Medium.ttf'
if not os.path.exists(FM):FM=FB
IC='/downloads/v3/mg/ic/node_modules/'
T=json.load(open('/downloads/v3/full/timing.json'))
CARDS={3,4,5,6,7,8,9,10,11,12,13,17,19,25,32,37,38,39}
BADL={'أجنت','IBM','Rendering','Server-Side','اختبارات','Codespaces','POST'}
PAPER=(244,243,239);INK=(17,18,22);DEEP=(24,42,119);COB=(36,88,216);RED=(216,74,67);ORA=(232,117,53)
BGS=[PAPER,DEEP,PAPER,INK,PAPER,DEEP]
TILEC=[COB,ORA,(24,42,119),RED,COB,ORA]
BR={'github':'111216','react':'087EA4','nextdotjs':'111216','supabase':'3ECF8E','vercel':'111216','googlegemini':'4285F4','postgresql':'336791','railway':'111216','typescript':'3178C6','tailwindcss':'06B6D4','googlefonts':'111216','google':'4285F4'}
def font(sz,b=True):return ImageFont.truetype(FB if b else FM,sz,layout_engine=ImageFont.Layout.RAQM)
def clamp(x,a=0,b=1):return max(a,min(b,x))
def oc(u):return 1-(1-u)**3
def ob(u):
    c1=1.70158;c3=c1+1;return 1+c3*(u-1)**3+c1*(u-1)**2
_svg={}
def svg_png(kind,name,col,s):
    k=(kind,name,col,s)
    if k in _svg:return _svg[k]
    if kind=='lu':
        t=open(IC+'lucide-static/icons/%s.svg'%name).read().replace('currentColor','#'+col)
        t=re.sub(r'width="\d+"',f'width="{s}"',t,1);t=re.sub(r'height="\d+"',f'height="{s}"',t,1);t=t.replace('stroke-width="2"','stroke-width="2.1"')
    else:
        t=open(IC+'simple-icons/icons/%s.svg'%name).read();t=t.replace('<svg ',f'<svg width="{s}" height="{s}" fill="#{col}" ',1)
    p=f'/tmp/svg_{abs(hash(k))}.svg';open(p,'w').write(t)
    subprocess.run(['magick','-background','none','-density','300',p,f'/tmp/svg_{abs(hash(k))}.png'],check=True,capture_output=True)
    im=Image.open(f'/tmp/svg_{abs(hash(k))}.png').convert('RGBA').resize((s,s),Image.LANCZOS);_svg[k]=im;return im
_tile={}
def tile(kind,name,c,s=150):
    k=(kind,name,c,s)
    if k in _tile:return _tile[k]
    S=s*2;im=Image.new('RGBA',(S,S),(0,0,0,0));
    m=Image.new('L',(S,S),0);ImageDraw.Draw(m).rounded_rectangle((0,0,S-1,S-1),int(S*.26),fill=255)
    if kind=='lu' or name in('vercel','railway'):
        col=c;a=np.linspace(0,1,S)[:,None,None];top=np.array([min(255,x+55) for x in col]);bot=np.array([int(x*.78) for x in col])
        arr=(top*(1-a)+bot*a)*np.ones((1,S,1))
        if name in('vercel','railway'):arr=np.ones((S,S,3))*np.array([17,18,22])*(1-a)+np.array([50,52,60])*a
    else:arr=np.ones((S,S,3))*255
    g=Image.fromarray(arr.astype('uint8')).convert('RGBA');im.paste(g,(0,0),m)
    hl=Image.new('RGBA',(S,S),(0,0,0,0));hd=ImageDraw.Draw(hl);hd.ellipse((-S*.2,-S*.55,S*1.2,S*.52),fill=(255,255,255,70 if kind=='lu' else 0))
    hm=Image.new('L',(S,S),0);hm.paste(hl.split()[3],(0,0),m);hl.putalpha(hm);im.alpha_composite(hl)
    ImageDraw.Draw(im).rounded_rectangle((2,2,S-3,S-3),int(S*.26),outline=(255,255,255,90) if kind=='lu' else (225,222,214,255),width=5)
    isz=int(S*.52)
    if kind=='lu':ic=svg_png('lu',name,'ffffff',isz)
    else:ic=svg_png('si',name,'ffffff' if name in('vercel','railway') else BR.get(name,'111216'),isz)
    im.alpha_composite(ic,((S-isz)//2,(S-isz)//2))
    im=im.resize((s,s),Image.LANCZOS);_tile[k]=im;return im
def shadow(sz,r,blur,al):
    w,h=sz;L=Image.new('RGBA',(w+blur*4,h+blur*4),(0,0,0,0));ImageDraw.Draw(L).rounded_rectangle((blur*2,blur*2,blur*2+w,blur*2+h),r,fill=(0,0,0,al));return L.filter(ImageFilter.GaussianBlur(blur))
_card={}
def card(term,pi,light):
    k=(tuple(term[1:]),pi,light)
    if k in _card:return _card[k]
    _,kind,name,lab=term;CW,CH=550,220
    c=Image.new('RGBA',(CW+120,CH+120),(0,0,0,0));sh=shadow((CW,CH),44,22,70 if light else 120);c.alpha_composite(sh,(60-44,60-44+14))
    d=ImageDraw.Draw(c);fill=(255,255,255,255) if light else (255,255,255,30)
    d.rounded_rectangle((60,60,60+CW,60+CH),44,fill=fill,outline=(228,225,217,255) if light else (255,255,255,60),width=3)
    t=tile(kind,name,TILEC[pi%len(TILEC)],150);c.alpha_composite(t,(60+CW-35-150,60+(CH-150)//2))
    sz=56
    while font(sz).getlength(lab,direction='rtl' if re.search('[\u0600-\u06ff]',lab) else 'ltr')>CW-250 and sz>30:sz-=2
    col=INK if light else (255,255,255);rtl=bool(re.search('[\u0600-\u06ff]',lab))
    f=font(sz);tw=f.getlength(lab,direction='rtl' if rtl else 'ltr')
    d.text((60+CW-35-150-28-tw,60+CH/2-sz*.85),lab,font=f,fill=col,direction='rtl' if rtl else 'ltr',language='ar' if rtl else 'en')
    _card[k]=c;return c
_bg={}
def bg(c):
    if c in _bg:return _bg[c]
    yy,xx=np.mgrid[0:H,0:W];nx=(xx-W*.5)/(W*.5);ny=(yy-H*.45)/(H*.55);r2=np.clip(nx*nx*.6+ny*ny,0,2)
    base=np.array(c,float)[None,None,:]
    if sum(c)/3>150:arr=base*(1.0+.045*(1-r2)[...,None]-.07*r2[...,None]*np.array([1,1,.8])[None,None,:])
    else:
        tint=np.array([40,90,200],float) if c[2]>c[0]+40 else np.array([30,36,60],float)
        arr=base*(1-.25*np.clip(r2,0,1))[...,None]+tint[None,None,:]*.30*np.clip(1-r2,0,1)[...,None]
    _bg[c]=Image.fromarray(np.clip(arr,0,255).astype('uint8')).convert('RGBA');return _bg[c]
_w={}
def wimg(w,size,col):
    k=(w,size,col)
    if k in _w:return _w[k]
    f=font(size);rtl=bool(re.search('[\u0600-\u06ff]',w));tw=int(f.getlength(w,direction='rtl' if rtl else 'ltr'));pad=26;h=int(size*1.5)
    L=Image.new('RGBA',(tw+2*pad,h+2*pad),(0,0,0,0));d=ImageDraw.Draw(L)
    sh=Image.new('RGBA',L.size,(0,0,0,0));ImageDraw.Draw(sh).text((pad,pad+5),w,font=f,fill=(0,0,0,110) if col!=(255,255,255) else (0,0,0,160),direction='rtl' if rtl else 'ltr',language='ar' if rtl else 'en');sh=sh.filter(ImageFilter.GaussianBlur(6));L.alpha_composite(sh)
    d.text((pad,pad),w,font=f,fill=col+(255,),direction='rtl' if rtl else 'ltr',language='ar' if rtl else 'en');_w[k]=(L,tw);return _w[k]
def paste_s(im,src,cx,cy,sc,al):
    if al<=0:return
    if sc!=1:src=src.resize((max(1,int(src.width*sc)),max(1,int(src.height*sc))),Image.BILINEAR)
    if al<1:
        a=src.split()[3].point(lambda v:int(v*al));src=src.copy();src.putalpha(a)
    im.alpha_composite(src,(int(cx-src.width/2),int(cy-src.height/2)))
# ------- mask -------
SENS=re.compile(r'@|gmail|ghp_|github_pat|sbp_|^sb_|vcp_|sk-|aiza|eyj|hotmail|outlook|\.com$',re.I)
def mask_boxes(i):
    p=f'/downloads/v3/full/ocr/{i:02d}.json'
    if not os.path.exists(p):return None
    R=json.load(open(p));out={}
    for k,ws in R.items():
        bx=[]
        lines={}
        for w in ws:lines.setdefault((w[5],w[6],w[7]),[]).append(w)
        for w in ws:
            t=w[4];hit=bool(SENS.search(t)) or (len(t)>=18 and re.search(r'[A-Za-z]',t) and re.search(r'[\d_\-]',t)) or (re.fullmatch(r'\d{4,}',t) is not None) or (len(re.sub(r'\W','',t))>=24)
            if not hit:continue
            tokenish=('@' in t) or len(t)>=18 or re.search(r'ghp_|pat_|sbp_|vcp_|sk-|eyj',t,re.I)
            grp=lines[(w[5],w[6],w[7])] if tokenish else [w]
            x0=min(g[0] for g in grp);y0=min(g[1] for g in grp);x1=max(g[0]+g[2] for g in grp);y1=max(g[1]+g[3] for g in grp)
            bx.append((x0-8,y0-6,x1+8,y1+6))
        out[int(k)]=bx
    return out
def boxes_at(mb,f):
    r=[]
    for k,b in mb.items():
        if abs(k-f)<=16:r+=b
    return r
def get_foot(i,f,mb,nfr):
    f=min(max(f,0),nfr-1)
    im=Image.open(f'/downloads/v3/full/seg/{i:02d}/{f+1:05d}.jpg').convert('RGB')
    d=ImageDraw.Draw(im)
    for b in boxes_at(mb,f):d.rounded_rectangle(b,6,fill=(28,30,38))
    return im
# ------- frame -------
_phone={}
def phone_layer():
    if 'p' in _phone:return _phone['p']
    L=Image.new('RGBA',(W,H),(0,0,0,0));L.alpha_composite(shadow((536,1006),64,30,110),(117-120,37-120+16)) if False else None
    sh=shadow((536,1006),64,26,110);L.alpha_composite(sh,(117-52,37-52+14))
    ImageDraw.Draw(L).rounded_rectangle((117,37,653,1043),64,fill=(14,15,19,255),outline=(70,74,86,255),width=3)
    _phone['p']=L;return L
def caption(im,pt,i,light):
    d=T[str(i)];col=INK if light else (255,255,255)
    cur=None
    for ch in d['chunks']:
        if ch[0][0]-.02<=pt:cur=ch
    if cur is None:return
    idx=d['chunks'].index(cur);nxt=d['chunks'][idx+1][0][0] if idx+1<len(d['chunks']) else d['dur']
    if pt>nxt-.02:return
    size=60
    mg=[]
    for t0,w in cur:
        if mg and re.fullmatch(r'[A-Za-z0-9.\-+#]+',w) and re.fullmatch(r'[A-Za-z0-9.\-+# ]+',mg[-1][1]) and re.search('[A-Za-z]',mg[-1][1]):mg[-1]=(mg[-1][0],mg[-1][1]+' '+w)
        else:mg.append((t0,w))
    cur=mg
    def lay(size):
        sp=int(size*.28);items=[wimg(w,size,col) for _,w in cur];lines=[[]];cw=0;MAXW=1080
        for (t0,w),(img,tw) in zip(cur,items):
            if cw+tw+(sp if lines[-1] else 0)>MAXW and lines[-1]:lines.append([]);cw=0
            lines[-1].append((t0,img,tw));cw+=tw+(sp if len(lines[-1])>1 else 0)
        return lines,sp
    lines,sp=lay(size)
    if len(lines)>2:size=50;lines,sp=lay(size)
    out=clamp((nxt-pt)/.15)
    n=len(lines);y0=940-(n-1)*45
    for li,ln in enumerate(lines):
        tot=sum(t for _,_,t in ln)+sp*(len(ln)-1);x=1300+tot/2
        for t0,img,tw in ln:
            u=clamp((pt-t0)/.22)
            if u>0:paste_s(im,img,x-tw/2,y0+li*90+22*(1-oc(u)),.75+.25*ob(u) if u<1 else 1,clamp(u*2.5)*out)
            x-=tw+sp
def compose(i,t,mb,nfr,fac):
    pi=i-1;c=BGS[pi%len(BGS)];light=sum(c)/3>150
    im=bg(c).copy()
    f=int(t*30)
    if i in CARDS:
        bt=1+.035*math.sin(t*2.6);ht=TITLES[i][1]
        u0=clamp(t/.6)
        for rr,al in ((300,40),(380,24)):
            ring=Image.new('RGBA',(rr*2+20,rr*2+20),(0,0,0,0));ImageDraw.Draw(ring).ellipse((10,10,rr*2+10,rr*2+10),outline=(110,160,255,al*3) if not light else COB+(al*3,),width=6);paste_s(im,ring,385,540,(.8+.2*oc(u0))*(1+.03*math.sin(t*2.6+rr)),1)
        paste_s(im,tile('lu',ht,TILEC[pi%len(TILEC)],360),385,540+6*math.sin(t*2.2),(.5+.5*ob(u0))*bt,clamp(u0*2))
    else:
        im.alpha_composite(phone_layer())
        im.paste(get_foot(i,f,mb,nfr),(135,55))
    # heading
    title,hic=TITLES[i];col=INK if light else (255,255,255)
    u=clamp((t-.05)/.45);ofs=int(40*(1-oc(u)))
    th=tile('lu',hic,TILEC[pi%len(TILEC)],140);paste_s(im,th,1790,150-ofs*0,1,clamp(u*2))
    rtl=bool(re.search('[\u0600-\u06ff]',title));sz=76
    ff=font(sz)
    while ff.getlength(title,direction='rtl' if rtl else 'ltr')>880 and sz>40:sz-=3;ff=font(sz)
    tw=ff.getlength(title,direction='rtl' if rtl else 'ltr');ti,_=wimg(title,sz,col) if False else (None,0)
    L=Image.new('RGBA',(int(tw)+60,int(sz*1.7)),(0,0,0,0));ImageDraw.Draw(L).text((30,10),title,font=ff,fill=col+(255,),direction='rtl' if rtl else 'ltr',language='ar' if rtl else 'en')
    paste_s(im,L,1700-tw/2-30,150+6,1,clamp(u*2));
    # progress
    d=ImageDraw.Draw(im);bar=(1860-1140,262,1860,274)
    d.rounded_rectangle(bar,6,fill=(218,215,207) if light else (60,72,130))
    d.rounded_rectangle((1860-int(1140*i/39),262,1860,274),6,fill=COB if light else (110,160,255))
    # cards
    terms=[x for x in T[str(i)]['terms'] if x[3] not in BADL]
    for x in terms:
        pass
    act=[x for x in terms if x[0]<=t]
    pos=[(1585,445),(1015,445),(1585,695),(1015,695)]
    show=act[-4:]
    for j,x in enumerate(act):
        if j<len(act)-4:continue
        slot=j%4;u=clamp((t-x[0])/.38)
        cd=card(x,pi+j,light);paste_s(im,cd,pos[slot][0],pos[slot][1],.55+.45*ob(u) if u<1 else 1,clamp(u*2.5))
    if i==39 and not act:
        u=clamp((t-.3)/.6);bl=tile('lu','bell-ring',ORA,300);paste_s(im,bl,1290,560,.5+.5*ob(u),clamp(u*2))
    caption(im,t,i,light)
    return im.convert('RGB')
def trans(old,new,u):
    # blur-zoom crossfade
    u=clamp(u);e=u*u*(3-2*u)
    o=old.resize((int(W*(1+.12*e)),int(H*(1+.12*e))),Image.BILINEAR);ox=(o.width-W)//2;oy=(o.height-H)//2;o=o.crop((ox,oy,ox+W,oy+H)).filter(ImageFilter.GaussianBlur(14*e))
    s=.9+.1*e;n=new.resize((int(W*s),int(H*s)),Image.BILINEAR);n=n.filter(ImageFilter.GaussianBlur(12*(1-e)))
    nn=new.copy();nn.paste(n,((W-n.width)//2,(H-n.height)//2));
    return Image.blend(o,nn,e)
def render_part(i,prev_last):
    out=f'/downloads/v3/full/parts/{i:02d}.mp4'
    if os.path.exists(out):return None
    mb=mask_boxes(i) or {}
    seg=sorted(glob.glob(f'/downloads/v3/full/seg/{i:02d}/*.jpg'));nfr=len(seg)
    D=T[str(i)]['dur'];n=int(round(D*30))
    tmp=out+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-f','mp4',tmp],stdin=subprocess.PIPE)
    last=None
    for k in range(n):
        t=k/30;fr=compose(i,t,mb,nfr,1)
        if prev_last is not None and t<.42:fr=trans(prev_last,fr,t/.42)
        p.stdin.write(fr.tobytes());last=fr
    p.stdin.close();p.wait();os.rename(tmp,out)
    return last
if __name__=='__main__':
    os.makedirs('/downloads/v3/full/parts',exist_ok=True)
    a=sys.argv[1]
    if a=='test':
        i=int(sys.argv[2]);mb=mask_boxes(i) or {};nfr=len(glob.glob(f'/downloads/v3/full/seg/{i:02d}/*.jpg'))
        ts=[float(x) for x in sys.argv[3:]];ims=[compose(i,t,mb,nfr,1).resize((960,540)) for t in ts]
        s=Image.new('RGB',(960*2,540*((len(ims)+1)//2)))
        for k,m in enumerate(ims):s.paste(m,((k%2)*960,(k//2)*540))
        s.save('/downloads/v3/full/test.png')
    else:
        prev=None
        for i in range(1,40):
            while i not in CARDS and not os.path.exists(f'/downloads/v3/full/ocr/{i:02d}.json'):time.sleep(20)
            if prev is None and i>1:
                mb=mask_boxes(i-1);nfr=len(glob.glob(f'/downloads/v3/full/seg/{i-1:02d}/*.jpg'));prev=compose(i-1,T[str(i-1)]['dur']-.05,mb,nfr,1)
            r=render_part(i,prev)
            if r is None:prev=None
            else:prev=r
            print(i,'done',time.strftime('%X'),flush=True)
