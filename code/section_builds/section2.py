import subprocess,os,sys,json
# Section 2 build (v5 script): "الذكاء الاصطناعي بيشتغل إزاي؟". Usage: python3 section2.py OUT.mp4
# Mixkit stock + his live-site recording (first seconds) + typed-text scenes rendered from real text (no icons). SFX = Mixkit 1133 vol 0.5 at every text appearance.
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
exec(src_top)
from PIL import Image,ImageDraw
import numpy as np
OUT=sys.argv[1]
B='/tmp/b/';O=B+'s2/b/';os.makedirs(O,exist_ok=True);ST=B+'s2/st/';D2='/downloads/'
SITE=D2+'site_login_test_v2.mp4'
S=lambda i:ST+str(i)+'.mp4'
import glob
def wv(t): return glob.glob(D2+'speech-20261206-'+t+'-*.wav')[0]
WAVS=[wv(t) for t in ['113109','113114','113119','113124','113130','113138','113146','113149','113154','113157']]
LEAD=0.2
def P(t,c,kind='clip',clip=None,ss=0,band=False,states=None):return dict(t=t,cap=c,kind=kind,clip=clip,ss=ss,band=band,states=states)
CARDS=[
 [P(0,('دلوقتي نيجي للنجم الكبير','الذكاء الاصطناعي'),clip=S(1805),ss=1),P(2.5,('الذكاء الاصطناعي','AI'),clip=S(25327),ss=2)],
 [P(0,('أشهر كلمة في الدنيا','AI'),clip=S(39774),ss=1),P(2.6,('وأقل كلمة مفهومة','!'),clip=S(1805),ss=6)],
 [P(0,('النوع اللي هنشتغل بيه','LLM'),kind='dark'),P(3.3,('هتسمع الاسم ده كتير','نموذج لغوي كبير'),clip=S(4915),ss=1)],
 [P(0,('فكرته أبسط مما تتخيل','كيبورد موبايلك'),clip=S(39774),ss=3),
  P(2.9,('افتح الكيبورد','واكتب «صباح»'),kind='kb',states=[('','','ص'),('ص','','ص'),('ص','','ب'),('صب','','ب'),('صب','','ا'),('صبا','','ا'),('صبا','','ح'),('صباح','','ح'),('صباح','','')]),
  P(6.8,('شايف؟','بيقترحلك «الخير»'),kind='kb',states=[('صباح','','') ,('صباح','الخير','')]+[('صباح','الخير','')]),
  P(8.8,('كيبورد بيتوقع','الكلمة الجاية'),clip=S(4915),ss=3)],
 [P(0,('LLM = نفس الفكرة','بس أضخم بملايين المرات'),clip=S(48574),ss=0),
  P(3.1,('اتدرب على نصوص رهيبة','كتب، مقالات، مواقع، أكواد'),clip=S(50726),ss=0),
  P(7.5,('بيتوقع الكلمة اللي بعدها','وبعدها وبعدها'),kind='type',states=['','كلمة','كلمة بعد','كلمة بعد كلمة','كلمة بعد كلمة بعد','كلمة بعد كلمة بعد كلمة','كلمة بعد كلمة بعد كلمة...']),
  P(12.5,('فقرة كاملة','أو حتى موقع كامل'),clip=SITE,ss=3,band=True)],
 [P(0,('من الفكرة دي بس','هتفهم حاجتين مهمين'),kind='dark')],
 [P(0,('الأولى','مبيفهمش زي البني آدم'),clip=S(144),ss=1),
  P(3.9,('هو بيتوقع','إيه المفروض يتقال'),clip=S(4915),ss=4),
  P(8.7,('أوقات توقعه حلو','لدرجة تحس إنه فاهم'),clip=S(39774),ss=6),
  P(12.4,('وأوقات بيألف','معلومة شكلها صح وهي مش موجودة'),kind='dark')],
 [P(0,('التانية','مبيعرفش حاجة عنك'),clip=S(1805),ss=3),
  P(4.5,('لا مشروعك','ولا اللي في دماغك'),kind='dark'),
  P(6.9,('بيشتغل بس','على اللي قدامه'),clip=S(50729),ss=0),
  P(8.9,('المحادثة ليها حجم محدود','لو طولت ينسى أولها'),clip=S(21586),ss=0)],
 [P(0,('كلمة صغيرة','خد بالك منها'),clip=S(50726),ss=2),
  P(2.1,('الـ AI مش بيقرا كلمات','بيقرا قطع صغيرة'),clip=S(50729),ss=2),
  P(6.0,('اسمها','توكن'),kind='dark'),
  P(7.3,('هتظهر تاني بمعنى تاني','وهنفرّق بينهم'),clip=S(21586),ss=3)],
 [P(0,('الجملة اللي نفتكرها','الـ AI بيتوقع، مش بيفهم'),clip=S(144),ss=3),
  P(4.5,('ومبيعرفش','غير اللي إنت قلته له'),clip=S(48574),ss=3)],
]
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
def darkbg(path,states=None):
    L=Image.new('RGBA',(W,H),(14,17,30,255))
    if states is not None:
        d=ImageDraw.Draw(L);d.rounded_rectangle((200,500,1080,640),24,outline=ORG+(255,),width=5,fill=(24,28,46,255))
        if states: L.alpha_composite(txt_layer(states,70,WHT,640,570,maxw=800,glow=False))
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
    clip=p['clip'];ss=p['ss'];eqs="eq=brightness=-0.25:saturation=0.9"
    if p['kind'] in('dark','type','kb'):
        states=p['states'] if p['kind'] in('type','kb') else None
        bs=O+'bs%02d.mp4'%j
        if p['kind']=='dark': darkbg(O+'bg%02d.png'%j);subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',O+'bg%02d.png'%j,'-c:v','libx264','-crf','24','-pix_fmt','yuv420p',bs],check=True)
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
        ba=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ba).rounded_rectangle((120,235,1160,500),24,fill=(8,10,20,185));ba.alpha_composite(txt_layer(p['cap'][0],56,WHT,640,300,maxw=1000,glow=False));ba.save(a)
        txt_layer(p['cap'][1],110,ORG,640,420,maxw=1100).save(b);eqs="eq=brightness=-0.12:saturation=1"
    else:
        txt_layer(p['cap'][0],56,WHT,640,300,maxw=1000,glow=False).save(a);txt_layer(p['cap'][1],110,ORG,640,420,maxw=1100).save(b)
    if p['kind'] in('type','kb'): txt_layer(p['cap'][0],56,WHT,640,120,maxw=1000,glow=False).save(a);txt_layer(p['cap'][1],100,ORG,640,250,maxw=1000).save(b)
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
