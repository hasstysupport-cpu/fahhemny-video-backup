import subprocess,os,sys,json
# Section 1 build (v5 script): "الموقع أصلاً إيه؟". Usage: python3 section1.py draw|real OUT.mp4
# Real Mixkit stock (video ids below) + his live-site recording; SFX = Mixkit 1133 at each card start (matches hook).
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
exec(src_top)
from PIL import Image,ImageDraw
VAR=sys.argv[1]; OUT=sys.argv[2]
B='/tmp/b/';O=B+'s1/'+VAR+'/';os.makedirs(O,exist_ok=True);ST=B+'s1/st/';D2='/downloads/'
SITE=D2+'site_login_test_v2.mp4'
WAVS=[D2+'speech-20261206-'+x+'.wav' for x in ['105359-d7aa5369','105404-7359f837','105409-a6b06a52','105414-aa6d72c9','105417-71b5c160','105421-c6de38fc','105433-e09425e9','105435-a23973f2','105442-be990d52','105445-34a9752b','105449-2a0d6cbd']]
# card: caption(l1,l2), segments [(clip path, ss)], diagram stage (draw variant only)
S=lambda i:ST+str(i)+'.mp4'
CARDS=[
 (('السؤال الأول','الموقع أصلاً إيه؟'),[(S(49385),1)],None),
 (('كل يوم بنفتح مواقع','موجود فين؟'),[(S(47412),1)],None),
 (('الموقع','مجموعة ملفات'),[(SITE,0)],None),
 (('الملفات على كمبيوتر تاني','اسمه: سيرفر'),[(S(7870),0),(S(23282),2)],None),
 (('عنوانه في المتصفح','اسمه: دومين'),[(SITE,0.5)],None),
 (('تخيل إن الموقع محل','المبنى = سيرفر'),[(S(40645),1)],1),
 (('الواجهة والمخزن','Frontend / Backend'),[(S(23874),2),(S(35884),0)],2),
 (('المخزن مش بتشوفه','بس من غيره مفيش بضاعة'),[(S(23010),3)],3),
 (('المتصفح بيطلب','السيرفر بيرد'),[(SITE,0),(S(7870),3),(SITE,0.8)],None),
 (('تلات حاجات بس','واجهة، مخزن، فتح المحل'),[(S(49385),6)],None),
 (('الجملة اللي نفتكرها','ملفات + سيرفر + عنوان'),[(S(23282),5)],None),
]
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def trim(i,w):
    o=O+'w%02d.wav'%i
    subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-af','silenceremove=start_periods=1:start_threshold=-35dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-35dB:start_silence=0.08,areverse,aformat=sample_rates=44100:channel_layouts=mono',o],check=True);return o
fr=O+'vig.png'
import numpy as np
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
    # sign (domain)
    d.rounded_rectangle((520,175,760,235),10,fill=(232,117,53,255))
    lab('الدومين',34,(20,20,30),640,205,200)
    if stage>=2:
        d.line((640,by0+20,640,by1-20),fill=(90,98,130,255),width=4)
        d.rounded_rectangle((300,by0+50,610,by0+250),12,outline=WHT+(255,),width=4)
        lab('الواجهة',40,WHT,455,by0+120,260);lab('Frontend',30,ORG,455,by0+175,260)
        d.rounded_rectangle((670,by0+50,980,by0+250),12,outline=ORG+(255,),width=4,fill=(60,34,22,255) if stage==3 else None)
        lab('المخزن',40,WHT,825,by0+120,260);lab('Backend',30,ORG,825,by0+175,260)
        lab('بتشوفها وبتدوس',26,(180,186,205),455,by0+222,280)
    if stage>=3:
        lab('مش بتشوفه',28,(255,190,150),825,by0+222,280)
        d.rectangle((300,by0+50,610,by0+250),fill=(14,17,30,200))
        lab('الواجهة',40,(110,116,140),455,by0+120,260)
    L.save(path)
pieces=[];events=[];T=0.0;twavs=[]
for i,(cap,segs,stg) in enumerate(CARDS):
    w=trim(i,WAVS[i]);twavs.append(w);wd=dur(w)
    pieces.append(dict(cap=cap,segs=segs,stg=stg,d=wd));events.append((T,'cam'));T+=wd
print('body total',round(T,2))
for i,p in enumerate(pieces):
    out=O+'p%02d.mp4'%i;d=p['d'];n=len(p['segs'])
    if os.path.exists(out+'.ok'): continue
    # segments
    parts=[]
    use_diag=(VAR=='draw' and p['stg'])
    for k,(clip,ss) in enumerate(p['segs']):
        sd=d/n;o2=O+'s%02d_%d.mp4'%(i,k)
        if use_diag: break
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',f'{sd+0.1:.3f}','-i',clip,'-vf',f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},eq=brightness=-0.25:saturation=0.9,"+("gblur=sigma=7,eq=brightness=-0.3," if clip==SITE else "")+"fps=30,setsar=1",'-an','-c:v','libx264','-crf','24','-preset','veryfast','-pix_fmt','yuv420p',o2],check=True);parts.append(o2)
    if use_diag:
        dg=O+'dg%02d.png'%i;diagram(p['stg'],dg)
        base=['-loop','1','-framerate','30','-t',f'{d:.3f}','-i',dg]
    else:
        open(O+'l%02d.txt'%i,'w').write(''.join(f"file '{x}'\n" for x in parts))
        bj=O+'bj%02d.mp4'%i
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'l%02d.txt'%i,'-c:v','libx264','-crf','24','-preset','veryfast','-r','30','-pix_fmt','yuv420p',bj],check=True)
        base=['-t',f'{d:.3f}','-i',bj]
    a=O+'a%02d.png'%i;b=O+'b%02d.png'%i
    if use_diag:
        txt_layer(p['cap'][0],36,WHT,640,60,maxw=900,glow=False).save(a);txt_layer(p['cap'][1],64,ORG,640,125,maxw=900).save(b)
    else:
        txt_layer(p['cap'][0],56,WHT,640,300,maxw=1000,glow=False).save(a);txt_layer(p['cap'][1],110,ORG,640,420,maxw=1100).save(b)
    extra=[]
    fg=f"[0:v]scale={W}:{H},fps=30[bg];"+("[bg][1:v]overlay=0:0[v1];" if not use_diag else "[bg]null[v1];")
    # inputs: 0 base,1 vig,2 a,3 b
    fg=f"[0:v]scale={W}:{H},fps=30,setsar=1[bg];[bg][1:v]overlay=0:0[v1];[2:v]format=rgba,fade=t=in:st=0.12:d=0.15:alpha=1[l1];[3:v]format=rgba,fade=t=in:st=0.22:d=0.15:alpha=1[l2];[v1][l1]overlay=0:0[v2];[v2][l2]overlay=0:0,format=yuv420p[out]"
    if use_diag: fg=fg.replace(f"[bg][1:v]overlay=0:0[v1]","[bg]null[v1]")
    open(O+'g%02d.txt'%i,'w').write(fg)
    cmd=['ffmpeg','-v','error','-y',*base,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',fr,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',a,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',b,
         '-filter_complex_script',O+'g%02d.txt'%i,'-map','[out]','-an','-c:v','libx264','-crf','24','-preset','veryfast','-r','30','-pix_fmt','yuv420p',out]
    subprocess.run(cmd,check=True);open(out+'.ok','w').write('1')
open(O+'list.txt','w').write(''.join(f"file '{O}p{i:02d}.mp4'\n" for i in range(len(pieces))))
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
