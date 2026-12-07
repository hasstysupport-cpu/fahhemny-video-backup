import subprocess,os,sys,json
# Section 6 build (v5 script): "الذكاء الاصطناعي بيشتغل إزاي؟". Usage: python3 section2.py OUT.mp4
# Mixkit stock + his live-site recording (first seconds) + typed-text scenes rendered from real text (no icons). SFX = Mixkit 1133 vol 0.5 at every text appearance.
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
src_top=src_top.replace("direction='rtl',language='ar'","direction=('rtl' if any('\\u0600'<=c<='\\u06ff' for c in s) else 'ltr'),language=('ar' if any('\\u0600'<=c<='\\u06ff' for c in s) else 'en')")
exec(src_top)
from PIL import Image,ImageDraw
import numpy as np
OUT=sys.argv[1]
B='/tmp/b/';O=B+'s11/b/';os.makedirs(O,exist_ok=True);ST=B+'s11/st/';D2='/downloads/'
SITE=D2+'site_login_test_v2.mp4'
S=lambda i:ST+str(i)+'.mp4'
import glob
def wv(t): return glob.glob(D2+'speech-20261206-'+t+'-*.wav')[0]
import glob as _g
WAVS=[_g.glob(D2+'speech-20261207-'+t+'-*.wav')[0] for t in ['111755','111801','111807','111814','111822','111830','111838','111844','111850','111857']]
LEAD=0.2
def P(t,c,kind='clip',clip=None,ss=0,band=False,states=None,extra=None):return dict(t=t,cap=c,kind=kind,clip=clip,ss=ss,band=band,states=states,extra=extra)
T='/tmp/b/s11/st/'
def CYC(t,c,hl):return P(t,c,kind='cyc',states=hl)
def Q(t,c,clip,ss=0):return P(t,c,clip=clip,ss=ss,band=True)
def D(t,c):return P(t,c,kind='dark')
def DOC(t,c,key,hl,col,tag):return P(t,c,kind='doc',states=(key,hl,col,tag))
STK=lambda i:T+str(i)+'.mp4'
BL=(90,170,255);GR=(80,205,140);RD=(245,90,90);YL=(250,205,70)
DOCS={'env':['Use the official Google Gen AI JavaScript SDK','from server-side code only.','Required environment variables:','- `GEMINI_API_KEY` (server secret; never `NEXT_PUBLIC_`)'],
'envex':['Create `.env.example` with names only, no values:','GEMINI_API_KEY=','GEMINI_MODEL='],
'api':["# 4. TECH STACK — USE CURRENT SUPPORTED VERSIONS","Do not guess package versions or copy outdated snippets.","Before implementation, check current official documentation for","Next.js, Supabase SSR, Gemini SDK/models, Vercel, and Railway."],
'cap':["## API quota and abuse prevention","- Implement a simple per-user daily cap configurable through AI_DAILY_LIMIT","(initial development value: 10 generation operations/day).","- Add a reasonable per-minute limit."]}
STK=lambda i:T+str(i)+'.mp4'
BL=(90,170,255);GR=(80,205,140);RD=(245,90,90);YL=(250,205,70)
def Q(t,c,clip,ss=0):return P(t,c,clip=clip,ss=ss,band=True)
def D(t,c):return P(t,c,kind='dark')
def DOC(t,c,key,hl,col,tag):return P(t,c,kind='doc',states=(key,hl,col,tag))
def DG(t,c,mode,fwd,ret,hl=-1):return P(t,c,kind='dg',states=(mode,fwd,ret,hl))
def K(t,c,n):return P(t,c,kind='bank',states=n)
def N(t,c,n):return P(t,c,kind='no',states=n)
def E(t,c,n):return P(t,c,kind='env',states=n)
def PH(t,c,ss,mask=False):return P(t,c,kind='ph',clip='/downloads/video-3db91ed8.mp4',ss=ss,states=mask)
def C(t,c):return P(t,c,kind='cut')
def X(t,c,e):return P(t,c,kind='dark',extra=['/tmp/b/s3/gem.png'])
def DG_(t,c):return P(t,c,kind='dark',extra=['/tmp/b/s3/gem.png'])
CARDS=[
 [D(0,('المفتاح','')),D(1.2,('اسمه','API key')),D(3.1,('نص طويل','من حروف وأرقام')),D(5.8,('بيعرّف الخدمة','إنك صاحب الحساب'))],
 [K(0,('زي رقم','كارت البنك'),0),K(2.2,('ومعاه','الرقم السري'),1),K(3.5,('أي حد يعرفه','يصرف من حسابك'),2)],
 [D(0,('وده بالظبط','اللي بيحصل')),D(1.5,('لو حد','وصل')),DG_(2.8,('لمفتاح','Gemini')),D(4.0,('هيستخدمه','')),D(4.8,('والاستخدام','هيتحسب عليك')),D(6.6,('أو هيخلّص','الحد بتاعك'))],
 [D(0,('قاعدة واحدة','لازم تحفظها')),N(3.0,('المفتاح مايتحطش','في كود الموقع'),1),N(5.7,('ولا يتبعت','في شات'),2),N(7.4,('ولا يتصوّر','في فيديو'),3),N(9.0,('ولا يترفع','GitHub'),4)],
 [D(0,('طب نحطه','فين؟')),D(1.4,('مكان سري','على السيرفر')),D(3.0,('متغيرات','البيئة')),D(4.0,('Environment','Variables')),E(5.1,('جدول صغير','مخفي على السيرفر'),-1),E(7.0,('اسم الحاجة','وقيمتها'),0),E(9.25,('الكود بيقرا','القيمة من هناك'),1),E(11.6,('من غير ما تتكتب','في الكود'),1)],
 [D(0,('برومبتنا','فيه ده بالظبط')),DOC(2.0,('GEMINI_API_KEY',''),'env',[3],BL,'من البرومبت'),DOC(3.7,('جنبه','بالإنجليزي'),'env',[3],BL,'من البرومبت'),DOC(5.0,('server secret;','never NEXT_PUBLIC_'),'env',[3],GR,'من البرومبت'),DOC(8.2,('سر','على السيرفر'),'env',[3],GR,'من البرومبت'),DOC(10.5,('عمره ما يظهر','للمتصفح'),'env',[3],GR,'من البرومبت'),DOC(13.1,('ملف','env.example'),'envex',[0],BL,'من البرومبت'),DOC(15.1,('names only,','no values'),'envex',[0],GR,'من البرومبت')],
 [DG(0,('الموقع بتاعنا','بيشتغل كده'),'sec',0,0,-1),DG(2.0,('الطالب','بيطلب شرح'),'sec',0,0,0),DG(3.7,('الطلب بيروح','للسيرفر'),'sec',1,0,1),DG(5.4,('مش','مباشرة'),'sec',1,0,2),DG(6.8,('السيرفر','معاه المفتاح'),'sec',1,0,1),DG(8.6,('هو اللي','بيكلّم'),'sec',2,0,2),DG(9.8,('ويرجّع','الرد'),'sec',2,2,-1),DG(10.8,('الطالب عمره ما','بيشوف المفتاح'),'sec',2,2,0)],
 [PH(0,('هنجيب المفتاح','من حساب جوجل'),9.0),PH(2.3,('التسجيل بيقطع','لحظة ظهور المفتاح'),12.3,True),PH(5.0,('لأنه','سر!'),13.0,True)],
 [D(0,('ولو حصل','ومفتاحك اتسرّب؟')),D(2.17,('متتوترش!','')),D(3.2,('بتمسحه','من الحساب')),D(4.68,('وبتعمل','واحد جديد')),D(6.2,('وبتغيّره','في السيرفر')),D(7.7,('ده بيحصل','لناس كتير')),D(9.13,('المهم تتصرف','بسرعة'))],
 [D(0,('الجملة اللي','لازم نفتكرها')),D(2.0,('المفتاح','سر')),D(3.3,('مكانه على','السيرفر بس')),D(4.9,('مش في الكود','ولا في الشات')),D(6.0,('ولا في','الفيديو'))],
]
from PIL import ImageFilter
def txt_layer_halo(s_,sz,col,cx,cy,maxw,glow):
    L0=txt_layer(s_,sz,col,cx,cy,maxw=maxw,glow=False)
    al=L0.split()[3].filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(5)).point(lambda v:min(255,int(v*1.6)))
    H_=Image.new('RGBA',(W,H),(0,0,0,0));H_.putalpha(al.point(lambda v:int(v*0.75)))
    H_.alpha_composite(txt_layer(s_,sz,col,cx,cy,maxw=maxw,glow=glow));return H_
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def trim(i,w):
    o=O+'w%02d.wav'%i
    if not os.path.exists(o):
        subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-af','silenceremove=start_periods=1:start_threshold=-35dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-35dB:start_silence=0.08,areverse,aformat=sample_rates=44100:channel_layouts=mono',o],check=True)
    return o
fr=O+'vig.png'
yy,xx=np.mgrid[0:H,0:W];r=np.minimum(1,np.sqrt(((xx-W/2)/(W*0.62))**2+((yy-H/2)/(H*0.7))**2))
v=Image.new('RGBA',(W,H),(10,12,24,0));v.putalpha(Image.fromarray((150*r*r+40).astype('uint8'),'L'));v.save(fr)
ROWS=['ضصثقفغعهخحج','شسيبلاتنمكط','ئءؤرلاىةوزظ']
def kbbg(path,st):
    text,sugg,hl=st
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    d.rounded_rectangle((260,330,1020,392),16,fill=(30,35,56,255),outline=ORG+(255,),width=3)
    if text: L.alpha_composite(txt_layer(text,44,WHT,640,361,maxw=700,glow=False))
    d.rounded_rectangle((260,402,1020,452),12,fill=(24,28,46,255))
    if sugg:
        d.rounded_rectangle((640-110,406,640+110,448),12,fill=ORG+(255,))
        L.alpha_composite(txt_layer(sugg,34,(20,20,30),640,427,maxw=200,glow=False))
    for r,row in enumerate(ROWS):
        n=len(row);kw=62;g=8;x0=640-(n*(kw+g)-g)/2
        for q,ch in enumerate(row):
            x=x0+q*(kw+g);y=468+r*74
            on=(ch==hl)
            d.rounded_rectangle((x,y,x+kw,y+64),10,fill=ORG+(255,) if on else (44,50,76,255))
            L.alpha_composite(txt_layer(ch,38,(20,20,30) if on else WHT,x+kw/2,y+32,maxw=60,glow=False))
    L.save(path)

def docbg(path,st):
    key,hl,col,tag=st;lines=DOCS[key]
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    d.rounded_rectangle((90,318,1190,700),22,fill=(22,26,44,255),outline=col+(255,),width=3)
    L.alpha_composite(txt_layer('MCV_Fahhemny_AI_Full_Website_Agent_Prompt.md',22,(130,136,160),640,340,maxw=900,glow=False))
    d.rounded_rectangle((1040,326,1176,358),10,fill=col+(255,))
    L.alpha_composite(txt_layer(tag,24,(15,15,25),1108,342,maxw=120,glow=False))
    n=len(lines);y0=392;sp=min(62,(690-y0)/n)
    for i,t in enumerate(lines):
        on=i in hl;y=y0+i*sp+sp/2-8
        f=font(34)
        cc=WHT if on else (120,126,150)
        if key in('heads','tech') and not on: cc=(100,106,128)
        if on: d.rounded_rectangle((110,y-sp/2+6,1170,y+sp/2-6),10,fill=col+(60,));d.rectangle((1160,y-sp/2+6,1170,y+sp/2-6),fill=col+(255,))
        isar=any('\u0600'<=c<='\u06ff' for c in t)
        sz=34;ff=font(sz)
        while ff.getlength(t)>1000 and sz>20: sz-=2;ff=font(sz)
        d.text((640,y),t,font=ff,fill=cc+(255,),anchor='mm',direction='rtl' if isar else 'ltr',language='ar' if isar else 'en')
    L.save(path)

CYL=['يفكر','يكتب','يشغّل','يشوف','يصلّح']
def cycbg(path,hl):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    xs=[1100-i*230 for i in range(5)];y0,y1=450,560
    for i,x in enumerate(xs):
        lit=(hl==i) or hl==9;done=(0<=hl<9 and i<hl)
        fill=ORG+(255,) if lit else ((90,50,30,255) if done else (24,28,46,255))
        d.rounded_rectangle((x-95,y0,x+95,y1),20,fill=fill,outline=ORG+(255,),width=4)
        L.alpha_composite(txt_layer(CYL[i],50,(20,20,30) if lit else WHT,x,(y0+y1)//2,maxw=170,glow=False))
        if i<4:
            ax=x-95-20;d.polygon([(ax-14,505),(ax+8,490),(ax+8,520)],fill=ORG+(255,))
    d.line((xs[4],y1+4,xs[4],625,xs[0],625,xs[0],y1+14),fill=ORG+(255,),width=6)
    d.polygon([(xs[0]-14,y1+22),(xs[0]+14,y1+22),(xs[0],y1+2)],fill=ORG+(255,))
    L.save(path)

def dgbg(path,st):
    mode,fwd,ret,hl=st
    labs=['زبون','جرسون','مطبخ'] if mode=='rest' else (['الطالب','السيرفر','Gemini'] if mode=='sec' else ['الموقع','API','Gemini'])
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    xs=[1060,640,220];y0,y1=430,550
    for i,x in enumerate(xs):
        lit=(hl==i)
        d.rounded_rectangle((x-120,y0,x+120,y1),22,fill=ORG+(255,) if lit else (24,28,46,255),outline=ORG+(255,),width=4)
        if mode=='sec' and i==1:
            lock(d,x,y0+34,ORG+(255,) if not lit else (20,20,30,255));L.alpha_composite(txt_layer(labs[i],44,(20,20,30) if lit else WHT,x,y1-24,maxw=210,glow=False))
        elif mode in('real','sec') and i==2:
            gi=Image.open('/tmp/b/s3/gem.png').convert('RGBA');gi.thumbnail((64,64));d.rounded_rectangle((x-42,y0+6,x+42,y0+82),16,fill=(250,250,250,255));L.alpha_composite(gi,(x-gi.width//2,y0+44-gi.height//2))
            L.alpha_composite(txt_layer(labs[i],38,(20,20,30) if lit else WHT,x,y1-20,maxw=200,glow=False))
        else:
            L.alpha_composite(txt_layer(labs[i],54,(20,20,30) if lit else WHT,x,(y0+y1)//2,maxw=210,glow=False))
    def arrow(xa,xb,y,on):
        c=ORG+(255,) if on else (70,76,100,255)
        d.line((xa,y,xb,y),fill=c,width=7)
        sgn=1 if xb>xa else -1
        d.polygon([(xb,y),(xb-sgn*22,y-14),(xb-sgn*22,y+14)],fill=c)
    arrow(xs[0]-125,xs[1]+125,470,fwd>=1);arrow(xs[1]-125,xs[2]+125,470,fwd>=2)
    arrow(xs[2]+125,xs[1]-125,525,ret>=1);arrow(xs[1]+125,xs[0]-125,525,ret>=2)
    L.save(path)

def lock(d,cx,cy,col):
    d.rounded_rectangle((cx-22,cy-8,cx+22,cy+26),6,fill=col)
    d.arc((cx-15,cy-34,cx+15,cy+2),180,360,fill=col,width=7)
def bankbg(path,n):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    d.rounded_rectangle((390,400,890,650),26,fill=(40,60,120,255),outline=ORG+(255,),width=4)
    d.rounded_rectangle((420,440,500,490),8,fill=(230,190,80,255))
    d.rectangle((390,520,890,555),fill=(20,24,44,255)) if False else None
    for g in range(4):
        L.alpha_composite(txt_layer('••••',54,WHT,520+g*115,590,maxw=110,glow=False))
    if n>=1: d.rounded_rectangle((690,430,860,490),12,fill=ORG+(255,));L.alpha_composite(txt_layer('PIN ••••',34,(20,20,30),775,460,maxw=160,glow=False))
    if n>=2: d.line((380,390,900,660),fill=RD+(255,),width=10);d.line((380,660,900,390),fill=RD+(255,),width=10)
    L.save(path)
def nobg(path,n):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    labs=['الكود','الشات','الفيديو','GitHub'];xs=[1090,830,570,310]
    for i,x in enumerate(xs):
        on=i<n
        d.rounded_rectangle((x-115,430,x+115,590),22,fill=(24,28,46,255),outline=(RD if on else (70,76,100))+(255,),width=4)
        if i==3:
            d.ellipse((x-42,438,x+42,522),fill=(245,245,245,255));gi=Image.open('/tmp/b/logos/github-mark.png').convert('RGBA');gi.thumbnail((80,80));L.alpha_composite(gi,(x-gi.width//2,480-gi.height//2))
            L.alpha_composite(txt_layer('GitHub',32,WHT,x,550,maxw=200,glow=False))
        else: L.alpha_composite(txt_layer(labs[i],48,WHT,x,510,maxw=210,glow=False))
        if on:
            d.line((x-70,440,x+70,580),fill=RD+(200,),width=8);d.line((x-70,580,x+70,440),fill=RD+(200,),width=8)
    L.save(path)
def envbg(path,hl):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    d.rounded_rectangle((240,330,1040,690),20,fill=(22,26,44,255),outline=ORG+(255,),width=3)
    L.alpha_composite(txt_layer('Environment Variables',30,(130,136,160),640,358,maxw=600,glow=False))
    d.line((640,385,640,680),fill=(70,76,100,255),width=3)
    L.alpha_composite(txt_layer('اسم',34,ORG,920,410,maxw=200,glow=False));L.alpha_composite(txt_layer('قيمة',34,ORG,360,410,maxw=200,glow=False))
    rows=['GEMINI_API_KEY','GEMINI_MODEL','AI_DAILY_LIMIT']
    for i,r in enumerate(rows):
        y=480+i*70;on=(hl==i) or hl==1 and i==0
        if on: d.rounded_rectangle((250,y-30,1030,y+30),10,fill=ORG+(55,))
        d.text((800,y),r,font=font(34),fill=WHT+(255,),anchor='mm')
        d.text((440,y),'• • • • • • • •',font=font(34),fill=(150,156,180,255),anchor='mm')
        if i==0: lock(d,300,y-4,ORG+(255,))
    L.save(path)
def cutbg(path,st=None):
    L=Image.new('RGBA',(W,H),(0,0,0,255));L.save(path)
def darkbg(path,states=None):
    L=Image.new('RGBA',(W,H),(14,17,30,255))
    if states is not None:
        d=ImageDraw.Draw(L);d.rounded_rectangle((200,500,1080,640),24,outline=ORG+(255,),width=5,fill=(24,28,46,255))
        if states: L.alpha_composite(txt_layer(states,70,WHT,640,570,maxw=800,glow=False))
    L.save(path)
def extra_paste(path,extra):
    if not extra: return
    L=Image.open(path).convert('RGBA')
    for e in extra:
        im=Image.open(e).convert('RGBA');im.thumbnail((380,150));L.alpha_composite(im,(640-im.width//2,520))
    L.save(path)
pieces=[];events=[];T=0.0;twavs=[]
for i,subs in enumerate(CARDS):
    w=trim(i,WAVS[i]);twavs.append(w);wd=dur(w)
    for k,s in enumerate(subs):
        t0=0.0 if k==0 else max(0.5,s['t']-LEAD)
        t1=wd if k==len(subs)-1 else max(0.5,subs[k+1]['t']-LEAD)
        pieces.append(dict(s,d=t1-t0,card=i,k=k));events.append((T+t0,'cam'))
    T+=wd
print('body total',round(T,2),'pieces',len(pieces))
for j,p in enumerate(pieces):
    out=O+'p%02d.mp4'%j;d=p['d']
    if os.path.exists(out+'.ok'):continue
    a=O+'a%02d.png'%j;b=O+'b%02d.png'%j
    if p['kind']=='ph':
        txt_layer_halo(p['cap'][0],50,WHT,380,300,640,False).save(a);txt_layer_halo(p['cap'][1],84,ORG,380,400,700,True).save(b)
        darkbg(O+'bgph.png')
        mk="drawbox=x=iw*0.04:y=ih*0.312:w=iw*0.30:h=ih*0.04:color=0x1e2028:t=fill,drawbox=x=iw*0.04:y=ih*0.385:w=iw*0.93:h=ih*0.072:color=0x1e2028:t=fill," if p['states'] else ""
        fgp="[1:v]"+mk+"scale=-2:690,setsar=1,fps=30[ph];[0:v][ph]overlay=1000-w/2:15[v0];[v0][2:v]overlay=0:0[v2];[v2][3:v]overlay=0:0,format=yuv420p[out]"
        cmd=['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',O+'bgph.png','-ss',str(p['ss']),'-t',f"{d:.3f}",'-i',p['clip'],'-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',a,'-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',b,'-filter_complex',fgp,'-map','[out]','-an','-c:v','libx264','-crf','24','-preset','veryfast','-r','30','-pix_fmt','yuv420p',out]
        subprocess.run(cmd,check=True);open(out+'.ok','w').write('1');continue
    clip=p['clip'];ss=p['ss'];eqs="eq=brightness=-0.25:saturation=0.9"
    if p['kind'] in('dark','type','kb','doc','cyc','dg','bank','no','env','cut'):
        states=p['states'] if p['kind'] in('type','kb') else None
        bs=O+'bs%02d.mp4'%j
        if p['kind'] in('dark','doc','cyc','dg','bank','no','env','cut'): {'dark':darkbg,'doc':docbg,'cyc':cycbg,'dg':dgbg,'bank':bankbg,'no':nobg,'env':envbg,'cut':cutbg}[p['kind']](*( [O+'bg%02d.png'%j] if p['kind'] in('dark','cut') else [O+'bg%02d.png'%j,p['states']] ));extra_paste(O+'bg%02d.png'%j,p.get('extra'));subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',O+'bg%02d.png'%j,'-c:v','libx264','-crf','24','-pix_fmt','yuv420p',bs],check=True)
        else:
            lst=[];n=len(states)
            for q,stt in enumerate(states):
                (kbbg if p['kind']=='kb' else darkbg)(O+'st%02d_%d.png'%(j,q),stt)
            seg=(d*0.85)/max(1,n-1) if n>1 else d
            with open(O+'sl%02d.txt'%j,'w') as f:
                for q in range(n):
                    f.write(f"file '{O}st{j:02d}_{q}.png'\nduration {seg if q<n-1 else max(0.1,d-seg*(n-1)):.3f}\n")
                f.write(f"file '{O}st{j:02d}_{n-1}.png'\n")
            subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'sl%02d.txt'%j,'-vf','fps=30,format=yuv420p','-t',f"{d:.3f}",'-c:v','libx264','-crf','24',bs],check=True)
        clip=bs;ss=0;eqs="eq=brightness=0"
    if p['band']:
        txt_layer_halo(p['cap'][0],56,WHT,640,300,1000,False).save(a)
        txt_layer_halo(p['cap'][1],110,ORG,640,420,1100,True).save(b);eqs="eq=brightness=-0.3:saturation=1"
    else:
        txt_layer(p['cap'][0],56,WHT,640,300,maxw=1000,glow=False).save(a);txt_layer(p['cap'][1],110,ORG,640,420,maxw=1100).save(b)
    if p['kind'] in('type','kb','doc','cyc','dg','bank','no','env'): txt_layer(p['cap'][0],56,WHT,640,120,maxw=1000,glow=False).save(a);txt_layer(p['cap'][1],100,ORG,640,250,maxw=1000).save(b)
    base=['-ss',str(ss),'-t',f"{d:.3f}",'-i',clip];vf=f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},{eqs},fps=30,setsar=1"
    vg='[bg]null[v1]' if (p['band'] or p['kind'] in('dark','type','kb')) else '[bg][1:v]overlay=0:0[v1]'
    fg=f"[0:v]{vf}[bg];{vg};[2:v]format=rgba,fade=t=in:st=0.12:d=0.15:alpha=1[l1];[3:v]format=rgba,fade=t=in:st=0.22:d=0.15:alpha=1[l2];[v1][l1]overlay=0:0[v2];[v2][l2]overlay=0:0,format=yuv420p[out]"
    open(O+'g%02d.txt'%j,'w').write(fg)
    cmd=['ffmpeg','-v','error','-y',*base,'-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',fr,'-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',a,'-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',b,
         '-filter_complex_script',O+'g%02d.txt'%j,'-map','[out]','-an','-c:v','libx264','-crf','24','-preset','veryfast','-r','30','-pix_fmt','yuv420p',out]
    subprocess.run(cmd,check=True);open(out+'.ok','w').write('1')
open(O+'list.txt','w').write(''.join(f"file '{O}p{j:02d}.mp4'\n" for j in range(len(pieces))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'list.txt','-c:v','libx264','-crf','20','-preset','veryfast','-r','30','-pix_fmt','yuv420p',O+'body_fix.mp4'],check=True)
fc=[];ins=[]
for i,w in enumerate(twavs): fc.append(f"[{i}:a]aformat=sample_rates=44100:channel_layouts=mono[n{i}]");ins+=['-i',w]
fc.append(''.join(f'[n{i}]' for i in range(len(twavs)))+f"concat=n={len(twavs)}:v=0:a=1,volume=0.9[nar]")
labels=['nar'];k=len(twavs)
for t,_ in events:
    ins+=['-i',B+'sfx1133.mp3'];fc.append(f"[{k}:a]aformat=sample_rates=44100:channel_layouts=mono,volume=0.5,adelay={int(t*1000)}[s{k}]");labels.append(f"s{k}");k+=1
fc.append('['+']['.join(labels)+"]amix=inputs=%d:normalize=0:duration=first,alimiter=limit=0.95[a]"%len(labels))
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[a]','-t',f"{T:.3f}",O+'body.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',O+'body_fix.mp4','-i',O+'body.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',OUT],check=True)
json.dump(dict(events=events,total=T),open(O+'ev.json','w'))
print('final',OUT,os.path.getsize(OUT)//1024,'KB')
