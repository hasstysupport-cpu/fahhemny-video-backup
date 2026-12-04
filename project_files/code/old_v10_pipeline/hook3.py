import sys,os,re,json,math,subprocess,bisect,glob
sys.path.insert(0,'/downloads/v3/full')
import hook2 as H2
from hook2 import *   # B, KEY, TOT, END, wimg, paste_s, clamp, oc, ob, strip, font, tile, colors, R, O
from PIL import ImageFilter

B=H2.B;KEY=H2.KEY;TOT=H2.TOT;END=H2.END
CL=json.load(open('/tmp/stock/clips.json'))
def _dur(f):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).strip())
DUR={c['file']:_dur(c['file']) for c in CL}
CF={c['file']:c for c in CL}
# clip pools per voice segment k
POOL={0:['c01','c02','c03','c04','c05','c06','c08','c00'],
      1:['c04','c06','c02','c08','c05','c03'],
      2:['c05','c13','c06','c01'],
      3:['c09','c12','c17','c11','c10'],
      4:['c08','c00','c02','c07'],
      5:['c14','c16','c15','c11']}
def clip_of(i,k,cnt):
    p=POOL[k];return '/tmp/stock/clips/%s.mp4'%p[cnt%len(p)]
# assign beats -> clip + source offset
ASN=[]
cnt={}
for i,b in enumerate(B):
    k=b['k'];n=cnt.get(k,0);cnt[k]=n+1
    f=clip_of(i,k,n);bl=b['en']-b['st'];d=DUR[f]
    off=(i*1.93)%max(.1,d-bl-.4) if d>bl+.6 else 0.0
    ASN.append((f,off))
BD='/tmp/stock/b'
def extract(i):
    d=f'{BD}/{i:02d}'
    if os.path.exists(d) and glob.glob(d+'/*.jpg'):return
    os.makedirs(d,exist_ok=True)
    b=B[i];f,off=ASN[i];need=b['en']-b['st']+.45
    subprocess.run(['ffmpeg','-y','-v','error','-stream_loop','-1','-ss','%.3f'%off,'-i',f,'-t','%.3f'%need,
        '-vf','scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,gblur=sigma=5,eq=brightness=-0.16:saturation=0.85',
        '-q:v','4',d+'/%04d.jpg'],check=True)
CREAM=Image.new('RGB',(1920,1080),(244,243,239))
def treat(im):
    im=Image.blend(im,CREAM,.20)
    return Image.eval(im,lambda v:int(v*.84))
_bgc={}
def beat_bg(i,fi=None):
    b=B[i]
    if fi is None:fi=int((b['en']-b['st'])*30)-1
    key=(i,fi)
    if key in _bgc:return _bgc[key]
    fs=sorted(glob.glob(f'{BD}/{i:02d}/*.jpg'))
    fi=max(0,min(fi,len(fs)-1))
    im=treat(Image.open(fs[fi]).convert('RGB'))
    if len(_bgc)>6:_bgc.clear()
    _bgc[key]=im;return im
GLOSS={'عصر':'THE AI ERA','أسهل':'WAY EASIER THAN BEFORE','الموقع':'THE WHOLE WEBSITE','أوامر':'A FEW PROMPTS','حقيقي':'FOR REAL?','ينفع':'DOES IT ACTUALLY WORK?','رحلتنا':'OUR JOURNEY','خطوة':'STEP BY STEP','حاجتين':'TWO THINGS','المبرمجين':'THE PROGRAMMERS','سهل':'EASY OR NOT','نكتشف':"LET'S FIND OUT",'نبدأ':"LET'S START",'الطريق':'THIS PATH'}
def gloss_of(b):
    for _,w in b['ws']:
        s=strip(w)
        for kk,v in GLOSS.items():
            if kk in s:return v
    return None
TI_k3=H2.TI_k3
def word_img(w,sz,col):
    img,tw=wimg(w,sz,col)
    sh,_=wimg(w,sz,(0,0,0))
    a=sh.split()[3].point(lambda v:int(v*.9));sh.putalpha(a)
    pad=int(sz*.22);off=int(sz*.045)
    base=Image.new('RGBA',(tw+pad*2,img.height+pad*2),(0,0,0,0))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(5,int(sz*.07)))),(pad+off,pad+off))
    base.alpha_composite(img,(pad,pad))
    return base,tw+pad*2
def beat_img(i,t):
    b=B[i]
    fi=int((t-b['st'])*30)
    im=beat_bg(i,fi).copy().convert('RGBA')
    counter=any(strip(w)=='حاجتين' for _,w in b['ws'])
    # giant orange ? watermark behind the question beats (segment 2)
    if b['k']==2:
        q,_=wimg('؟',760,(232,117,53));a=q.split()[3].point(lambda v:int(v*.30));q.putalpha(a)
        paste_s(im,q,960,430,1,1)
    # orange route line across the journey segment
    if b['k']==3:
        d_=ImageDraw.Draw(im);gs=TI_k3;pr=clamp((t-gs[0])/(gs[1]-gs[0]))
        pts=[(1850-1780*u_/60,860+110*math.sin(u_/60*5.2)) for u_ in range(61)]
        d_.line(pts,fill=(232,117,53,255),width=12,joint='curve')
        n_=int(60*pr);px,py=pts[min(60,n_)]
        d_.ellipse((px-20,py-20,px+20,py+20),fill=(232,117,53,255),outline=(255,255,255,255),width=6)
    items=[]
    for j,(wt,w) in enumerate(b['ws']):
        if wt>t:continue
        iskey=any(x in strip(w) for x in KEY[b['k']])
        c=(232,117,53) if iskey else (244,243,239)
        sz=230 if len(b['ws'])==1 else (190 if len(w)<8 else 150)
        if len(w)>=12:sz=min(sz,130)
        img,tw=word_img(w,sz,c)
        items.append((wt,img,tw,sz))
    ys=[400,660] if len(b['ws'])>1 else ([690] if counter else [540])
    for j,(wt,img,tw,sz) in enumerate(items):
        u=clamp((t-wt)/.2);y=ys[min(j,len(ys)-1)]
        paste_s(im,img,960,y+30*(1-oc(u)),.7+.3*ob(u) if u<1 else 1,clamp(u*3))
    g=gloss_of(b)
    if g:
        u=clamp((t-b['ws'][0][0])/.3)
        if u>0:
            gi,_=wimg(g,52,(232,117,53))
            gy=(ys[-1] if len(b['ws'])>1 else (690 if counter else 540))+int((230 if len(b['ws'])==1 else 190)*.75)+40
            paste_s(im,gi,960,gy,1,clamp(u*2))
    if counter:
        n=min(2,1+int(max(0,t-b['ws'][0][0])/.14))
        if t>=b['ws'][0][0]-.25:
            ci,_=wimg(str(n),330,(232,117,53));u=clamp((t-b['ws'][0][0]+.25)/.25)
            paste_s(im,ci,960,380,.7+.3*ob(u) if u<1 else 1,clamp(u*3))
    return im.convert('RGB')
def frame(T):
    if T>=END:
        f=Image.new('RGB',(1920,1080),INK);im=f.convert('RGBA');u=clamp((T-END)/.3)
        ii,_=wimg('فهّمني AI',210,(232,117,53));paste_s(im,ii,960,540,.8+.2*ob(u) if u<1 else 1,clamp(u*3))
        return im.convert('RGB')
    i=max(0,bisect.bisect_right([b['st'] for b in B],T)-1)
    f=beat_img(i,T);u=(T-B[i]['st'])/.16
    if i and u<1:
        pb=beat_bg(i-1)   # previous shot's last treated frame, no text
        f=R.trans(pb,f,clamp(u))
    return f
def events():
    ev=[(0.0,'thump')]
    for i,b in enumerate(B):
        first=i==0 or B[i-1]['k']!=b['k']
        if i:
            ev.append((b['st'],'whoosh' if first else 'swipe'))
            ev.append((b['st']+.01,'tick'))
        for wt,w in b['ws']:
            if any(x in strip(w) for x in KEY[b['k']]):ev.append((wt,'pop' if 'ينفع' not in w else 'sparkle'))
            if strip(w)=='حاجتين':ev.append((wt+.14,'ding'))
    ev.append((TOT-1.5,'ding'));return ev
if __name__=='__main__':
    if sys.argv[1]=='extract':
        for i in range(len(B)):extract(i);print('extracted',len(B),'beats')
    elif sys.argv[1]=='test':
        ts=[float(x) for x in sys.argv[2:]];ims=[frame(t).resize((960,540)) for t in ts]
        S=Image.new('RGB',(1920,540*((len(ims)+1)//2)))
        for i,m in enumerate(ims):S.paste(m,((i%2)*960,(i//2)*540))
        S.save('/downloads/v3/full/hk3_test.png')
    else:
        os.makedirs('/downloads/v3/full/hk3',exist_ok=True)
        json.dump(events(),open('/downloads/v3/full/hk3/events.json','w'))
        n=int(TOT*30);out='/downloads/v3/full/hk3/v.mp4'
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(frame(i/30).tobytes())
            if i%90==0:print(i,flush=True)
        p.stdin.close();p.wait();print('done',flush=True)
