import sys,os,re,json,wave,subprocess,glob,math
sys.path.insert(0,'/downloads/v3/full')
import numpy as np
import render as R
from render import *
SP='/downloads/'
WAV=['speech-20261204-154741-6f3951bd','speech-20261204-154744-736bad7f','speech-20261204-154747-e0cbf2c6','speech-20261204-154752-9c1b6eb0','speech-20261204-154802-6aa15f24','speech-20261204-154806-7b3f5105','speech-20261204-154809-6900e4f1','speech-20261204-154812-6d922666','speech-20261204-154815-a84dc021']
TXT=[
"لو قلتلك إن الموقع ده اتعمل من برومبت كتبته على الموبايل... هتصدق؟ بس الحقيقة إن نفس الذكاء الاصطناعي ممكن يديك موقع شكله وحش جداً، أو موقع زي ده. والفرق كله في طريقة الكلام معاه. هوريك الفرق قدامك.",
"شايف الموقع ده؟ اسمه فهّمني AI. موقع عربي للطلاب: تحط الدرس، فيشرحه ببساطة ويلخصه ويعملك كروت مذاكرة ويختبرك. زي مدرس خصوصي في جيبك.",
"رسالة بتكتبها للذكاء الاصطناعي، زي ما بتقول للأسطى إنت عايز إيه.",
"تقوله \"اعملي موقع للمذاكرة\". بس كده. زي ما تقول لأسطى النقاش \"دهنلي الشقة\". هيدهن، بس بأي لون وبأي طريقة؟ إنت ما قلتش. فالنتيجة موقع عادي مش مناسب لطالب مصري. الذكاء الاصطناعي مش غلطان، إنت اللي ما حددتش.",
"كتبنا برومبت منظم مقسوم أقسام، كل قسم بيقول حاجة محددة، زي \"عايز شقة تلات أوض، سيراميك أبيض، مطبخ أمريكاني\". وكل قسم نبعته، بنشوف طلع منه إيه: الدور والمهمة: إنت مين وهتبني إيه. النتيجة: فهم الفكرة. المشكلة: الطالب اللي هيستخدم الموقع. النتيجة: موقع للطالب المصري فعلاً. الوظايف: شرح، ملخص، كروت، اختبار. النتيجة: الشاشات اللي شايفها. الشكل: الألوان والخط والموبايل الأول. النتيجة: الشكل العربي من اليمين للشمال.",
"برومبت عادي زي \"دهنلي الشقة\"، ومنظم زي ما تديه رسم ومقاسات وألوان. الأول تفضل تصلح فيه، والتاني بيطلع قريب من دماغك من أول مرة.",
"الرسالة بعتناها لأجنت، زي مقاول شاطر بينفذ: يكتب الكود ويجربه ويصلح الغلط. والكود هو الأوامر اللي بتشغل الموقع، زي الطوب والأسمنت.",
"ده مش معناه إن المبرمجين مش لازمين. إنت اللي لازم تتأكد إن البيت مظبوط قبل ما تسكن فيه.",
"في الفيديو هتشوف الرحلة كاملة، ولو كملت للآخر هتعرف تكتب برومبت زي ده بنفسك حتى لو عمرك ما كتبت كود."]
TITLE=['لو قلتلك؟','موقع فهّمني AI','يعني إيه برومبت؟','برومبت عادي','البرومبت بتاعنا','الفرق','الأجنت','الصراحة','الوعد']
HERO=['help-circle','graduation-cap','message-square-text','message-square-text','list-ordered','git-compare','bot','shield-check','rocket']
LAY=['phone','phone','hero','wide','hero','compare','hero','hero','hero']
M_=lambda k,i,ic,lab:(k,i,ic,lab)
TERMS=[
 [('برومبت','message-square-text','برومبت'),('الموبايل','smartphone','موبايل'),('وحش','thumbs-down','موقع شكله وحش'),('الفرق','git-compare','الفرق')],
 [('الدرس','book-open','الدرس'),('يلخصه','file-text','ملخص'),('كروت','layers','كروت مذاكرة'),('يختبرك','list-checks','اختبار'),('خصوصي','graduation-cap','مدرس خصوصي')],
 [('رسالة','mail','رسالة'),('للأسطى','hammer','الأسطى')],
 [('اعملي','message-square-text','"اعملي موقع للمذاكرة"'),('النقاش','paint-roller','أسطى النقاش'),('دهنلي','brush','"دهنلي الشقة"'),('لون','palette','أي لون؟'),('مناسب','x','مش مناسب لطالب مصري')],
 [('منظم','layers','برومبت منظم'),('الدور','user-cog','الدور والمهمة|فهم الفكرة'),('المشكلة','target','المشكلة|موقع للطالب المصري'),('الوظايف','list-checks','الوظايف|الشاشات اللي شايفها'),('الشكل','palette','الشكل|عربي يمين لشمال')],
 [('عادي','x','برومبت عادي'),('منظم','check','برومبت منظم'),('رسم','ruler','رسم ومقاسات'),('قريب','target','قريب من دماغك')],
 [('لأجنت','bot','أجنت'),('مقاول','hard-hat','مقاول شاطر'),('الكود','code','الكود'),('الطوب','blocks','طوب وأسمنت')],
 [('المبرمجين','users','المبرمجين'),('تتأكد','shield-check','تتأكد'),('البيت','house','البيت مظبوط')],
 [('الرحلة','route','الرحلة كاملة'),('برومبت','message-square-text','برومبت'),('عمرك','sprout','حتى لو مبتدئ')]]
def rd(p):
    w=wave.open(p);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float)/32768;return x,sr
def strip(s):return re.sub('[\u064b-\u0652\u0640]','',s)
def timing(k):
    x,sr=rd(SP+WAV[k]+'.wav');D=len(x)/sr;h=int(.01*sr);n=len(x)//h
    e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1));thr=max(.012,.08*np.percentile(e,95));v=(e>thr).astype(float)
    M=np.concatenate([[0],np.cumsum(v)])*.01;V=M[-1]
    inv=lambda m:float(np.interp(m,M,np.arange(len(M))*.01))
    t=TXT[k];sents=[s for s in re.split(r'(?<=[.؟?!:])\s+',t) if s.strip()]
    # silences
    sil=[];i=0
    while i<n:
        if v[i]==0:
            j=i
            while j<n and v[j]==0:j+=1
            if (j-i)>=14 and i>5 and j<n-5:sil.append((i*.01+j*.01)/2)
            i=j
        else:i+=1
    tot=sum(len(s) for s in sents);cum=0;b=[inv(0)]
    for s in sents[:-1]:
        cum+=len(s);tt=inv(V*cum/tot)
        c=min(sil,key=lambda z:abs(z-tt),default=None)
        b.append(c if c is not None and abs(c-tt)<.7 and c>b[-1]+.4 else tt)
    b.append(inv(V))
    words=[]
    for si,s in enumerate(sents):
        ws=[w for w in s.split() if not re.fullmatch(r'\d+[.)]?',w)]
        wt=[len(strip(w))+1.2 for w in ws];c=sum(wt);ma=np.interp(b[si],np.arange(len(M))*.01,M);mb=np.interp(b[si+1],np.arange(len(M))*.01,M);acc=0
        for w,q in zip(ws,wt):
            words.append((inv(ma+(mb-ma)*acc/c),w));acc+=q
    chunks=[];cur=[]
    for t0,w in words:
        cur.append((t0,w))
        if len(cur)>=8 or (len(cur)>=4 and re.search(r'[،,.؟:]$',w)):chunks.append(cur);cur=[]
    if cur:
        if chunks and len(cur)<3:chunks[-1]+=cur
        else:chunks.append(cur)
    terms=[];used=set()
    for key,ic,lab in TERMS[k]:
        for t0,w in words:
            if key in strip(w) and (key,lab) not in used:
                used.add((key,lab));terms.append((t0,ic,lab));break
    terms.sort();fx=[]
    for i,(tm,ic,lab) in enumerate(terms):
        if i and tm-fx[-1][0]<.8:tm=fx[-1][0]+.8
        fx.append((tm,ic,lab))
    return dict(dur=D,words=words,chunks=chunks,terms=fx,bounds=b)
_c2={}
def card2(ic,lab,pi,light):
    k=(ic,lab,pi,light)
    if k in _c2:return _c2[k]
    CW,CH=550,220;main,_,sub=lab.partition('|')
    c=Image.new('RGBA',(CW+120,CH+120),(0,0,0,0));c.alpha_composite(shadow((CW,CH),44,22,70 if light else 120),(16,30))
    d=ImageDraw.Draw(c);d.rounded_rectangle((60,60,60+CW,60+CH),44,fill=(255,255,255,255) if light else (255,255,255,30),outline=(228,225,217,255) if light else (255,255,255,60),width=3)
    c.alpha_composite(tile('lu',ic,TILEC[pi%len(TILEC)],150),(60+CW-35-150,60+(CH-150)//2))
    col=INK if light else (255,255,255);sc=(90,92,102) if light else (200,205,225)
    sz=54
    while font(sz).getlength(main,direction='rtl')>CW-250 and sz>26:sz-=2
    f=font(sz);tw=f.getlength(main,direction='rtl');xr=60+CW-35-150-28
    y=60+CH/2-sz*.85-(22 if sub else 0)
    d.text((xr-tw,y),main,font=f,fill=col,direction='rtl',language='ar')
    if sub:
        s2=36
        while font(s2,False).getlength(sub,direction='rtl')>CW-250 and s2>22:s2-=2
        f2=font(s2,False);d.text((xr-f2.getlength(sub,direction='rtl'),60+CH/2+14),sub,font=f2,fill=sc,direction='rtl',language='ar')
    _c2[k]=c;return c
def caption2(im,pt,d,light,cx):
    col=INK if light else (255,255,255);cur=None
    for ch in d['chunks']:
        if ch[0][0]-.02<=pt:cur=ch
    if cur is None:return
    idx=d['chunks'].index(cur);nxt=d['chunks'][idx+1][0][0] if idx+1<len(d['chunks']) else d['dur']+.3
    if pt>nxt-.02:return
    mg=[]
    for t0,w in cur:
        if mg and re.fullmatch(r'[A-Za-z0-9.\-+#]+',w) and re.search('[A-Za-z]',mg[-1][1]) and re.fullmatch(r'[A-Za-z0-9.\-+# ]+',mg[-1][1]):mg[-1]=(mg[-1][0],mg[-1][1]+' '+w)
        else:mg.append((t0,w))
    cur=mg;MAXW=1080 if cx>1100 else 1500
    def lay(size):
        sp=int(size*.28);items=[wimg(w,size,col) for _,w in cur];lines=[[]];cw=0
        for (t0,w),(img,tw) in zip(cur,items):
            if cw+tw+(sp if lines[-1] else 0)>MAXW and lines[-1]:lines.append([]);cw=0
            lines[-1].append((t0,img,tw));cw+=tw+(sp if len(lines[-1])>1 else 0)
        return lines,sp
    lines,sp=lay(60)
    if len(lines)>2:lines,sp=lay(50)
    out=clamp((nxt-pt)/.15);n=len(lines);y0=940-(n-1)*45
    for li,ln in enumerate(lines):
        tot=sum(t for _,_,t in ln)+sp*(len(ln)-1);x=cx+tot/2
        for t0,img,tw in ln:
            u=clamp((pt-t0)/.22)
            if u>0:paste_s(im,img,x-tw/2,y0+li*90+22*(1-oc(u)),.75+.25*ob(u) if u<1 else 1,clamp(u*2.5)*out)
            x-=tw+sp
def badge(im,txt,x,y,col=RED):
    f=font(40);tw=int(f.getlength(txt,direction='rtl'));d=ImageDraw.Draw(im)
    d.rounded_rectangle((x,y,x+tw+44,y+66),22,fill=col);d.text((x+22,y+6),txt,font=f,fill=(255,255,255),direction='rtl',language='ar')
def frame_box(im,x,y,w,h,r=26):
    L=shadow((w,h),r,24,110);im.alpha_composite(L,(x-48,y-48+12));ImageDraw.Draw(im).rounded_rectangle((x-6,y-6,x+w+6,y+h+6),r+4,fill=(14,15,19,255))
MB={}
def mb(seg):
    if seg not in MB:MB[seg]=(R.mask_boxes(seg) or {},len(glob.glob(f'/downloads/v3/full/seg/{seg:02d}/*.jpg')))
    return MB[seg]
def foot(seg,t):
    m,n=mb(seg);return R.get_foot(seg,int(t*30),m,n)
SRC={0:('s',1,36.0,48.5),1:('s',31,24.0,36.0)}
def compose2(k,d,t):
    c=BGS[(k+1)%len(BGS)];light=sum(c)/3>150;im=bg(c).copy();col=INK if light else (255,255,255);lay=LAY[k];pi=k
    cx=1300
    if lay=='phone':
        _,seg,a,b=SRC[k];tt_=a+(b-a)*min(1,t/d['dur'])
        im.alpha_composite(R.phone_layer());im.paste(foot(seg,tt_),(135,55))
    elif lay=='hero':
        bt=1+.035*math.sin(t*2.6);u0=clamp(t/.6)
        for rr,al in ((300,40),(380,24)):
            ring=Image.new('RGBA',(rr*2+20,rr*2+20),(0,0,0,0));ImageDraw.Draw(ring).ellipse((10,10,rr*2+10,rr*2+10),outline=(110,160,255,al*3) if not light else COB+(al*3,),width=6);paste_s(im,ring,385,540,(.8+.2*oc(u0))*(1+.03*math.sin(t*2.6+rr)),1)
        paste_s(im,tile('lu',HERO[k],TILEC[pi%len(TILEC)],360),385,540+6*math.sin(t*2.2),(.5+.5*ob(u0))*bt,clamp(u0*2))
    elif lay=='wide':
        fr=Image.open(f'/downloads/v3/full/open/pl_{min(int(t*30)+1,612):04d}.jpg').convert('RGB')
        frame_box(im,90,300,1120,525,22);im.paste(fr,(90,300))
        cx=960
    elif lay=='compare':
        A=Image.open('/downloads/plain_top-d9a872f1.png').convert('RGB').crop((0,0,1920,900)).resize((620,291))
        frame_box(im,90,330,620,291,18);im.paste(A,(90,330));badge(im,'مثال توضيحي',100,260)
        d2=ImageDraw.Draw(im);tf=font(40);lab='برومبت عادي';d2.text((90+620-tf.getlength(lab,direction='rtl'),640),lab,font=tf,fill=col,direction='rtl',language='ar')
        B=foot(36,5.5).resize((340,660));frame_box(im,790,170,340,660,40);im.paste(B,(790,170))
        lab='منظم: فهّمني AI';d2.text((790+340-tf.getlength(lab,direction='rtl'),845),lab,font=tf,fill=col,direction='rtl',language='ar')
        cx=960
    # heading
    u=clamp((t-.05)/.45);th=tile('lu',HERO[k],TILEC[pi%len(TILEC)],140);paste_s(im,th,1790,150,1,clamp(u*2))
    title=TITLE[k];sz=76;ff=font(sz)
    while ff.getlength(title,direction='rtl')>880 and sz>40:sz-=3;ff=font(sz)
    tw=ff.getlength(title,direction='rtl');L=Image.new('RGBA',(int(tw)+60,int(sz*1.7)),(0,0,0,0));ImageDraw.Draw(L).text((30,10),title,font=ff,fill=col+(255,),direction='rtl',language='ar')
    paste_s(im,L,1700-tw/2-30,156,1,clamp(u*2))
    # cards
    act=[x for x in d['terms'] if x[0]<=t]
    if lay in('wide','compare'):pos=[(1540,470),(1540,730)] if lay=='wide' else [(1585,470),(1585,730)]
    else:pos=[(1585,445),(1015,445),(1585,695),(1015,695)]
    nslot=len(pos)
    for j,x in enumerate(act):
        if j<len(act)-nslot:continue
        u=clamp((t-x[0])/.38);cd=card2(x[1],x[2],pi+j,light);p=pos[j%nslot]
        paste_s(im,cd,p[0],p[1],.55+.45*ob(u) if u<1 else 1,clamp(u*2.5))
    caption2(im,t,d,light,cx)
    return im.convert('RGB')
def render_sec(k,prev,TI):
    out=f'/downloads/v3/full/open/s{k+1}.mp4'
    if os.path.exists(out):return None
    d=TI[k];n=int(round(d['dur']*30));tmp=out+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-f','mp4',tmp],stdin=subprocess.PIPE)
    last=None
    for i in range(n):
        t=i/30;fr=compose2(k,d,t)
        if prev is not None and t<.42:fr=R.trans(prev,fr,t/.42)
        p.stdin.write(fr.tobytes());last=fr
    p.stdin.close();p.wait();os.rename(tmp,out);return last
if __name__=='__main__':
    TI=[timing(k) for k in range(9)]
    json.dump(TI,open('/downloads/v3/full/open/timing.json','w'),ensure_ascii=False)
    a=sys.argv[1]
    if a=='test':
        k=int(sys.argv[2]);ts=[float(x) for x in sys.argv[3:]];ims=[compose2(k,TI[k],t).resize((960,540)) for t in ts]
        S=Image.new('RGB',(1920,540*((len(ims)+1)//2)))
        for i,m in enumerate(ims):S.paste(m,((i%2)*960,(i//2)*540))
        S.save('/downloads/v3/full/test.png')
    else:
        prev=None
        for k in range(9):
            r=render_sec(k,prev,TI);prev=r if r is not None else None
            print(k+1,'done',flush=True)
