import subprocess,os,sys,json,glob
# Section 18 (v5 script): الخلاصة — icon recap, all drawn, no screenshots, no secrets.
# SFX = Mixkit 1133 vol 0.5 at every text appearance. Card length = its own trimmed WAV.
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
src_top=src_top.replace("direction='rtl',language='ar'","direction=('rtl' if any('\\u0600'<=c<='\\u06ff' for c in s) else 'ltr'),language=('ar' if any('\\u0600'<=c<='\\u06ff' for c in s) else 'en')")
exec(src_top)
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
YTL=Image.open('/tmp/b/logos/yt/yt-icon.png').convert('RGBA')
THUMB_ON=Image.open('/tmp/b/logos/yt/thumb-navy.png').convert('RGBA')
THUMB_OFF=Image.open('/tmp/b/logos/yt/thumb-white.png').convert('RGBA')
BELL_ON=Image.open('/tmp/b/logos/yt/bell-navy.png').convert('RGBA')
BELL_OFF=Image.open('/tmp/b/logos/yt/bell-gray.png').convert('RGBA')
OUT=sys.argv[1]
B='/tmp/b/';O=B+'s18/b/';os.makedirs(O,exist_ok=True)
WAVS=sorted(glob.glob('/downloads/speech-20261207-153[89]*.wav'))
assert len(WAVS)==9,WAVS
WAVS[8]='/downloads/speech-20261207-154808-b3a4d70a.wav'
LEAD=0.2
def RC(t,c,lit,cur=None):return dict(t=t,cap=c,kind='recap',lit=lit,cur=cur)
def DK(t,c):return dict(t=t,cap=c,kind='dark',lit=[],cur=None)
def CT(t,c,stages):return dict(t=t,cap=c,kind='cta',lit=[],cur=None,stages=stages)
# icon order in the recap grid
IC=['موقع','AI','برومبت','Agent','API','مفتاح','GitHub','قاعدة بيانات','Vercel','توكن','مراجعة']
CARDS=[
 [RC(0,('خلّصنا','الخلاصة'),[])],
 [RC(0,('التلات برومبتات','نفس الـ AI'),['AI'],'AI'),RC(3.2,('نتايج مختلفة تماماً','حسب اللي بتكتبه'),['AI','برومبت'],'برومبت')],
 [RC(0,('الموقع','ملفات وسيرفر وعنوان'),['AI','برومبت','موقع'],'موقع'),RC(3.4,('الـ AI بيتوقع','مش بيفهم'),['AI','برومبت','موقع'],'AI'),RC(6.8,('البرومبت هو طلبك','كل ما أوضح، أحسن'),['AI','برومبت','موقع'],'برومبت')],
 [RC(0,('الـ Agent بيبني الموقع','وGemini جوه الموقع'),['AI','برومبت','موقع','Agent'],'Agent'),RC(3.8,('الـ API','الجرسون'),['AI','برومبت','موقع','Agent','API'],'API'),RC(7.6,('مفتاح Gemini سر','على السيرفر بس'),['AI','برومبت','موقع','Agent','API','مفتاح'],'مفتاح')],
 [RC(0,('GitHub','بيحفظ كل نسخة'),['AI','برومبت','موقع','Agent','API','مفتاح','GitHub'],'GitHub'),RC(4.2,('قاعدة البيانات + RLS','قفل على كل صف'),['AI','برومبت','موقع','Agent','API','مفتاح','GitHub','قاعدة بيانات'],'قاعدة بيانات')],
 [RC(0,('Vercel','بيفتح الموقع للناس'),['AI','برومبت','موقع','Agent','API','مفتاح','GitHub','قاعدة بيانات','Vercel'],'Vercel'),RC(2.6,('التوكن','بطاقة دخول محدودة'),['AI','برومبت','موقع','Agent','API','مفتاح','GitHub','قاعدة بيانات','Vercel','توكن'],'توكن')],
 [RC(0,('أهم حاجة','الـ AI بيغلط'),['AI','برومبت','موقع','Agent','API','مفتاح','GitHub','قاعدة بيانات','Vercel','توكن'],None),RC(2.4,('إنت اللي','بتراجع'),['AI','برومبت','موقع','Agent','API','مفتاح','GitHub','قاعدة بيانات','Vercel','توكن','مراجعة'],'مراجعة'),RC(4.8,('افتح الرابط، دوس','جرّب بحسابين'),IC,'مراجعة')],
 [RC(0,('الجملة اللي','تخرج بيها من الفيديو'),IC,None),RC(2.2,('الـ AI بيمشي','على اللي بتكتبه'),IC,None),RC(4.6,('مش على اللي','في دماغك'),IC,None),RC(6.4,('اكتب بوضوح','وراجع بعينك'),IC,None)],
 [DK(0,('كل الروابط اللي استخدمناها','في الوصف')),CT(3.4,('ماتنساش','اللايك والفولو والاشتراك'),[1,2,3,4]),CT(6.8,('ابعت الفيديو لغيرك','يمكن يفيده'),[5]),CT(9.2,('الأجزاء الجاية','بإذن الله'),[5])],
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
GRN=(80,205,140)
def ic_draw(d,L,kind,x,y,col):
    c=col+(255,);w=5
    if kind=='موقع':
        d.ellipse((x-26,y-26,x+26,y+26),outline=c,width=w);d.ellipse((x-11,y-26,x+11,y+26),outline=c,width=3);d.line((x-26,y,x+26,y),fill=c,width=3)
    elif kind=='AI':
        for a in range(4):
            import math;ang=a*math.pi/2;d.line((x,y,x+24*math.cos(ang),y+24*math.sin(ang)),fill=c,width=w)
        import math
        for a in range(4):
            ang=a*math.pi/2+math.pi/4;d.line((x,y,x+14*math.cos(ang),y+14*math.sin(ang)),fill=c,width=3)
    elif kind=='برومبت':
        d.rounded_rectangle((x-26,y-20,x+26,y+12),9,outline=c,width=w);d.polygon([(x-10,y+12),(x-18,y+28),(x+2,y+12)],fill=c)
    elif kind=='Agent':
        d.line((x-10,y-18,x-26,y,x-10,y+18),fill=c,width=w,joint='curve');d.line((x+10,y-18,x+26,y,x+10,y+18),fill=c,width=w,joint='curve');d.line((x+5,y-22,x-5,y+22),fill=c,width=3)
    elif kind=='API':
        d.line((x-26,y-8,x+26,y-8),fill=c,width=w);d.polygon([(x+26,y-8),(x+14,y-16),(x+14,y)],fill=c)
        d.line((x+26,y+12,x-26,y+12),fill=c,width=w);d.polygon([(x-26,y+12),(x-14,y+4),(x-14,y+20)],fill=c)
    elif kind=='مفتاح':
        d.ellipse((x-28,y-10,x-8,y+10),outline=c,width=w);d.line((x-8,y,x+28,y),fill=c,width=w);d.line((x+20,y,x+20,y+12),fill=c,width=4);d.line((x+10,y,x+10,y+9),fill=c,width=4)
    elif kind=='GitHub':
        gi=Image.open('/tmp/b/logos/github-mark-white.png').convert('RGBA');gi.thumbnail((52,52));L.alpha_composite(gi,(int(x-gi.width/2),int(y-gi.height/2)))
    elif kind=='قاعدة بيانات':
        for k,yy_ in enumerate((-16,0,16)):
            d.ellipse((x-24,y+yy_-8,x+24,y+yy_+8),outline=c,width=3)
        d.line((x-24,y-16,x-24,y+16),fill=c,width=3);d.line((x+24,y-16,x+24,y+16),fill=c,width=3)
    elif kind=='Vercel':
        vi=Image.open('/tmp/b/logos/vercel-triangle-white.png').convert('RGBA');vi.thumbnail((52,52));L.alpha_composite(vi,(int(x-vi.width/2),int(y-vi.height/2)))
    elif kind=='توكن':
        d.rounded_rectangle((x-26,y-16,x+26,y+16),8,outline=c,width=w);d.ellipse((x-6,y-6,x+6,y+6),fill=c)
    elif kind=='مراجعة':
        d.line((x-22,y,x-6,y+16,x+24,y-16),fill=c,width=7,joint='curve')
def recapbg(path,st):
    lit,cur=st
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    rows=[IC[:6],IC[6:]];y0=470
    for ri,row in enumerate(rows):
        n=len(row);wd=186;gap=14;x0=640+(n-1)*(wd+gap)/2
        for i,name in enumerate(row):
            x=x0-i*(wd+gap);y=y0+ri*118
            on=name in lit;iscur=(name==cur)
            fill=ORG+(255,) if iscur else ((24,28,46,255))
            ol=ORG+(255,) if on else (60,66,92,255)
            d.rounded_rectangle((x-wd/2,y-54,x+wd/2,y+54),18,fill=fill,outline=ol,width=4 if on else 2)
            col=(20,20,30) if iscur else (WHT if on else (110,116,140))
            ic_draw(d,L,name,x,y-16,col)
            L.alpha_composite(txt_layer(name,30,col,x,y+32,maxw=wd-16,glow=False))
    L.save(path)
def ctabg(path,stage):
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    # REAL assets: YouTube logo (official brand SVG via Wikimedia Commons), Google Material thumb_up/notifications icons
    lg=YTL.resize((140,96),Image.LANCZOS)
    L.alpha_composite(lg,(int(W/2)-70,600))
    xs=[1010,760,510,260];labs=['لايك','فولو','اشتراك',''];wd=200;y=470
    for i,x in enumerate(xs):
        on=(stage>=i+1)
        if i==2:  # real YouTube subscribe button: white rounded pill, turns red when activated
            fill=(230,33,23,255) if on else (241,241,241,255)
            tcol=(WHT if on else (15,15,15))
            d.rounded_rectangle((x-wd/2,y-55,x+wd/2,y+55),55,fill=fill)
            L.alpha_composite(txt_layer(labs[i],36,tcol,x,y+2,maxw=160,glow=False))
            continue
        fill=ORG+(255,) if on else (24,28,46,255)
        ol=ORG+(255,) if on else (60,66,92,255)
        d.rounded_rectangle((x-wd/2,y-55,x+wd/2,y+55),20,fill=fill,outline=ol,width=4 if on else 2)
        icx=x-58
        if i==0:  # real Material thumb_up icon
            ic=(THUMB_ON if on else THUMB_OFF).resize((54,54),Image.LANCZOS)
            L.alpha_composite(ic,(int(icx-27),int(y-27)))
        elif i==1:  # follow: drawn person+ (no official asset exists for follow)
            col=(20,20,30) if on else (110,116,140)
            d.ellipse((icx-6,y-22,icx+10,y-6),fill=col+(255,));d.arc((icx-14,y-2,icx+18,y+30),180,360,fill=col+(255,),width=6)
            d.line((icx+28,y-8,icx+28,y+8),fill=col+(255,),width=5);d.line((icx+20,y,icx+36,y),fill=col+(255,),width=5)
        elif i==3:  # real Material notifications bell icon
            ic=(BELL_ON if on else BELL_OFF).resize((54,54),Image.LANCZOS)
            L.alpha_composite(ic,(int(icx-27),int(y-27)))
            if stage>=4:  # activated: ringing arcs
                ac=(20,20,30,255) if on else ORG+(255,)
                d.arc((icx-32,y-32,icx+36,y+28),140,220,fill=ac,width=4)
                d.arc((icx-32,y-32,icx+36,y+28),-40,40,fill=ac,width=4)
        if labs[i]: L.alpha_composite(txt_layer(labs[i],34,(20,20,30) if on else (110,116,140),x+22,y+2,maxw=120,glow=False))
    if stage>=5:  # share chip appears
        x=60+50
        d.rounded_rectangle((x-30,y-55,x+180,y+55),20,fill=(24,28,46,255),outline=ORG+(255,),width=4)
        d.polygon([(x+28,y-14),(x+66,y),(x+28,y+14)],outline=ORG+(255,))
        d.line((x+28,y,x-2,y),fill=ORG+(255,),width=6)
        d.polygon([(x+66,y-16),(x+94,y),(x+66,y+16)],fill=ORG+(255,))
        L.alpha_composite(txt_layer('شير',34,WHT,x+130,y+2,maxw=90,glow=False))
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
    if p['kind']=='recap': recapbg(O+'bg%02d.png'%j,(p['lit'],p['cur']))
    elif p['kind']=='cta':
        stages=p['stages']
        if len(stages)>1:
            for q,st_ in enumerate(stages): ctabg(O+'ct%02d_%d.png'%(j,q),st_)
            seg=d/len(stages)
            with open(O+'cl%02d.txt'%j,'w') as f:
                for q in range(len(stages)):
                    f.write(f"file '{O}ct{j:02d}_{q}.png'\nduration {seg:.3f}\n")
                f.write(f"file '{O}ct{j:02d}_{len(stages)-1}.png'\n")
            bs=O+'bs%02d.mp4'%j
            subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'cl%02d.txt'%j,'-vf','fps=30,format=yuv420p','-t',f"{d:.3f}",'-c:v','libx264','-crf','24',bs],check=True)
        else:
            ctabg(O+'bg%02d.png'%j,stages[0])
    else: darkbg(O+'bg%02d.png'%j)
    if not (p['kind']=='cta' and len(p['stages'])>1):
        bs=O+'bs%02d.mp4'%j
        subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',O+'bg%02d.png'%j,'-c:v','libx264','-crf','24','-pix_fmt','yuv420p',bs],check=True)
    if p['cap'][1]:
        txt_layer_halo(p['cap'][0],54,WHT,640,150,1000,False).save(a)
        txt_layer_halo(p['cap'][1],100,ORG,640,290,1100,True).save(b)
    else:
        txt_layer_halo(p['cap'][0],64,WHT,640,220,1000,False).save(a)
        txt_layer_halo('',100,ORG,640,290,1100,True).save(b)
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
