import subprocess,os,sys,json,glob
# Section 17 (v5 script): live-site test as a real student. Timed screenshots from the two real runs
# + his real-phone recording (safe ranges only: 27-34, 84-90). SFX = Mixkit 1133 vol 0.5 at every text appearance.
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
src_top=src_top.replace("direction='rtl',language='ar'","direction=('rtl' if any('\\u0600'<=c<='\\u06ff' for c in s) else 'ltr'),language=('ar' if any('\\u0600'<=c<='\\u06ff' for c in s) else 'en')")
exec(src_top)
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
OUT=sys.argv[1]
B='/tmp/b/';O=B+'s17/b/';os.makedirs(O,exist_ok=True);D2='/downloads/'
WAVS=sorted(glob.glob(D2+'speech-20261207-150[3-5]*.wav'))
assert len(WAVS)==16,WAVS
LEAD=0.2
def P(t,c,kind='shot',shots=None,clip=None,ss=0):return dict(t=t,cap=c,kind=kind,shots=shots,clip=clip,ss=ss)
def SH(t,c,*shots):return P(t,c,kind='shot',shots=list(shots))
def DK(t,c):return P(t,c,kind='dark')
def QT(t,c):return P(t,c,kind='quote')
def PH(t,c,ss):return P(t,c,kind='ph',clip=D2+'video-3a431357.mp4',ss=ss)
S=lambda h:D2+'cloud-browser-20261207-%s.png'%h
SIGNUP_EMPTY=S('143547');SIGNUP_FILLED=S('143553');DASH_NEW=S('143607');LESSON_SAVED=S('143625')
LESSON_FORM=S('143621');LESSON_SAVED=S('143625')
EXPLAIN=S('143644');SUMMARY=S('143721');QUIZ_Q1=S('143801');QUIZ_Q1A=S('143802');QUIZ_Q5=S('143830')
CONFIRM=S('143911');RESULT=S('143932');FLASH_ERR=S('144116');LESSONS_RE=S('144124')
PROFILE=S('144128');DASH_MOB=S('144145');B_EMPTY=S('144231');B_LESSON=S('144236');B_QUIZ=S('144240')
DEL_CONF=S('144313');DEL_DONE=S('144322');DASH_CLEAN=S('144329')
R01=S('144828');R05=S('144912');R07=S('144943');M02=S('145000')
CARDS=[
 [SH(0,('دلوقتي هنجرب فهّمني','زي طالب حقيقي'),SIGNUP_EMPTY),SH(3.2,('على الإنترنت بجد','مش رسمة'),SIGNUP_EMPTY)],
 [SH(0,('فتحنا حساب','جديد'),SIGNUP_FILLED),SH(2.2,('الباسورد','نقط بس'),SIGNUP_FILLED),SH(4.6,('دخلنا على طول','من غير إيميل تأكيد'),SIGNUP_FILLED)],
 [SH(0,('اللوحة فاضية','صفر دروس'),DASH_NEW),SH(2.8,('صفر بطاقات','صفر اختبارات'),DASH_NEW)],
 [SH(0,('درس البناء الضوئي','75 كلمة'),LESSON_FORM),SH(4.2,('ضغطنا حفظ','الدرس اتحفظ'),LESSON_SAVED)],
 [SH(0,('اشرح الدرس','استنينا ثواني'),EXPLAIN),SH(3.4,('شرح','بالمصري'),EXPLAIN),SH(6.4,('العداد','1 من 10'),EXPLAIN)],
 [SH(0,('الملخص','اشتغل'),SUMMARY),SH(2.4,('العداد','2 من 10'),SUMMARY)],
 [SH(0,('الاختبار','5 أسئلة'),QUIZ_Q1),SH(3.0,('من الدرس نفسه','3 من 10'),QUIZ_Q1)],
 [SH(0,('جاوبنا','الخمس أسئلة'),QUIZ_Q1A),SH(3.6,('التصحيح','بعد التسليم'),QUIZ_Q5)],
 [SH(0,('دوسنا تسليم','تسلّم الاختبار؟'),CONFIRM),SH(3.4,('النتيجة','100%'),RESULT),SH(6.6,('خمسة من خمسة','مع تفسير'),RESULT)],
 [SH(0,('البطاقات','تعذّر التوليد'),FLASH_ERR),SH(3.8,('مرتين','على الموبايل'),FLASH_ERR),SH(6.8,('رجعنا جربنا','اشتغلت'),R05),SH(9.9,('عشر بطاقات','سؤال وإجابة'),R07),SH(12.6,('أعرفها','أحتاج مراجعة'),M02)],
 [SH(0,('قفلنا وفتحنا','الموقع'),LESSONS_RE),SH(2.8,('الدرس لسه موجود','محفوظ'),LESSONS_RE)],
 [SH(0,('حاجة غريبة','5 من 5'),R01),SH(3.2,('متوسط الدرجات','1%'),R01),SH(6.4,('على الكمبيوتر','وعلى الموبايل'),R01,DASH_MOB),SH(9.0,('خطأ في العرض','لازم يتصلح'),R01,DASH_MOB)],
 [SH(0,('حساب تاني','طالب ب'),B_EMPTY),SH(2.2,('لوحته فاضية','ودروسه صفر'),B_EMPTY),QT(4.6,('مفيش حاجة','من حساب أ'))],
 [SH(0,('فتحنا رابط درس أ','من حساب ب'),B_LESSON),SH(3.4,('الصفحة','غير موجودة'),B_LESSON),SH(5.6,('ورابط النتيجة','برضه'),B_QUIZ),SH(7.4,('كل طالب','شايف بياناته بس'),B_QUIZ)],
 [SH(0,('حذفنا الدرس','برسالة تأكيد'),DEL_CONF),SH(3.2,('الدرس وبطاقاته','اختفوا'),DEL_DONE),SH(6.2,('بس الاختبار','فضل موجود'),DASH_CLEAN),SH(9.0,('ومفيش زرار','حذف حساب'),PROFILE)],
 [DK(0,('الجملة اللي','نفتكرها')),PH(1.8,('بحسابين حقيقيين','موبايل وكمبيوتر'),84),DK(5.2,('البيانات اتحفظت','واتفصلت')),DK(7.8,('البطاقات اشتغلت','بعد ما تعذرت')),DK(10.2,('وفي عيب','لسه محتاج إصلاح'))],
]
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
def paste_shot(L,path,cx,cy,mw,mh):
    im=Image.open(path).convert('RGB')
    im=im.point(lambda c:int(c*0.72))
    im.thumbnail((mw,mh))
    x=int(cx-im.width/2);y=int(cy-im.height/2)
    d=ImageDraw.Draw(L)
    d.rounded_rectangle((x-8,y-8,x+im.width+8,y+im.height+8),14,fill=(22,26,44,255),outline=(90,96,125,255),width=3)
    L.paste(im,(x,y))
def shotbg(path,shots):
    L=Image.new('RGBA',(W,H),(14,17,30,255))
    if len(shots)==1: paste_shot(L,shots[0],640,452,1150,545)
    else:
        paste_shot(L,shots[0],348,452,560,540)
        paste_shot(L,shots[1],932,452,560,540)
    L.save(path)
def quotebg(path,st=None):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    d.rounded_rectangle((190,360,1090,640),22,fill=(22,26,44,255),outline=ORG+(255,),width=3)
    L.alpha_composite(txt_layer('MCV_Fahhemny_AI_Full_Website_Agent_Prompt.md',22,(130,136,160),640,388,maxw=900,glow=False))
    d.rounded_rectangle((960,462,1080,510),10,fill=ORG+(255,))
    L.alpha_composite(txt_layer('من البرومبت',26,(15,15,25),1020,486,maxw=110,glow=False))
    q='- Test two-user isolation.'
    f=font(54)
    d.rounded_rectangle((230,440,940,560),12,fill=ORG+(60,))
    d.text((580,500),q,font=f,fill=WHT+(255,),anchor='mm',direction='ltr',language='en')
    L.save(path)
def darkbg(path,states=None):
    L=Image.new('RGBA',(W,H),(14,17,30,255));L.save(path)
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
        fgp="[1:v]scale=-2:690,setsar=1,fps=30[ph];[0:v][ph]overlay=1000-w/2:15[v0];[v0][2:v]overlay=0:0[v2];[v2][3:v]overlay=0:0,format=yuv420p[out]"
        cmd=['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',O+'bgph.png','-ss',str(p['ss']),'-t',f"{d:.3f}",'-i',p['clip'],'-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',a,'-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',b,'-filter_complex',fgp,'-map','[out]','-an','-c:v','libx264','-crf','24','-preset','veryfast','-r','30','-pix_fmt','yuv420p',out]
        subprocess.run(cmd,check=True);open(out+'.ok','w').write('1');continue
    if p['kind']=='shot': shotbg(O+'bg%02d.png'%j,p['shots'])
    elif p['kind']=='quote': quotebg(O+'bg%02d.png'%j)
    else: darkbg(O+'bg%02d.png'%j)
    bs=O+'bs%02d.mp4'%j
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',O+'bg%02d.png'%j,'-c:v','libx264','-crf','24','-pix_fmt','yuv420p',bs],check=True)
    txt_layer_halo(p['cap'][0],54,WHT,640,96,1000,False).save(a)
    txt_layer_halo(p['cap'][1],104,ORG,640,212,1100,True).save(b)
    fg=f"[0:v]fps=30,setsar=1[bg];[1:v]format=rgba,fade=t=in:st=0.12:d=0.15:alpha=1[l1];[2:v]format=rgba,fade=t=in:st=0.22:d=0.15:alpha=1[l2];[bg][l1]overlay=0:0[v2];[v2][l2]overlay=0:0,format=yuv420p[out]"
    cmd=['ffmpeg','-v','error','-y','-i',bs,'-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',a,'-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',b,
         '-filter_complex',fg,'-map','[out]','-an','-c:v','libx264','-crf','24','-preset','veryfast','-r','30','-pix_fmt','yuv420p',out]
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
