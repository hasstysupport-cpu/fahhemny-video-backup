import subprocess,os,sys,json
# Section 1 v2 build (drawn-diagram version, re-voiced energetic narration). Usage: python3 section1v2.py OUT.mp4
# Real Mixkit stock + his live-site recording (first 5s only); diagram drawn with PIL; SFX = Mixkit 1133 (vol 0.5) at every text appearance.
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
exec(src_top)
from PIL import Image,ImageDraw
import numpy as np
OUT=sys.argv[1]
B='/tmp/b/';O=B+'s1/v2/';os.makedirs(O,exist_ok=True);ST=B+'s1/st/';D2='/downloads/'
SITE=D2+'site_login_test_v2.mp4'
S=lambda i:ST+str(i)+'.mp4'
def wv(x):return D2+'speech-20261206-'+x+'.wav'
WAVS=[wv(x) for x in ['112011-248ae57d','112015-7234c377','112025-509ea443','112025 (1)-ed5b6998','112029-06097266','112034-2fa2dc2a','112044-4e3f912c','112046-a8112c73','112053-672b8c0c','112056-3529cc2f','112100-1228826d']]
LEAD=0.2
# per card: list of sub-pieces (start offset in ORIGINAL wav time, caption, clip, ss, stage, band, url)
P=lambda t,c,clip,ss,stage=None,band=False,url=None:dict(t=t,cap=c,clip=clip,ss=ss,stage=stage,band=band,url=url)
CARDS=[
 [P(0,('طيب، أول سؤال','الموقع أصلاً إيه؟'),S(49385),1)],
 [P(0,('عشرات المواقع كل يوم','بس قاعد فين؟'),S(47412),1)],
 [P(0,('الموقع مش سحر','شوية ملفات'),SITE,0,None,True),
  P(4.4,('زي صور وفيديوهات موبايلك','كلام، صور، ألوان، أزرار'),S(47412),4,None,False),
  P(12.8,('بس مش على موبايلك','الملفات في مكان تاني'),S(49385),6),
  P(16.6,('كمبيوتر تاني شغال 24 ساعة','عمره ما بيقفل'),S(7870),0),
  P(22.8,('اسمه: سيرفر','يعني خادم بيخدم الناس'),S(23282),2)],
 [P(0,('يعني ببساطة','ملفات على سيرفر'),S(23282),6)],
 [P(0,('توصله إزاي؟','بتكتب عنوانه فوق'),SITE,0.5,None,True,'fahmni-mcv-ai.vercel.app')],
 [P(0,('تخيل إن الموقع محل','المبنى = سيرفر'),S(40645),1,1)],
 [P(0,('المحل له واجهة','Frontend = الواجهة'),S(23874),2,2),
  P(6.1,('وله مخزن ورا','Backend = الجزء الخلفي'),S(35884),0,3)],
 [P(0,('المخزن مش بتشوفه','بس من غيره مفيش بضاعة'),S(23010),3,4)],
 [P(0,('إيه اللي بيحصل في ثانية؟','المتصفح بيسأل السيرفر'),SITE,0,None,True),
  P(3.6,('المتصفح بيبعت طلب','"ادّيني صفحتك"'),S(49385),9),
  P(7.4,('السيرفر يرد','بالملفات'),S(7870),3),
  P(8.74,('المتصفح يرتبها','ويعرضها قدامك'),SITE,0.8,None,True)],
 [P(0,('تلات حاجات بس','واجهة، مخزن، فتح المحل'),S(49385),6)],
 [P(0,('الجملة اللي نفتكرها','ملفات + سيرفر + عنوان'),S(23282),5)],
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
def diagram(stage,path):
    L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
    d.rectangle((0,0,W,H),fill=(14,17,30,255))
    bx0,by0,bx1,by1=250,250,1030,620
    d.rounded_rectangle((bx0,by0,bx1,by1),18,outline=ORG+(255,),width=6,fill=(24,28,46,255))
    d.polygon([(bx0-20,by0),(bx1+20,by0),(640,by0-70)],fill=(40,46,70,255),outline=ORG+(255,))
    def lab(s,sz,col,cx,cy,mw=420): L.alpha_composite(txt_layer(s,sz,col,cx,cy,maxw=mw,glow=False))
    lab('السيرفر',34,WHT,640,by1+36)
    d.rounded_rectangle((520,175,760,235),10,fill=(232,117,53,255));lab('الدومين',34,(20,20,30),640,205,200)
    if stage>=2:
        d.line((640,by0+20,640,by1-20),fill=(90,98,130,255),width=4)
        d.rounded_rectangle((300,by0+50,610,by0+250),12,outline=WHT+(255,),width=4)
        lab('الواجهة',40,WHT if stage<4 else (110,116,140),455,by0+120,260);lab('Frontend',30,ORG if stage<4 else (110,116,140),455,by0+175,260)
        lab('بتشوفها وبتدوس',26,(180,186,205),455,by0+222,280)
    if stage>=3:
        d.rounded_rectangle((670,by0+50,980,by0+250),12,outline=ORG+(255,),width=4,fill=(60,34,22,255) if stage==4 else None)
        lab('المخزن',40,WHT,825,by0+120,260);lab('Backend',30,ORG,825,by0+175,260)
    if stage==4:
        lab('مش بتشوفه',28,(255,190,150),825,by0+222,280)
        d.rectangle((300,by0+50,610,by0+250),fill=(14,17,30,200))
        lab('الواجهة',40,(110,116,140),455,by0+120,260)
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
    diag=p['stage'] is not None and p['clip'] is not None and p['stage']>0 and p['card'] in(5,6,7)
    if diag:
        dg=O+'dg%02d.png'%j;diagram(p['stage'],dg)
        txt_layer(p['cap'][0],36,WHT,640,60,maxw=900,glow=False).save(a);txt_layer(p['cap'][1],64,ORG,640,125,maxw=900).save(b)
        base=['-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',dg];vf=f"scale={W}:{H},fps=30,setsar=1"
    else:
        if p['band']:
            ba=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ba).rounded_rectangle((120,235,1160,500) if not p['url'] else (120,210,1160,620),24,fill=(8,10,20,185));ba.alpha_composite(txt_layer(p['cap'][0],56,WHT,640,300,maxw=1000,glow=False));ba.save(a)
            bb=txt_layer(p['cap'][1],110,ORG,640,420,maxw=1100)
            if p['url']:
                bb.alpha_composite(txt_layer(p['url'],54,WHT,640,560,maxw=980,glow=False))
            bb.save(b)
        else:
            txt_layer(p['cap'][0],56,WHT,640,300,maxw=1000,glow=False).save(a);txt_layer(p['cap'][1],110,ORG,640,420,maxw=1100).save(b)
        eqs="eq=brightness=-0.12:saturation=1" if p['clip']==SITE else "eq=brightness=-0.25:saturation=0.9"
        base=['-ss',str(p['ss']),'-t',f"{d:.3f}",'-i',p['clip']];vf=f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},{eqs},fps=30,setsar=1"
    vg='[bg]null[v1]' if (diag or p['clip']==SITE) else '[bg][1:v]overlay=0:0[v1]'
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
