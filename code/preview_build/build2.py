import subprocess,glob,os,math,json,sys
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
exec(src_top)
O=B+'o2/';os.makedirs(O,exist_ok=True)
WAVGLOB=os.environ.get('WAVGLOB','/downloads/seg%02d-*.wav')
CD=1.7
# (icon, concept(br,bs,l1,l2), recs[(clip,ss,lim,br,bs,cap,zoom)], continuous)
S=[
 ('spark',('1800',1,'شايف الموقع ده؟','فهّمني AI'),[('video-f1d4a909',5.5,17,'1730',3,('منصة مذاكرة','عربية'),None),('video-f1d4a909',None,17,'1730',6,('والرحلة بدأت من','الموبايل'),None)]),
 ('chat',('1808',0,'البداية','برومبت'),[('video-a091212e',0,11,'242',0,('رسالة للـ AI','بنوصف فيها الموقع'),(1.4,.5,.30,.5,3.5)),('video-a091212e',None,11,'1808',5,('وبنسلمها','لأجنت'),(1.4,.5,.30,.4,3.5))]),
 ('code',('22760',1,'الأجنت','بيكتب الكود بنفسه'),[('video-00b28437',0,2.6,'29991',2,('بيجرب','ويصلح أخطاءه'),None),('video-00b28437',8.5,14.1,'1749',0,('بنستخدم','Z.ai'),None)]),
 ('key',('34838',0,'مفتاح Gemini','زي كلمة سر'),[('video-3db91ed8',0,11.9,'12748',2,('من','Google AI Studio'),None),('video-3db91ed8',None,11.9,'31771',1,('لازم يفضل','سري'),None)]),
 ('git',('1728',2,'GitHub','مجلد المشروع'),[('video-bf4bb634',12,16.2,'17450',4,('حساب','GitHub'),None),('video-bf4bb634',27,31.5,'1730',8,('ريبو','جديد'),(1.5,.5,.45,.4,3.0))]),
 ('globe',('31771',0,'Vercel','يرفع الموقع'),[('video-d08fd2f7',0,3.6,'23282',1,('بعدها','Vercel'),None),('video-d08fd2f7',30,35.4,'4547',3,('مربوط','بـ GitHub'),None)]),
 ('db',('23282',1,'قاعدة البيانات','دفتر إلكتروني'),[('part_4959_c-dff9edd7',30.5,34.5,'21249',1,('مشروع','Supabase'),None),('part_4959_c-dff9edd7',42,48.1,'253',2,('الحسابات','والدروس'),None)]),
 ('lock',('10396',0,'التوكن','تصريح مؤقت'),[('video-df173174',34,42.6,'221',3,('بنكتب','اسمه'),(1.5,.4,.17,.4,3.0)),('video-df173174',None,42.6,'12748',5,('صلاحيات','ومدة'),None)]),
 ('check',('41638',0,'الأجنت','بنى الموقع'),[('video-3403d053',9,12.6,'1800',5,('بيراجع','كل خطوة'),None),('video-3403d053',45,49.5,'1730',2,('والرابط','شغال'),None)]),
 ('font',('153',0,'خط عربي','ولوجو'),[('video-5a738d61',24,27.4,'206',0,('خط','IBM Plex Sans Arabic'),None),('part_41d9_c-238cfbc0',72,75.5,'1800',6,('لوجو','بالـ AI'),None)]),
 ('user',('1781',1,'جربناه','كطالب حقيقي'),[('video-3a431357',27,33.2,'1808',4,('حساب','جديد'),None),('video-3a431357',42,46,'242',3,('درس','وشرح'),(1.5,.5,.33,.4,2.6))]),
]
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def dim(p):
    w,h=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',p]).decode().strip().split(',');return int(w),int(h)
def center_layers(i,cap):
    a=O+'ca%02d.png'%i;b=O+'cb%02d.png'%i
    txt_layer(cap[0],56,WHT,640,310,maxw=1000,glow=False).save(a)
    txt_layer(cap[1],128,ORG,640,420,maxw=1000).save(b)
    return a,b
pieces=[];events=[];T=0.0;wavs=[]
for si,(ik,con,recs) in enumerate(S,1):
    wav=sorted(glob.glob(WAVGLOB%si))[0];wavs.append(wav);wd=dur(wav)
    t0=T
    pieces.append(dict(kind='concept',seg=si,br=con[0],bs=con[1],cap=(con[2],con[3]),d=CD,t=T,icon=ik));events+= [(T,'cam'),(T+0.05,'whoosh')];T+=CD
    rem=wd-CD;d1=rem/2;cur=None
    for ri,r in enumerate(recs):
        clip,ss,lim,br,bs,cap,zm=r
        if ss is None: ss=cur
        d=d1 if ri==0 else rem-d1
        avail=max(0.5,lim-ss);play=min(d,avail)
        cur=ss+play
        if zm:
            zm=(zm[0],zm[1],zm[2],zm[3],min(zm[4],max(1.0,d-0.7)))
        pieces.append(dict(kind='rec',seg=si,clip=clip,ss=ss,d=d,play=play,br=br,bs=bs,cap=cap,zm=zm,icon=ik,t=T))
        events+=[(T,'whoosh'),(T+0.25,'click')]
        if zm: events.append((T+zm[3],'cam'))
        T+=d
    delta=(t0+wd)-T;pieces[-1]['d']+=delta;T=t0+wd
print('body total',T)
json.dump(dict(events=events,wavs=wavs,total=T),open(B+'ev2.json','w'))
only=[int(x) for x in sys.argv[1:]] if len(sys.argv)>1 else None
for i,p in enumerate(pieces):
    out=O+'p%02d.mp4'%i
    if os.path.exists(out+'.ok'): continue
    d=p['d']
    if p['kind']=='concept':
        a,b=center_layers(i,p['cap']);il=O+'ci%02d.png'%i
        icon_layer(p['icon'],640,215).save(il)
        fr=O+'vig.png'
        if not os.path.exists(fr):
            import numpy as np
            yy,xx=np.mgrid[0:H,0:W];r=np.minimum(1,np.sqrt(((xx-W/2)/(W*0.62))**2+((yy-H/2)/(H*0.7))**2))
            v=Image.new('RGBA',(W,H),(10,12,24,0));v.putalpha(Image.fromarray((150*r*r+40).astype('uint8'),'L'));v.save(fr)
        fg=(f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},eq=brightness=-0.25:saturation=0.9,fps=30[bg];[bg][1:v]overlay=0:0[v1];"
            f"[2:v]format=rgba,fade=t=in:st=0.05:d=0.15:alpha=1[ic];[3:v]format=rgba,fade=t=in:st=0.12:d=0.15:alpha=1[l1];[4:v]format=rgba,fade=t=in:st=0.25:d=0.15:alpha=1[l2];"
            f"[v1][ic]overlay=0:0[v2];[v2][l1]overlay=0:0[v3];[v3][l2]overlay=0:0,format=yuv420p[out]")
        open(O+'g%02d.txt'%i,'w').write(fg)
        cmd=['ffmpeg','-v','error','-y','-ss',str(p['bs']),'-t',f'{d:.3f}','-i',B+'st/'+p['br']+'.mp4','-loop','1','-framerate','30','-t',f'{d:.3f}','-i',fr,
             '-loop','1','-framerate','30','-t',f'{d:.3f}','-i',il,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',a,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',b,
             '-filter_complex_script',O+'g%02d.txt'%i,'-map','[out]','-an','-c:v','libx264','-crf','27','-preset','veryfast','-r','30',out]
    else:
        src=D+p['clip']+'.mp4';w,h=dim(src);pw=int(round(PH*w/h/2)*2)
        il=O+'i%02d.png'%i;a=O+'a%02d.png'%i;b=O+'b%02d.png'%i
        icon_layer(p['icon'],900,255).save(il)
        txt_layer(p['cap'][0],46,WHT,880,400,glow=False).save(a)
        txt_layer(p['cap'][1],104,ORG,880,478,maxw=640).save(b)
        fr=B+'o/fr%d.png'%pw
        if not os.path.exists(fr): frame_layer(pw).save(fr)
        zm=p['zm']
        pad=f",tpad=stop_mode=clone:stop_duration={max(0,d-p['play'])+0.1:.3f}" if d>p['play']+0.05 else ""
        if zm:
            zmax,fx,fy_,t0_,t1_=zm
            s=f"min(1,max(0,(t-{t0_})/0.5))*(1-min(1,max(0,(t-{t1_})/0.5)))"
            Z=f"(1+{zmax-1}*({s})*({s})*(3-2*({s})))"
            rec=(f"[1:v]scale={pw}:{PH}{pad}[r0];[r0]scale=w='trunc({pw}*{Z}/2)*2':h='trunc({PH}*{Z}/2)*2':eval=frame[r1];"
                 f"[r1]crop={pw}:{PH}:x='max(0,min(iw-{pw},iw*{fx}-{pw}/2))':y='max(0,min(ih-{PH},ih*{fy_}-{PH}/2))'[rec]")
        else:
            rec=f"[1:v]scale={pw}:{PH}{pad}[rec]"
        fg=(f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},eq=brightness=-0.22:saturation=0.85,fps=30[bg];"
            f"[bg][2:v]overlay=0:0[bg2];{rec};[bg2][rec]overlay={PX-pw//2}:{PY}[v1];"
            f"[3:v]format=rgba,fade=t=in:st=0.12:d=0.2:alpha=1[ic];[4:v]format=rgba,fade=t=in:st=0.2:d=0.2:alpha=1[l1];[5:v]format=rgba,fade=t=in:st=0.4:d=0.2:alpha=1[l2];"
            f"[v1][ic]overlay=0:0[v2];[v2][l1]overlay=0:0[v3];[v3][l2]overlay=0:0,format=yuv420p[out]")
        open(O+'g%02d.txt'%i,'w').write(fg)
        cmd=['ffmpeg','-v','error','-y','-ss',str(p['bs']),'-t',f'{d:.3f}','-i',B+'st/'+p['br']+'.mp4','-ss',f"{p['ss']:.3f}",'-t',f"{p['play']:.3f}",'-i',src,
          '-loop','1','-framerate','30','-t',f'{d:.3f}','-i',fr,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',il,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',a,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',b,
          '-filter_complex_script',O+'g%02d.txt'%i,'-map','[out]','-an','-c:v','libx264','-crf','27','-preset','veryfast','-r','30','-t',f'{d:.3f}',out]
    subprocess.run(cmd,check=True);open(out+'.ok','w').write('1');print(i,p['kind'],round(d,2),flush=True)
json.dump(pieces,open(B+'pieces2.json','w'))
open(O+'list.txt','w').write(''.join(f"file '{O}p{i:02d}.mp4'\n" for i in range(len(pieces))))
