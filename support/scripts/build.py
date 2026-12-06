import subprocess,glob,os,math,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
B='/tmp/b/';D='/downloads/';O=B+'o/'
W,H=1280,720
ORG=(232,117,53);WHT=(244,243,239);COB=(36,88,216)
FB=B+'f.ttf'
def font(sz): return ImageFont.truetype(FB,sz,layout_engine=ImageFont.Layout.RAQM)
def txt_layer(s,sz,col,cx,cy,maxw=700,glow=True):
    L=Image.new('RGBA',(W,H),(0,0,0,0))
    f=font(sz)
    while f.getlength(s)>maxw and sz>24:
        sz-=4;f=font(sz)
    t=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(t)
    d.text((cx,cy),s,font=f,fill=col+(255,),anchor='mm',direction='rtl',language='ar')
    if glow:
        g=t.filter(ImageFilter.GaussianBlur(sz*0.12));a=g.split()[3].point(lambda v:min(255,int(v*0.9)))
        gl=Image.new('RGBA',(W,H),col+(0,));gl.putalpha(a);L.alpha_composite(gl)
    sh=Image.new('RGBA',(W,H),(0,0,0,0));sd=ImageDraw.Draw(sh)
    sd.text((cx+3,cy+4),s,font=f,fill=(0,0,0,150),anchor='mm',direction='rtl',language='ar')
    L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)));L.alpha_composite(t)
    return L
def icon_layer(kind,cx,cy):
    L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L);R=62
    d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=(17,18,22,235),outline=ORG+(255,),width=5)
    c=ORG+(255,);w=7
    if kind=='spark':
        for a in range(4):
            ang=a*math.pi/2; d.line((cx,cy,cx+34*math.cos(ang),cy+34*math.sin(ang)),fill=c,width=w)
        for a in range(4):
            ang=a*math.pi/2+math.pi/4; d.line((cx,cy,cx+20*math.cos(ang),cy+20*math.sin(ang)),fill=c,width=w-2)
    elif kind=='chat':
        d.rounded_rectangle((cx-34,cy-28,cx+34,cy+16),12,outline=c,width=w);d.polygon([(cx-14,cy+16),(cx-24,cy+36),(cx+2,cy+16)],fill=c)
        for k in(-14,0,14): d.ellipse((cx+k-3,cy-9,cx+k+3,cy-3),fill=c)
    elif kind=='code':
        d.line((cx-14,cy-24,cx-36,cy,cx-14,cy+24),fill=c,width=w,joint='curve');d.line((cx+14,cy-24,cx+36,cy,cx+14,cy+24),fill=c,width=w,joint='curve');d.line((cx+6,cy-26,cx-6,cy+26),fill=c,width=w-2)
    elif kind=='key':
        d.ellipse((cx-38,cy-18,cx-6,cy+14),outline=c,width=w);d.line((cx-6,cy-2,cx+38,cy-2),fill=c,width=w);d.line((cx+26,cy-2,cx+26,cy+14),fill=c,width=w);d.line((cx+38,cy-2,cx+38,cy+12),fill=c,width=w)
    elif kind=='git':
        d.line((cx-18,cy-30,cx-18,cy+30),fill=c,width=w);d.line((cx-18,cy+6,cx+22,cy-14),fill=c,width=w)
        for p in((-18,-30),(-18,30),(22,-14)): d.ellipse((cx+p[0]-9,cy+p[1]-9,cx+p[0]+9,cy+p[1]+9),fill=(17,18,22,255),outline=c,width=5)
    elif kind=='globe':
        d.ellipse((cx-34,cy-34,cx+34,cy+34),outline=c,width=w-2);d.ellipse((cx-14,cy-34,cx+14,cy+34),outline=c,width=5);d.line((cx-34,cy,cx+34,cy),fill=c,width=5)
    elif kind=='db':
        for k,y in enumerate((-22,0,22)):
            d.ellipse((cx-30,cy+y-10,cx+30,cy+y+10),outline=c,width=5)
        d.rectangle((cx-30,cy-22,cx-27,cy+22),fill=c);d.rectangle((cx+27,cy-22,cx+30,cy+22),fill=c)
    elif kind=='lock':
        d.rounded_rectangle((cx-28,cy-4,cx+28,cy+32),8,fill=c);d.arc((cx-18,cy-36,cx+18,cy+10),180,360,fill=c,width=w)
    elif kind=='check':
        d.line((cx-30,cy+2,cx-8,cy+24,cx+32,cy-22),fill=c,width=w+3,joint='curve')
    elif kind=='font':
        f=font(58);d.text((cx,cy),'Aa',font=f,fill=c,anchor='mm')
    elif kind=='user':
        d.ellipse((cx-14,cy-34,cx+14,cy-6),outline=c,width=w);d.arc((cx-34,cy,cx+34,cy+64),180,360,fill=c,width=w)
    g=L.filter(ImageFilter.GaussianBlur(10));a=g.split()[3].point(lambda v:int(v*.5))
    gl=Image.new('RGBA',(W,H),ORG+(0,));gl.putalpha(a);out=Image.new('RGBA',(W,H),(0,0,0,0));out.alpha_composite(gl);out.alpha_composite(L)
    return out
PH=664;PX=400;PY=(H-PH)//2
def frame_layer(pw):
    L=Image.new('RGBA',(W,H),(0,0,0,0))
    # vignette + dark tint for text side
    import numpy as np
    yy,xx=np.mgrid[0:H,0:W];r=np.minimum(1,np.sqrt(((xx-W/2)/(W*0.62))**2+((yy-H/2)/(H*0.7))**2))
    vv=Image.fromarray((140*r*r).astype('uint8'),'L');v=Image.new('RGBA',(W,H),(10,12,24,0))
    v.putalpha(vv);L.alpha_composite(v)
    d=ImageDraw.Draw(L);x0=PX-pw//2-7;y0=PY-7;x1=PX+pw//2+7;y1=PY+PH+7
    g=Image.new('RGBA',(W,H),(0,0,0,0));gd=ImageDraw.Draw(g);gd.rounded_rectangle((x0,y0,x1,y1),20,outline=COB+(255,),width=8)
    g=g.filter(ImageFilter.GaussianBlur(12));L.alpha_composite(g)
    d.rounded_rectangle((x0,y0,x1,y1),20,outline=(120,160,255,255),width=3)
    # gauge line with orange ticks under caption block
    d.line((520,545,1240,545),fill=(70,110,200,160),width=2)
    for x in(520,1240): d.line((x,533,x,557),fill=ORG+(255,),width=3)
    return L
# font fix for Latin: same font
S=[ # segment: (icon, [ (clip,ss,dur,broll,bstart,(l1,l2),zoom) ... ])
 ('spark',[('video-f1d4a909',5.5,None,'1800',1,('شايف الموقع ده؟','فهّمني AI'),None),('video-f1d4a909',None,None,'1730',3,('والرحلة بدأت من','الموبايل'),None)]),
 ('chat',[('video-a091212e',0,None,'1808',0,('البداية كانت','برومبت'),(1.4,.5,.30,.4,4.0)),('video-a091212e',None,None,'242',0,('بنقول للذكاء الاصطناعي','عايزين إيه بالظبط'),(1.4,.5,.30,.4,4.0))]),
 ('code',[('video-00b28437',0,2.5,'22760',1,('الأجنت','بيكتب الكود'),None),('video-00b28437',8.5,None,'29991',2,('بنستخدم','Z.ai'),None)]),
 ('key',[('video-3db91ed8',0,None,'34838',0,('طلعنا','مفتاح Gemini'),None),('video-3db91ed8',None,None,'12748',2,('زي كلمة سر','للموقع'),None)]),
 ('git',[('video-bf4bb634',12,3.88,'1728',2,('حساب','GitHub'),None),('video-bf4bb634',27,None,'17450',4,('وريبو','لحفظ المشروع'),(1.5,.5,.45,.4,3.2))]),
 ('globe',[('video-d08fd2f7',0,3.4,'31771',0,('بعدها','Vercel'),None),('video-d08fd2f7',30,None,'23282',1,('ينشر الموقع','على الإنترنت'),None)]),
 ('db',[('part_4959_c-dff9edd7',30.5,3.5,'21249',1,('قاعدة البيانات','Supabase'),None),('part_4959_c-dff9edd7',42,None,'253',2,('مشروع','جديد'),None)]),
 ('lock',[('video-df173174',34,4.3,'10396',0,('التوكن','تصريح مؤقت'),(1.5,.4,.17,.4,3.8)),('video-df173174',38.3,None,'221',3,('صلاحيات','ومدة محددة'),None)]),
 ('check',[('video-3403d053',9,3.5,'41638',0,('الأجنت','بنى ورفع الموقع'),None),('video-3403d053',45,None,'1800',5,('والرابط','شغال'),None)]),
 ('font',[('video-5a738d61',24,3.3,'153',0,('خط عربي','IBM Plex Sans Arabic'),None),('part_41d9_c-238cfbc0',72,None,'206',0,('ولوجو','بالذكاء الاصطناعي'),None)]),
 ('user',[('video-3a431357',27,6.0,'1781',1,('جربناه','كطالب حقيقي'),None),('video-3a431357',42,None,'1808',4,('الشرح','والأسئلة'),(1.5,.5,.33,.4,3.2))]),
]
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def dim(p):
    w,h=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',p]).decode().strip().split(',');return int(w),int(h)
pieces=[];events=[];T=0.0;wavs=[]
cache={}
for si,(ik,ps) in enumerate(S,1):
    wav=glob.glob(D+'seg%02d-*.wav'%si)[0];wavs.append(wav);wd=dur(wav)
    # resolve durations
    fixed=sum(p[2] for p in ps if p[2]);nfree=sum(1 for p in ps if p[2] is None)
    free=(wd-fixed)/max(1,nfree)
    t0=T;cur_ss={}
    for pi,p in enumerate(ps):
        clip,ss,d,br,bs,cap,zm=p
        d=d if d else free
        if ss is None: ss=cur_ss[clip]
        cur_ss[clip]=ss+d
        pieces.append(dict(seg=si,pi=pi,clip=clip,ss=ss,d=d,br=br,bs=bs,cap=cap,zm=zm,icon=ik,t=T))
        events.append((T,'whoosh'));events.append((T+0.2,'click'))
        if zm: events.append((T+zm[3],'cam'))
        T+=d
    # absorb rounding
    pieces[-1]['d']+= (t0+wd)-T;T=t0+wd
print('total',T)
json.dump(dict(events=events,wavs=wavs),open(B+'ev.json','w'))
for i,p in enumerate(pieces):
    src=D+p['clip']+'.mp4';w,h=dim(src);pw=int(round(PH*w/h/2)*2)
    il=O+'i%02d.png'%i;a=O+'a%02d.png'%i;b=O+'b%02d.png'%i
    icon_layer(p['icon'],900,255).save(il)
    txt_layer(p['cap'][0],46,WHT,880,400,glow=False).save(a)
    txt_layer(p['cap'][1],104,ORG,880,478,maxw=640).save(b)
    fr=O+'fr%d.png'%pw
    if not os.path.exists(fr): frame_layer(pw).save(fr)
    zm=p['zm'];d=p['d']
    if zm:
        zmax,_,fy_,t0,t1=zm[0],0,zm[2],zm[3],zm[4];fx=zm[1]
        s=f"min(1,max(0,(t-{t0})/0.5))*(1-min(1,max(0,(t-{t1})/0.5)))"
        Z=f"(1+{zmax-1}*({s})*({s})*(3-2*({s})))"
        rec=(f"[1:v]scale={pw}:{PH}[r0];[r0]scale=w='trunc({pw}*{Z}/2)*2':h='trunc({PH}*{Z}/2)*2':eval=frame[r1];"
             f"[r1]crop={pw}:{PH}:x='max(0,min(iw-{pw},iw*{fx}-{pw}/2))':y='max(0,min(ih-{PH},ih*{fy_}-{PH}/2))'[rec]")
    else:
        rec=f"[1:v]scale={pw}:{PH}[rec]"
    fg=(f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},eq=brightness=-0.22:saturation=0.85,fps=30[bg];"
        f"[bg][2:v]overlay=0:0[bg2];{rec};[bg2][rec]overlay={PX-pw//2}:{PY}[v1];"
        f"[3:v]format=rgba,fade=t=in:st=0.12:d=0.2:alpha=1[ic];[4:v]format=rgba,fade=t=in:st=0.2:d=0.2:alpha=1[l1];[5:v]format=rgba,fade=t=in:st=0.4:d=0.2:alpha=1[l2];"
        f"[v1][ic]overlay=0:0[v2];[v2][l1]overlay=0:0[v3];[v3][l2]overlay=0:0,format=yuv420p[out]")
    open(O+'g%02d.txt'%i,'w').write(fg)
    out=O+'p%02d.mp4'%i
    cmd=['ffmpeg','-v','error','-y','-ss',str(p['bs']),'-t',f'{d:.3f}','-i',B+'st/'+p['br']+'.mp4','-ss',f"{p['ss']:.3f}",'-t',f'{d:.3f}','-i',src,
      '-loop','1','-framerate','30','-t',f'{d:.3f}','-i',fr,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',il,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',a,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',b,
      '-filter_complex_script',O+'g%02d.txt'%i,'-map','[out]','-an','-c:v','libx264','-crf','27','-preset','veryfast','-r','30',out]
    if not os.path.exists(out+'.ok'):
        subprocess.run(cmd,check=True);open(out+'.ok','w').write('1')
    print(i,p['clip'],round(p['ss'],2),round(d,2),flush=True)
open(O+'list.txt','w').write(''.join(f"file '{O}p{i:02d}.mp4'\n" for i in range(len(pieces))))
json.dump(pieces,open(B+'pieces.json','w'))
