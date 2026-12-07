import subprocess,os,sys,json
# Section 6 build (v5 script): "الذكاء الاصطناعي بيشتغل إزاي؟". Usage: python3 section2.py OUT.mp4
# Mixkit stock + his live-site recording (first seconds) + typed-text scenes rendered from real text (no icons). SFX = Mixkit 1133 vol 0.5 at every text appearance.
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
src_top=src_top.replace("direction='rtl',language='ar'","direction=('rtl' if any('\\u0600'<=c<='\\u06ff' for c in s) else 'ltr'),language=('ar' if any('\\u0600'<=c<='\\u06ff' for c in s) else 'en')")
exec(src_top)
from PIL import Image,ImageDraw
import numpy as np
OUT=sys.argv[1]
B='/tmp/b/';O=B+'s16/b/';os.makedirs(O,exist_ok=True);ST=B+'s16/st/';D2='/downloads/'
SITE=D2+'site_login_test_v2.mp4'
S=lambda i:ST+str(i)+'.mp4'
import glob
def wv(t): return glob.glob(D2+'speech-20261206-'+t+'-*.wav')[0]
import glob as _g
WAVS=sorted(_g.glob(D2+'speech-20261207-140[6-9]*.wav'))
assert len(WAVS)==29
LEAD=0.2
def P(t,c,kind='clip',clip=None,ss=0,band=False,states=None,extra=None):return dict(t=t,cap=c,kind=kind,clip=clip,ss=ss,band=band,states=states,extra=extra)
T='/tmp/b/s16/st/'
def CYC(t,c,hl):return P(t,c,kind='cyc',states=hl)
def Q(t,c,clip,ss=0):return P(t,c,clip=clip,ss=ss,band=True)
def D(t,c):return P(t,c,kind='dark')
def DOC(t,c,key,hl,col,tag):return P(t,c,kind='doc',states=(key,hl,col,tag))
STK=lambda i:T+str(i)+'.mp4'
BL=(90,170,255);GR=(80,205,140);RD=(245,90,90);YL=(250,205,70)
DOCS={'dep':['- Do not say “deployed successfully” until the','public URL has been opened and tested.'],
'rls':['Enable RLS on every user-owned table.','- Profiles: user can select/update only their own row (`id = auth.uid()`).','- Lessons: owner can select/insert/update/delete only their own rows (`user_id = auth.uid()`).'],
'sk':['- Never use a service role/secret key in browser code.','Prefer user-scoped Supabase SSR clients for normal application operations.'],
'env':['Use the official Google Gen AI JavaScript SDK','from server-side code only.','Required environment variables:','- `GEMINI_API_KEY` (server secret; never `NEXT_PUBLIC_`)'],
'envex':['Create `.env.example` with names only, no values:','GEMINI_API_KEY=','GEMINI_MODEL='],
'api':["# 4. TECH STACK — USE CURRENT SUPPORTED VERSIONS","Do not guess package versions or copy outdated snippets.","Before implementation, check current official documentation for","Next.js, Supabase SSR, Gemini SDK/models, Vercel, and Railway."],
'cap':["## API quota and abuse prevention","- Implement a simple per-user daily cap configurable through AI_DAILY_LIMIT","(initial development value: 10 generation operations/day).","- Add a reasonable per-minute limit."]}
STK=lambda i:T+str(i)+'.mp4'
BL=(90,170,255);GR=(80,205,140);RD=(245,90,90);YL=(250,205,70)
def Q(t,c,clip,ss=0):return P(t,c,clip=clip,ss=ss,band=True)
def D(t,c):return P(t,c,kind='dark')
def DOC(t,c,key,hl,col,tag):return P(t,c,kind='doc',states=(key,hl,col,tag))
def DG(t,c,mode,fwd,ret,hl=-1):return P(t,c,kind='dg',states=(mode,fwd,ret,hl))
VCL=['/tmp/b/logos/vercel-triangle-white.png']
GHC=['/tmp/b/logos/ghcirc.png']
def VC(t,c):return P(t,c,kind='dark',extra=VCL)
def GH(t,c):return P(t,c,kind='dark',extra=GHC)
def SH(t,c,n):return P(t,c,kind='shop',states=n)
def PL(t,c,n):return P(t,c,kind='pl',states=n)
def EN(t,c,n):return P(t,c,kind='en',states=n)
def LK(t,c,n):return P(t,c,kind='lnk',states=n)
def CK(t,c,n):return P(t,c,kind='ck',states=n)
def DM(t,c,n=0):return P(t,c,kind='dm',states=n)
def PHN(t,c,ss):return P(t,c,kind='ph',clip='/downloads/video-3a431357.mp4',ss=ss,states=False)
def K(kind):return lambda t,c,n:P(t,c,kind=kind,states=n)
BX=K('bx');MK=K('mk');ML=K('ml');CMP=K('cmp');CL=K('cl')
DOCS['col']=['- Primary navy/indigo: `#243B80`','- Primary blue: `#3B82F6`']
L3=['يفهم غلط','ينفّذ غلط','يملا الفراغ'];L2=['تكتب بوضوح','تراجع']
def m(n,ic,st):return (n,ic,st)
CARDS=[
 [D(0,('أهم قسم','في الفيديو')),D(1.5,('في الفيديو','كله')),D(2.8,('الـ AI','بيغلط'))],
 [D(0,('مش لأنه','وحش')),D(1.3,('لكن لأنه','بيتوقع')),D(2.9,('توقعه','يطلع غلط'))],
 [D(0,('فيه حاجة','ممكن تلخبطك')),D(2.4,('الـ AI','بيمشي')),D(3.8,('على اللي','بتكتبه')),D(5.8,('وهو فعلاً','كده'))],
 [BX(0,('بس بيمشي','زي أي حد'),(L3,-1)),BX(2.2,('ممكن','يفهم غلط'),(L3,0)),BX(3.4,('أو','ينفّذ غلط'),(L3,1)),BX(4.6,('أو يملا','الفراغ'),(L3,2)),BX(5.8,('بحاجة غير','اللي في دماغك'),(L3,2))],
 [BX(0,('فشغلك','حاجتين'),(L2,-1)),BX(1.5,('تكتب','بوضوح'),(L2,0)),BX(2.4,('و','تراجع'),(L2,1))],
 [ML(0,('ست أخطاء','شائعة'),0)],
 [MK(0,('واحد',''),(1,'book',0)),MK(1.4,('معلومة','مش موجودة'),(1,'book',0)),MK(2.9,('أداة أو طريقة','قديمة'),(1,'book',0))],
 [MK(0,('','العلاج'),(1,'book',1)),MK(1.0,('اطلب منه','يفتح التوثيق'),(1,'book',1)),MK(2.6,('الرسمي','ويتأكد'),(1,'book',1)),DOC(4.2,('زي ما','برومبتنا عمل'),'api',[1,2,3],GR,'من البرومبت')],
 [MK(0,('اتنين',''),(2,'check',0)),MK(1.0,('بيقول','«خلصت»'),(2,'check',0)),MK(2.2,('وهو','مخلصش'),(2,'check',0))],
 [MK(0,('العلاج','إنت اللي تجرّب'),(2,'check',1)),MK(2.0,('','بنفسك'),(2,'check',1))],
 [MK(0,('تلاتة',''),(3,'btn',0)),MK(0.9,('أزرار','وهمية'),(3,'btn',0)),MK(2.2,('شكلها','شغال'),(3,'btn',0)),MK(3.4,('مبتعملش','حاجة'),(3,'btn',0)),MK(4.8,('زي النتيجة','الأولى'),(3,'btn',0))],
 [MK(0,('','العلاج'),(3,'btn',1)),MK(1.0,('دوس على','كل زرار'),(3,'btn',1))],
 [MK(0,('أربعة',''),(4,'key',0)),MK(1.0,('بيحط الأسرار','في الكود'),(4,'key',0))],
 [MK(0,('','العلاج'),(4,'key',1)),MK(0.8,('دوّر على','المفاتيح'),(4,'key',1)),MK(2.2,('في الكود','قبل ما ترفع'),(4,'key',1)),GH(3.0,('على','GitHub'))],
 [MK(0,('خمسة',''),(5,'shield',0)),MK(0.7,('بينسى','الأمان'),(5,'shield',0)),MK(2.1,('زي النتيجة','التانية'),(5,'shield',0))],
 [MK(0,('','العلاج'),(5,'shield',1)),MK(1.1,('اطلبه','صراحة'),(5,'shield',1)),MK(2.6,('وجرّب','بحسابين'),(5,'shield',1))],
 [MK(0,('ستة',''),(6,'chat',0)),MK(1.0,('بيتوه','في الشغل الطويل'),(6,'chat',0)),MK(2.5,('بعد محادثة','طويلة'),(6,'chat',0)),MK(3.8,('بينسى اللي','قلته في الأول'),(6,'chat',0))],
 [MK(0,('','العلاج'),(6,'chat',1)),MK(0.9,('قسّم الشغل','خطوات صغيرة'),(6,'chat',1)),MK(2.5,('وفكّره','بالقواعد المهمة'),(6,'chat',1))],
 [D(0,('الكلام ده','مش نظري')),D(1.7,('تلات أخطاء','حصلت فعلاً')),D(3.1,('في','مشروعنا'))],
 [CMP(0,('الأول','اللوجو'),('logo',0)),CMP(1.7,('طلبنا اسم','فهّمني'),('logo',1)),CMP(3.5,('هو كتبها','قهمني'),('logo',2)),CMP(5.4,('الحرف الأول','غلط'),('logo',3)),CMP(6.7,('والتشديد','اختفى'),('logo',4))],
 [CMP(0,('شكلها','حلو'),('logo',2)),CMP(1.2,('بس الاسم','غلط'),('logo',3)),CMP(2.5,('لو ما بصّيناش','كويس'),('logo',3)),CMP(3.8,('كانت هتتنشر','كده'),('logo',3))],
 [CMP(0,('التاني','الألوان'),('col',0)),CMP(1.3,('البرومبت','حدد ألوان'),('col',1)),DOC(2.7,('كحلي','وأزرق'),'col',[0,1],GR,'من البرومبت'),DOC(3.7,('بأكوادها',''),'col',[0,1],GR,'من البرومبت'),CMP(4.5,('اللي طلع','فعلاً'),('col',3)),CMP(5.6,('سماوي','فاتح'),('col',3))],
 [CMP(0,('البرومبت','قال'),('col',1)),CMP(1.2,('والـ AI','اختار غير كده'),('col',3)),CMP(2.7,('ولما ده','يحصل'),('col',3)),CMP(3.9,('بنقوله','صراحة'),('col',3)),CMP(5.1,('ارجع للألوان','المحددة'),('col',4)),CMP(6.5,('في البرومبت','بالكود'),('col',4))],
 [CMP(0,('التالت','اسم الريبو'),('repo',0)),CMP(1.0,('البرومبت','قال'),('repo',1)),CMP(2.2,('fahhemny-ai',''),('repo',1)),CMP(4.2,('هو سمّاه','fahmni'),('repo',2))],
 [CMP(0,('تفصيلة','صغيرة'),('repo',2)),D(1.3,('بتوري','القاعدة')),D(3.0,('راجع كل حاجة','بعينك')),D(5.0,('حتى اللي','شكله تمام'))],
 [BX(0,('المهارة','الحقيقية'),(L2,-1)),BX(1.5,('مش إنك تكتب','برومبت مثالي'),(['برومبت مثالي','تراجع بعينك'],-1)),BX(3.4,('المهارة','إنك تراجع'),(['برومبت مثالي','تراجع بعينك'],1)),BX(4.8,('النتيجة','بعينك'),(['برومبت مثالي','تراجع بعينك'],1))],
 [D(0,('تطبق ده','بسهولة')),CL(1.7,('قايمة','المراجعة'),0),CL(3.1,('خمس','حاجات'),0),CL(4.4,('افتح الرابط','من موبايل تاني'),1),CL(6.2,('مش اللي','بنيت عليه'),1),CL(7.2,('دوس على','كل زرار'),2)],
 [CL(0,('سجّل','بحسابين'),3),CL(1.8,('واحد بيشوف','بيانات التاني'),3),CL(3.7,('دوّر على','أي مفتاح أو سر'),4),CL(5.2,('في','الكود'),4),CL(6.3,('قارن الأسماء','والألوان'),5),CL(8.0,('باللي في','البرومبت'),5)],
 [D(0,('الجملة اللي','نفتكرها')),D(1.4,('الـ AI','بيغلط')),D(3.0,('والمراجعة','بعينك')),D(4.0,('هي','شغلك'))],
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

BLU=(90,170,255)
def xmark(d,x,y,r,col=RD):
    d.line((x-r,y-r,x+r,y+r),fill=col+(255,),width=9);d.line((x-r,y+r,x+r,y-r),fill=col+(255,),width=9)
def gh(L,x,y,sz):
    gi=Image.open('/tmp/b/logos/ghcirc.png').convert('RGBA');gi.thumbnail((sz,sz));L.alpha_composite(gi,(int(x-gi.width/2),int(y-gi.height/2)))
def chainbg(path,st):
    n,mode,desc=st
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    if mode=='one':
        d.ellipse((640-60,430-60,640+60,430+60),fill=ORG+(255,))
        if desc>=1:
            d.rounded_rectangle((420,520,860,600),16,fill=(24,28,46,255),outline=BLU+(255,),width=3)
            L.alpha_composite(txt_layer('وصف التغيير',38,WHT,640,560,maxw=400,glow=False))
        if desc>=2: d.polygon([(640,500),(625,520),(655,520)],fill=BLU+(255,))
        L.save(path);return
    xs=[1050-i*190 for i in range(n)]
    for i in range(n-1): d.line((xs[i],470,xs[i+1],470),fill=(70,76,100,255),width=8)
    for i,x in enumerate(xs):
        last=(i==n-1);col=ORG if last else BLU
        if last and mode=='lose': col=RD
        d.ellipse((x-34,470-34,x+34,470+34),fill=col+(255,))
        if desc:
            d.rounded_rectangle((x-70,530,x+70,580),12,fill=(24,28,46,255),outline=(BLU if desc==1 or i!=n-1 else ORG)+(255,),width=3)
            L.alpha_composite(txt_layer('وصف',30,WHT,x,555,maxw=120,glow=False))
        if last and mode=='lose': xmark(d,x,470,20,WHT)
    if mode=='back' and n>=2:
        x0,x1=xs[n-1],xs[n-2]
        d.line((x0,420,x0,370,x1,370,x1,420),fill=GR+(255,),width=7)
        d.polygon([(x1-14,420),(x1+14,420),(x1,446)],fill=GR+(255,))
        d.ellipse((x1-40,470-40,x1+40,470+40),outline=GR+(255,),width=6)
    L.save(path)
def repobg(path,st):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    push=st
    rx=(380 if push else 640)
    d.rounded_rectangle((rx-190,400,rx+190,620),24,fill=(24,28,46,255),outline=(ORG if push in(0,4) else BLU)+(255,),width=5)
    d.polygon([(rx-190,400),(rx-190,370),(rx-90,370),(rx-70,400)],fill=(ORG if push in(0,4) else BLU)+(255,))
    gh(L,rx,480,70)
    L.alpha_composite(txt_layer('Repository',44,WHT,rx,555,maxw=340,glow=False))
    if push:
        on=lambda k: push in k
        for y,lab,k in((450,'جهازك',(1,2)),(570,'Agent',(1,3))):
            lit=push in k or push==4 and False
            d.rounded_rectangle((820,y-45,1100,y+45),20,fill=ORG+(255,) if lit else (24,28,46,255),outline=ORG+(255,),width=4)
            L.alpha_composite(txt_layer(lab,48,(20,20,30) if lit else WHT,960,y,maxw=240,glow=False))
            c=ORG+(255,) if (lit or push in(4,)) else (70,76,100,255)
            d.line((815,y,600,510),fill=c,width=7)
        d.polygon([(572,510),(600,490),(604,524)],fill=(ORG if push in(1,2,3,4) else (70,76,100))+(255,))
    L.save(path)
def twobg(path,hl):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    for i,x in enumerate((900,380)):
        lit=(hl==i)
        d.rounded_rectangle((x-200,400,x+200,640),26,fill=ORG+(255,) if lit else (24,28,46,255),outline=ORG+(255,),width=5)
        if i==0:
            lock(d,x,480,(20,20,30,255) if lit else WHT+(255,));L.alpha_composite(txt_layer('الأمان',60,(20,20,30) if lit else WHT,x,585,maxw=340,glow=False))
        else:
            vi=Image.open('/tmp/b/logos/vercel-triangle-white.png').convert('RGBA');vi.thumbnail((90,90))
            if lit:
                bg=Image.new('RGBA',vi.size,(0,0,0,0));vi=Image.open('/tmp/b/logos/vercel-triangle.png').convert('RGBA');vi.thumbnail((90,90))
            L.alpha_composite(vi,(x-vi.width//2,480-vi.height//2));L.alpha_composite(txt_layer('Vercel',54,(20,20,30) if lit else WHT,x,585,maxw=340,glow=False))
    L.save(path)
def visbg(path,st):
    hl,sec=st
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    for i,(x,lab) in enumerate(((900,'عام'),(380,'خاص'))):
        lit=(hl==i)
        d.rounded_rectangle((x-200,400,x+200,640),26,fill=(24,28,46,255),outline=(ORG if lit else (70,76,100))+(255,),width=6)
        gh(L,x,470,60)
        L.alpha_composite(txt_layer(lab,56,WHT,x,575,maxw=340,glow=False))
        if i==1: lock(d,x+150,430,ORG+(255,))
        else:
            d.arc((x+130,400,x+170,436),180,340,fill=(150,156,180,255),width=6)
    if sec:
        cx,cy=(900,350) if sec==1 else (380,350)
        d.rounded_rectangle((cx-90,cy-28,cx+90,cy+28),14,fill=RD+(255,) if sec==1 else (60,64,86,255))
        L.alpha_composite(txt_layer('سر',38,WHT,cx,cy,maxw=160,glow=False))
        if sec==2: xmark(d,cx,cy,30)
    L.save(path)

GRN=(80,205,140)
def keyicon(d,x,y,col,sz=34):
    d.ellipse((x-sz,y-sz//2,x,y+sz//2),outline=col+(255,),width=7);d.line((x,y,x+sz*2,y),fill=col+(255,),width=7);d.line((x+sz*2-8,y,x+sz*2-8,y+16),fill=col+(255,),width=6);d.line((x+sz*2-24,y,x+sz*2-24,y+12),fill=col+(255,),width=6)
def xlbg(path,st):
    cols,rows,hl,tag=st
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    heads=['اسم','إيميل','تاريخ التسجيل'];cx=[880,640,400];cw=235
    d.rounded_rectangle((250,350,1030,680),14,fill=(22,26,44,255),outline=(70,76,100,255),width=3)
    for i,x in enumerate(cx):
        lit=cols>i
        d.rectangle((x-cw//2,360,x+cw//2,420),fill=ORG+(255,) if lit else (36,42,66,255),outline=(14,17,30,255),width=3)
        L.alpha_composite(txt_layer(heads[i],34,(20,20,30) if lit else (120,126,150),x,390,maxw=220,glow=False))
    for r in range(rows):
        y=435+r*58;on=(r==hl)
        d.rectangle((256,y-26,1024,y+26),fill=ORG+(70,) if on else (26,31,52,255) if r%2==0 else (22,26,44,255),outline=ORG+(255,) if on else None,width=3)
        for i,x in enumerate(cx):
            if i==0: L.alpha_composite(txt_layer('طالب '+str(r+1),32,WHT,x,y,maxw=200,glow=False))
            else: d.rounded_rectangle((x-70,y-8,x+70,y+8),6,fill=(70,76,100,255))
    if tag:
        d.rounded_rectangle((500,300,780,346),22,fill=GRN+(255,) if tag=='محفوظة' else BLU+(255,))
        L.alpha_composite(txt_layer(tag,32,(15,15,25),640,323,maxw=250,glow=False))
    L.save(path)
NAMES9=['profiles','lessons','study_outputs','flashcards','quizzes','quiz_questions','quiz_attempts','quiz_answers','lesson_files']
def tbbg(path,n):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    if n>=9:
        for k,nm in enumerate(NAMES9):
            r,c=divmod(k,3);x=900-c*260;y=420+r*95
            d.rounded_rectangle((x-120,y-36,x+120,y+36),14,fill=(24,28,46,255),outline=ORG+(255,),width=3)
            d.text((x,y),nm,font=font(28),fill=WHT+(255,),anchor='mm')
    else:
        labs=['الطلاب','الدروس','البطاقات','الاختبارات']
        for k,lb in enumerate(labs):
            x=1000-k*250;lit=n>k
            d.rounded_rectangle((x-100,430,x+100,590),18,fill=ORG+(255,) if lit else (24,28,46,255),outline=ORG+(255,) if lit else (70,76,100,255),width=4)
            L.alpha_composite(txt_layer(lb,38,(20,20,30) if lit else (110,116,140),x,510,maxw=180,glow=False))
    L.save(path)
def bldbg(path,mode):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    d.rounded_rectangle((330,340,950,690),10,fill=(24,28,46,255),outline=(90,96,125,255),width=4)
    d.rectangle((600,630,680,690),fill=(60,66,92,255))
    cols=[400,520,640,760,880]
    aps=[(x,y) for y in (400,490,580) for x in (410,530,650,770,880)] if False else [(x,y) for y in (395,490,585) for x in (400,520,760,880)]
    for k,(x,y) in enumerate(aps):
        col=(46,52,78,255);ol=(90,96,125,255)
        d.rounded_rectangle((x-42,y-30,x+42,y+30),8,fill=col,outline=ol,width=3)
        if mode>=1: lock(d,x,y-2,(150,156,180,255) if mode!=2 else (150,156,180,255))
    if mode in(2,3,4):
        x,y=880,395
        d.rounded_rectangle((x-42,y-30,x+42,y+30),8,fill=GRN+(255,),outline=WHT+(255,),width=4);lock(d,x,y-2,(20,20,30,255))
        keyicon(d,1050,395,GRN)
        d.line((1010,395,950,395),fill=GRN+(255,),width=5)
    if mode in(3,4):
        x,y=400,585;d.rounded_rectangle((x-42,y-30,x+42,y+30),8,fill=(70,40,40,255),outline=RD+(255,),width=4);xmark(d,x,y,22)
    L.save(path)
def kybbg(path,mode):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    for x,lab in((930,'المتصفح'),(350,'السيرفر')):
        d.rounded_rectangle((x-210,390,x+210,660),24,fill=(24,28,46,255),outline=(90,96,125,255),width=4)
        L.alpha_composite(txt_layer(lab,44,(150,156,180),x,430,maxw=380,glow=False))
    if mode>=1:
        keyicon(d,880,540,GRN);L.alpha_composite(txt_layer('عام',44,GRN,930,610,maxw=200,glow=False))
    if mode>=2:
        keyicon(d,300,540,ORG);lock(d,470,545,ORG+(255,));L.alpha_composite(txt_layer('سري',44,ORG,350,610,maxw=200,glow=False))
    if mode==3:
        d.line((560,500,720,500),fill=RD+(255,),width=7);d.polygon([(720,500),(695,486),(695,514)],fill=RD+(255,));xmark(d,640,500,26)
    L.save(path)

GRN=(80,205,140)
def shopbg(path,n):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    d.rectangle((440,470,840,680),fill=(30,36,60,255),outline=(90,96,125,255),width=4)
    d.polygon([(420,470),(860,470),(800,400),(480,400)],fill=(60,50,50,255),outline=ORG+(255,))
    d.rectangle((600,560,680,680),fill=(60,66,92,255)); d.rectangle((470,500,560,580),fill=(46,52,78,255));d.rectangle((720,500,810,580),fill=(46,52,78,255))
    if n>=1:
        d.rounded_rectangle((520,330,760,385),14,fill=ORG+(255,));L.alpha_composite(txt_layer('العنوان',40,(20,20,30),640,358,maxw=220,glow=False))
    if n>=2:
        d.rounded_rectangle((900,520,1100,590),14,fill=GRN+(255,));L.alpha_composite(txt_layer('مفتوح',44,(15,15,25),1000,555,maxw=180,glow=False))
    L.save(path)
def plbg(path,n):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    xs=[1000,640,280]
    for i,x in enumerate(xs):
        lit=(i==0 and n>=1) or (i==1 and n>=2) or (i==2 and n>=4)
        d.rounded_rectangle((x-120,400,x+120,540),24,fill=ORG+(255,) if lit else (24,28,46,255),outline=ORG+(255,),width=4)
        if i==0:
            gi=Image.open('/tmp/b/logos/ghcirc.png').convert('RGBA');gi.thumbnail((70,70));L.alpha_composite(gi,(x-35,420));L.alpha_composite(txt_layer('GitHub',32,(20,20,30) if lit else WHT,x,512,maxw=200,glow=False))
        elif i==1:
            vi=Image.open('/tmp/b/logos/vercel-triangle.png' if lit else '/tmp/b/logos/vercel-triangle-white.png').convert('RGBA');vi.thumbnail((60,60));L.alpha_composite(vi,(x-30,424));L.alpha_composite(txt_layer('Vercel',32,(20,20,30) if lit else WHT,x,512,maxw=200,glow=False))
        else:
            L.alpha_composite(txt_layer('رابط',52,(20,20,30) if lit else WHT,x,470,maxw=200,glow=False))
    for xa,xb,on in((875,765,n>=2),(515,405,n>=4)):
        c=ORG+(255,) if on else (70,76,100,255);d.line((xa,470,xb,470),fill=c,width=7);d.polygon([(xb,470),(xb+22,456),(xb+22,484)],fill=c)
    d.rounded_rectangle((520,580,760,650),18,fill=(24,28,46,255),outline=(90,96,125,255),width=3);lock(d,590,600,ORG+(255,))
    L.alpha_composite(txt_layer('متغيرات البيئة',34,WHT,690,615,maxw=170,glow=False))
    L.save(path)
def enbg(path,n):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    d.rounded_rectangle((520,390,1100,640),22,fill=(22,26,44,255),outline=ORG+(255,),width=3)
    L.alpha_composite(txt_layer('Vercel',30,(130,136,160),810,415,maxw=300,glow=False))
    for k,(lab,ltr) in enumerate((('GEMINI_API_KEY',True),('بيانات Supabase السرية',False))):
        y=490+k*80;on=(n==k+1)
        if on: d.rounded_rectangle((530,y-32,1090,y+32),10,fill=ORG+(70,))
        if ltr: d.text((980,y),lab,font=font(30),fill=WHT+(255,),anchor='mm')
        else: L.alpha_composite(txt_layer(lab,30,WHT,960,y,maxw=300,glow=False))
        d.text((690,y),'• • • • • • •',font=font(30),fill=(150,156,180,255),anchor='mm');lock(d,570,y-2,ORG+(255,))
    d.rounded_rectangle((140,430,420,600),20,fill=(24,28,46,255),outline=(90,96,125,255),width=4)
    L.alpha_composite(txt_layer('الكود',50,WHT,280,515,maxw=240,glow=False))
    if n>=3: xmark(d,280,515,60)
    L.save(path)
def lnkbg(path,n):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    d.rounded_rectangle((260,470,1020,570),50,fill=(24,28,46,255),outline=ORG+(255,) if n else (90,96,125,255),width=5)
    d.text((640,520),'fahmni-mcv-ai.vercel.app',font=font(46),fill=WHT+(255,),anchor='mm')
    if n:
        for k in range(7):
            x=330+k*100;d.ellipse((x-18,385,x+18,421),fill=BLU+(255,));d.rounded_rectangle((x-26,427,x+26,447),10,fill=BLU+(255,))
    L.save(path)
def ckbg(path,n):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    for x,lab in((930,'Vercel'),(350,'الموقع')):
        d.rounded_rectangle((x-210,400,x+210,650),24,fill=(24,28,46,255),outline=(90,96,125,255),width=4)
        L.alpha_composite(txt_layer(lab,46,WHT,x,445,maxw=380,glow=False))
    if n>=1:
        d.rounded_rectangle((830,510,1030,590),20,fill=GRN+(255,));L.alpha_composite(txt_layer('نجح',48,(15,15,25),930,550,maxw=180,glow=False))
    if n>=2: d.rounded_rectangle((250,510,450,590),20,fill=(60,40,40,255),outline=RD+(255,),width=3);xmark(d,350,550,24)
    L.save(path)
def dmbg(path,n):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    d.rounded_rectangle((680,460,1100,560),50,fill=(24,28,46,255),outline=ORG+(255,),width=5)
    d.text((890,510),'yoursite.com',font=font(44),fill=WHT+(255,),anchor='mm')
    d.line((660,510,520,510),fill=ORG+(255,),width=7);d.polygon([(500,510),(530,494),(530,526)],fill=ORG+(255,))
    d.rounded_rectangle((180,460,500,560),50,fill=(24,28,46,255),outline=(90,96,125,255),width=4)
    d.text((340,510),'fahmni-mcv-ai.vercel.app',font=font(22),fill=WHT+(255,),anchor='mm')
    L.save(path)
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

NEW={}
def _base():
    L=Image.new('RGBA',(W,H),(14,17,30,255));return L,ImageDraw.Draw(L)
def clock(d,x,y,r,col):
    d.ellipse((x-r,y-r,x+r,y+r),outline=col+(255,),width=6);d.line((x,y,x,y-r*0.65),fill=col+(255,),width=5);d.line((x,y,x+r*0.5,y),fill=col+(255,),width=5)
def badge(L,d,x,y,col,sz=1.0,lab='زائر'):
    w=int(190*sz);h=int(260*sz)
    d.rounded_rectangle((x-w//2,y-h//2,x+w//2,y+h//2),int(18*sz),fill=(24,28,46,255),outline=col+(255,),width=5)
    d.rounded_rectangle((x-int(30*sz),y-h//2+int(14*sz),x+int(30*sz),y-h//2+int(28*sz)),6,fill=col+(255,))
    d.ellipse((x-int(34*sz),y-int(60*sz),x+int(34*sz),y+int(8*sz)),fill=col+(255,))
    L.alpha_composite(txt_layer(lab,int(46*sz),WHT,x,y+int(60*sz),maxw=w-20,glow=False))
    d.rounded_rectangle((x-int(60*sz),y+int(92*sz),x+int(60*sz),y+int(106*sz)),5,fill=(70,76,100,255))
def tkbg(path,st):
    l,r=st;L,d=_base()
    for x,lit,lab in((930,l,'قطعة نص'),(350,r,'بطاقة دخول')):
        d.rounded_rectangle((x-250,340,x+250,690),26,fill=(22,26,44,255),outline=(ORG if lit else (70,76,100))+(255,),width=6 if lit else 3)
        L.alpha_composite(txt_layer(lab,40,WHT if lit else (120,126,150),x,375,maxw=440,glow=False))
    for i,t in enumerate(['الـ','ذكاء','الاصطناعي']):
        x=1100-[0,110,310][i]+(-[0,0,0][i]);w=[80,130,210][i]
        cx=1100-sum([90,140][:i])-w//2-i*14
        d.rounded_rectangle((cx-w//2,500,cx+w//2,580),14,fill=ORG+(255,) if l else (36,42,66,255))
        L.alpha_composite(txt_layer(t,36,(20,20,30) if l else (120,126,150),cx,540,maxw=w-10,glow=False))
    badge(L,d,350,540,ORG if r else (90,96,125),0.8)
    L.save(path)
def bdpath(path,n):
    bldbg(path,{0:0,1:1,2:2,3:2}[n]);L=Image.open(path).convert('RGBA');d=ImageDraw.Draw(L)
    if n==1:
        keyicon(d,1080,520,ORG);xmark(d,1120,520,46)
    if n==3:
        clock(d,1110,470,50,ORG);L.alpha_composite(txt_layer('مدة',40,ORG,1110,550,maxw=140,glow=False))
    L.save(path)
def tkpbg(path,n):
    L,d=_base()
    if n<3:
        for x,lab,ic in((1050,'Agent',0),(230,'Repository',1)):
            d.rounded_rectangle((x-150,430,x+150,590),24,fill=(24,28,46,255),outline=ORG+(255,),width=4)
            if ic: gh(L,x,480,60)
            L.alpha_composite(txt_layer(lab,40,WHT,x,555 if ic else 510,maxw=270,glow=False))
        d.line((890,510,390,510),fill=(70,76,100,255) if n==0 else ORG+(255,),width=7);d.polygon([(380,510),(405,496),(405,524)],fill=(70,76,100,255) if n==0 else ORG+(255,))
        if n==1: d.rounded_rectangle((590,440,690,490),14,fill=YL+(255,));L.alpha_composite(txt_layer('؟',44,(20,20,30),640,465,maxw=80,glow=False))
        if n==2: badge(L,d,640,420,ORG,0.5)
    else:
        d.rounded_rectangle((200,340,1080,690),22,fill=(22,26,44,255),outline=ORG+(255,),width=4)
        L.alpha_composite(txt_layer('Repository access',32,(130,136,160),640,365,maxw=700,glow=False))
        rows=[('ريبو واحد بس',1),('رفع الكود (Write)',1),('باقي الريبوهات',0),('الحساب كله',0)]
        for i,(t,ok) in enumerate(rows):
            y=430+i*62;col=GRN if ok else RD
            d.rounded_rectangle((230,y-26,1050,y+26),12,fill=col+(50,))
            L.alpha_composite(txt_layer(t,34,WHT,860,y,maxw=300,glow=False))
            if ok: d.line((300,y,318,y+16,350,y-16),fill=col+(255,),width=8)
            else: xmark(d,325,y,13,col)
    L.save(path)
def pmbg(path,n):
    L,d=_base()
    if n==0:
        d.rounded_rectangle((760,400,1120,640),24,fill=(24,28,46,255),outline=RD+(255,),width=4)
        lock(d,940,470,WHT+(255,));L.alpha_composite(txt_layer('الباسورد',44,WHT,940,580,maxw=300,glow=False));xmark(d,940,520,100,RD)
        badge(L,d,380,520,GRN,0.9)
    elif n in(1,2):
        d.rounded_rectangle((300,340,980,690),24,fill=(22,26,44,255),outline=ORG+(255,),width=4)
        for i,(t,on) in enumerate((('قراءة',1),('كتابة',n==1 and 0 or 0))):
            y=430+i*110;L.alpha_composite(txt_layer(t,48,WHT,820,y,maxw=240,glow=False))
            d.rounded_rectangle((380,y-28,500,y+28),28,fill=(GRN if on else (70,76,100))+(255,))
            cx=470 if on else 410;d.ellipse((cx-22,y-22,cx+22,y+22),fill=WHT+(255,))
        if n==2: d.rounded_rectangle((330,540,950,640),16,outline=YL+(255,),width=5);L.alpha_composite(txt_layer('يقرا بس ولا يكتب؟',44,YL,640,590,maxw=560,glow=False))
        else: L.alpha_composite(txt_layer('صلاحيات',44,ORG,640,620,maxw=500,glow=False))
    else:
        badge(L,d,760,510,ORG,1.0);clock(d,430,500,90,ORG);L.alpha_composite(txt_layer('مدة محددة',44,ORG,430,640,maxw=300,glow=False))
    L.save(path)
def delbg(path,n):
    L,d=_base()
    d.rounded_rectangle((760,400,1120,640),24,fill=(24,28,46,255),outline=(90,96,125,255),width=4)
    lock(d,940,470,WHT+(255,));L.alpha_composite(txt_layer('باسوردك',44,WHT,940,580,maxw=300,glow=False))
    if n>=2: d.ellipse((1070,380,1130,440),fill=GRN+(255,));d.line((1085,410,1098,424,1118,396),fill=(15,15,25,255),width=7)
    if n==1: badge(L,d,400,515,RD,0.9);xmark(d,400,515,100,RD)
    else: badge(L,d,400,515,(90,96,125) if n==2 else ORG,0.9)
    if n==2: xmark(d,400,515,100,RD)
    L.save(path)
def rlbg(path,n):
    L,d=_base()
    if n==0:
        for i,(t,v) in enumerate((('قراءة',1),('كتابة',0),('الحساب كله',0))):
            y=430+i*85;L.alpha_composite(txt_layer(t,40,WHT,940,y,maxw=260,glow=False))
            d.rounded_rectangle((300,y-8,800,y+8),8,fill=(60,66,92,255));d.rounded_rectangle((300,y-8,300+(380 if v else 40),y+8),8,fill=ORG+(255,))
    elif n==1:
        badge(L,d,640,500,RD,1.0,'مسرّب')
        d.polygon([(640,340),(600,400),(680,400)],fill=RD+(255,))
    else:
        badge(L,d,900,500,(90,96,125),0.9);xmark(d,900,500,90,RD)
        d.line((760,500,520,500),fill=ORG+(255,),width=6);d.polygon([(500,500),(530,486),(530,514)],fill=ORG+(255,))
        badge(L,d,360,500,GRN,0.9,'جديد')
    L.save(path)
def frbbg(path,n):
    L,d=_base()
    labs=['شات','الكود','صورة'];xs=[1010,640,270]
    for i,x in enumerate(xs):
        on=(n>=1 and i==2) or (n>=2 and i==1) or (n>=3 and i==0)
        d.rounded_rectangle((x-150,420,x+150,620),24,fill=(24,28,46,255),outline=(RD if on else (70,76,100))+(255,),width=5)
        badge(L,d,x,505,ORG,0.45,'')
        L.alpha_composite(txt_layer(labs[i],44,WHT,x,585,maxw=260,glow=False))
        if on: xmark(d,x,520,70,RD)
    L.save(path)
def secbg(path,st=None):
    L,d=_base()
    badge(L,d,640,500,ORG,1.2,'سر');lock(d,640,340,ORG+(255,))
    L.save(path)
NEW={'tk':tkbg,'bd':bdpath,'tkp':tkpbg,'pm':pmbg,'del':delbg,'rl':rlbg,'frb':frbbg,'sec':secbg}

def bxbg(path,st):
    labs,hl=st;L,d=_base();n=len(labs);wd=300 if n==3 else 400;gap=40
    x0=640+(n-1)*(wd+gap)/2
    for i,t in enumerate(labs):
        x=x0-i*(wd+gap);lit=(hl==i)
        d.rounded_rectangle((x-wd/2,420,x+wd/2,600),24,fill=ORG+(255,) if lit else (24,28,46,255),outline=ORG+(255,),width=4)
        L.alpha_composite(txt_layer(t,44,(20,20,30) if lit else WHT,x,510,maxw=wd-30,glow=False))
    L.save(path)
PROB={1:'معلومة مش موجودة',2:'«خلصت» ومخلصش',3:'زرار شكله شغال',4:'سر في الكود',5:'ناسي الأمان',6:'نسي اللي قلته'}
CURE={1:'التوثيق الرسمي',2:'جرّب بنفسك',3:'دوس على كل زرار',4:'دوّر على المفاتيح',5:'جرّب بحسابين',6:'خطوات صغيرة'}
def icon(L,d,ic,x,y,col):
    if ic=='book':
        d.rounded_rectangle((x-70,y-45,x-4,y+45),8,outline=col+(255,),width=6);d.rounded_rectangle((x+4,y-45,x+70,y+45),8,outline=col+(255,),width=6)
    elif ic=='check':
        d.line((x-50,y,x-15,y+35,x+55,y-40),fill=col+(255,),width=12)
    elif ic=='btn':
        d.rounded_rectangle((x-70,y-30,x+70,y+30),16,outline=col+(255,),width=6);d.polygon([(x+30,y+10),(x+30,y+60),(x+46,y+46),(x+62,y+70),(x+72,y+64),(x+56,y+40),(x+76,y+38)],fill=col+(255,))
    elif ic=='key':
        keyicon(d,x-40,y,col,30)
    elif ic=='shield':
        d.polygon([(x-55,y-45),(x+55,y-45),(x+55,y+5),(x,y+55),(x-55,y+5)],outline=col+(255,),width=7)
    elif ic=='chat':
        d.rounded_rectangle((x-70,y-45,x+70,y+25),18,outline=col+(255,),width=6);d.polygon([(x-30,y+25),(x-45,y+55),(x-5,y+25)],fill=col+(255,))
def mkbg(path,st):
    n,ic,stage=st;L,d=_base();col=GRN if stage else RD
    d.ellipse((1010-65,430-65,1010+65,430+65),fill=ORG+(255,));L.alpha_composite(txt_layer(str(n),90,(20,20,30),1010,430,maxw=100,glow=False))
    d.rounded_rectangle((150,350,860,690),26,fill=(22,26,44,255),outline=col+(255,),width=5)
    L.alpha_composite(txt_layer('العلاج' if stage else 'الغلط',44,col,500,390,maxw=500,glow=False))
    icon(L,d,ic,330 if True else 0,520,col)
    L.alpha_composite(txt_layer((CURE if stage else PROB)[n],42,WHT,640,520,maxw=330,glow=False))
    if ic=='check' and not stage: xmark(d,330,520,40,RD)
    if ic=='btn' and not stage: pass
    L.save(path)
def mlbg(path,hl):
    L,d=_base()
    for i in range(6):
        r,c=divmod(i,3);x=1000-c*300;y=410+r*140
        d.rounded_rectangle((x-135,y-55,x+135,y+55),18,fill=(24,28,46,255),outline=ORG+(255,),width=3)
        d.ellipse((x+90,y-45,x+130,y-5),fill=ORG+(255,));L.alpha_composite(txt_layer(str(i+1),30,(20,20,30),x+110,y-25,maxw=30,glow=False))
        L.alpha_composite(txt_layer(PROB[i+1],28,WHT,x-10,y+14,maxw=210,glow=False))
    L.save(path)
def cmpbg(path,st):
    kind,n=st;L,d=_base()
    for x,lab,col in((930,'المطلوب',GRN),(350,'اللي حصل',RD)):
        d.rounded_rectangle((x-270,335,x+270,695,),26,fill=(22,26,44,255),outline=col+(255,),width=4)
        L.alpha_composite(txt_layer(lab,36,col,x,370,maxw=400,glow=False))
    L.alpha_composite(txt_layer('من البرومبت',24,(130,136,160),930,670,maxw=300,glow=False))
    if kind=='logo':
        if n>=1: L.alpha_composite(txt_layer('فهّمني',120,WHT,930,520,maxw=480,glow=False))
        if n>=2: L.alpha_composite(txt_layer('قهمني',120,WHT,350,520,maxw=480,glow=False))
        if n>=3:
            f=font(120);w=f.getlength('قهمني');d.ellipse((350+w/2-70,520-62,350+w/2+8,520+62),outline=RD+(255,),width=7)
        if n>=4:
            d.rounded_rectangle((930-30,430,930+50,490),14,outline=YL+(255,),width=6)
            L.alpha_composite(txt_layer('التشديد ناقص',30,YL,350,620,maxw=300,glow=False))
    elif kind=='col':
        if n>=1:
            for k,(cc,t) in enumerate(((0x24,0x3B,0x80),'#243B80'),(((0x3B,0x82,0xF6)),'#3B82F6')) if False else []: pass
            for k,(cc,t) in enumerate((((36,59,128),'#243B80'),((59,130,246),'#3B82F6'))):
                y=470+k*100;d.rounded_rectangle((690,y-35,800,y+35),12,fill=cc+(255,));d.text((880,y),t,font=font(40),fill=WHT+(255,),anchor='mm',direction='ltr',language='en')
        if n>=3:
            d.rounded_rectangle((250,435,360,505),12,fill=(135,206,250,255));L.alpha_composite(txt_layer('سماوي فاتح',38,WHT,350,555,maxw=300,glow=False))
        if n>=4:
            d.rounded_rectangle((250,435,360,505),12,fill=(36,59,128,255));d.line((400,470,420,490,455,445),fill=GRN+(255,),width=9)
    elif kind=='repo':
        if n>=1: d.text((930,520),'fahhemny-ai',font=font(54),fill=WHT+(255,),anchor='mm',direction='ltr',language='en')
        if n>=2:
            d.text((350,520),'fahmni',font=font(54),fill=WHT+(255,),anchor='mm',direction='ltr',language='en')
            L.alpha_composite(txt_layer('الرابط الحي: fahmni-mcv-ai.vercel.app',24,(130,136,160),350,670,maxw=500,glow=False))
    L.save(path)
CLI=['افتح الرابط من موبايل تاني','دوس على كل زرار','سجّل بحسابين وقارن البيانات','دوّر على أي مفتاح أو سر في الكود','قارن الأسماء والألوان باللي في البرومبت']
def clbg(path,n):
    L,d=_base()
    d.rounded_rectangle((150,335,1130,695),22,fill=(22,26,44,255),outline=ORG+(255,),width=3)
    for i,t in enumerate(CLI):
        y=380+i*62;done=(i<n-1);cur=(i==n-1)
        if cur: d.rounded_rectangle((165,y-26,1115,y+26),12,fill=ORG+(60,))
        d.rounded_rectangle((1040,y-18,1076,y+18),8,outline=(GRN if done else ORG if cur else (90,96,125))+(255,),width=4,fill=GRN+(255,) if done else None)
        if done: d.line((1046,y,1055,y+10,1072,y-12),fill=(15,15,25,255),width=5)
        L.alpha_composite(txt_layer(t,36,WHT if (done or cur) else (120,126,150),560,y,maxw=900,glow=False))
    L.save(path)
NEW.update({'bx':bxbg,'mk':mkbg,'ml':mlbg,'cmp':cmpbg,'cl':clbg})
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
    if p['kind'] in('dark','type','kb','doc','cyc','dg','bank','no','env','cut','shop','pl','en','lnk','ck','dm','tk','bd','tkp','pm','del','rl','frb','sec','bx','mk','ml','cmp','cl'):
        states=p['states'] if p['kind'] in('type','kb') else None
        bs=O+'bs%02d.mp4'%j
        if p['kind'] in('dark','doc','cyc','dg','bank','no','env','cut','shop','pl','en','lnk','ck','dm','tk','bd','tkp','pm','del','rl','frb','sec','bx','mk','ml','cmp','cl'): {'dark':darkbg,'doc':docbg,'cyc':cycbg,'dg':dgbg,'bank':bankbg,'no':nobg,'env':envbg,'cut':cutbg,'shop':shopbg,'pl':plbg,'en':enbg,'lnk':lnkbg,'ck':ckbg,'dm':dmbg,**NEW}[p['kind']](*( [O+'bg%02d.png'%j] if p['kind'] in('dark','cut') else [O+'bg%02d.png'%j,p['states']] ));extra_paste(O+'bg%02d.png'%j,p.get('extra'));subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',O+'bg%02d.png'%j,'-c:v','libx264','-crf','24','-pix_fmt','yuv420p',bs],check=True)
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
    if p['kind'] in('type','kb','doc','cyc','dg','bank','no','env','shop','pl','en','lnk','ck','dm','tk','bd','tkp','pm','del','rl','frb','sec','bx','mk','ml','cmp','cl'): txt_layer(p['cap'][0],56,WHT,640,120,maxw=1000,glow=False).save(a);txt_layer(p['cap'][1],100,ORG,640,250,maxw=1000).save(b)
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
