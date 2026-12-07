import subprocess,os,sys,json
# Section 6 build (v5 script): "الذكاء الاصطناعي بيشتغل إزاي؟". Usage: python3 section2.py OUT.mp4
# Mixkit stock + his live-site recording (first seconds) + typed-text scenes rendered from real text (no icons). SFX = Mixkit 1133 vol 0.5 at every text appearance.
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
exec(src_top)
from PIL import Image,ImageDraw
import numpy as np
OUT=sys.argv[1]
B='/tmp/b/';O=B+'s10/b/';os.makedirs(O,exist_ok=True);ST=B+'s10/st/';D2='/downloads/'
SITE=D2+'site_login_test_v2.mp4'
S=lambda i:ST+str(i)+'.mp4'
import glob
def wv(t): return glob.glob(D2+'speech-20261206-'+t+'-*.wav')[0]
import glob as _g
WAVS=[_g.glob(D2+'speech-20261207-'+t+'-*.wav')[0] for t in ['104303','104311','104316','104322','104329','104338','104347','104354','104401','104408']]
LEAD=0.2
def P(t,c,kind='clip',clip=None,ss=0,band=False,states=None):return dict(t=t,cap=c,kind=kind,clip=clip,ss=ss,band=band,states=states)
T='/tmp/b/s10/st/'
def CYC(t,c,hl):return P(t,c,kind='cyc',states=hl)
def Q(t,c,clip,ss=0):return P(t,c,clip=clip,ss=ss,band=True)
def D(t,c):return P(t,c,kind='dark')
def DOC(t,c,key,hl,col,tag):return P(t,c,kind='doc',states=(key,hl,col,tag))
STK=lambda i:T+str(i)+'.mp4'
BL=(90,170,255);GR=(80,205,140);RD=(245,90,90);YL=(250,205,70)
DOCS={'api':["# 4. TECH STACK — USE CURRENT SUPPORTED VERSIONS","Do not guess package versions or copy outdated snippets.","Before implementation, check current official documentation for","Next.js, Supabase SSR, Gemini SDK/models, Vercel, and Railway."],
'cap':["## API quota and abuse prevention","- Implement a simple per-user daily cap configurable through AI_DAILY_LIMIT","(initial development value: 10 generation operations/day).","- Add a reasonable per-minute limit."]}
STK=lambda i:T+str(i)+'.mp4'
BL=(90,170,255);GR=(80,205,140);RD=(245,90,90);YL=(250,205,70)
def Q(t,c,clip,ss=0):return P(t,c,clip=clip,ss=ss,band=True)
def D(t,c):return P(t,c,kind='dark')
def DOC(t,c,key,hl,col,tag):return P(t,c,kind='doc',states=(key,hl,col,tag))
def DG(t,c,mode,fwd,ret,hl=-1):return P(t,c,kind='dg',states=(mode,fwd,ret,hl))
CARDS=[
 [D(0,('نيجي لكلمة','هتسمعها في كل مكان')),D(2.5,('API',''))],
 [Q(0,('تخيل إنك','قاعد في مطعم'),STK(44019),0),Q(2.0,('مش داخل','المطبخ'),STK(4672),0),Q(3.3,('«اعملّي','كشري»'),STK(4672),4),Q(4.6,('فيه','جرسون!'),STK(44019),2)],
 [DG(0,('بتديله','الطلب'),'rest',1,0,1),DG(1.3,('يوصّله','للمطبخ'),'rest',2,0,2),DG(2.5,('ويرجعلك','الأكل'),'rest',2,2,0)],
 [DG(0,('الـ API','هو الجرسون ده'),'rest',0,0,1),DG(2.0,('وسيط','بين برنامجين'),'rest',0,0,-1),DG(3.4,('برنامج بيطلب','وبرنامج بيرد'),'real',2,2,-1),DG(5.5,('الـ API','هو الطريق بينهم'),'real',0,0,1),DG(7.0,('معاه','قواعد الكلام'),'real',0,0,1)],
 [DG(0,('في','مشروعنا'),'real',0,0,-1),DG(1.0,('الموقع','هو الزبون'),'real',0,0,0),DG(2.45,('Gemini','هو المطبخ'),'real',0,0,2),DG(4.2,('الموقع مش بيعرف','يشرح الدرس بنفسه'),'real',0,0,0),DG(6.7,('بيبعت طلب','لـ Gemini'),'real',2,0,-1),DG(7.9,('عن طريق','الـ API'),'real',2,0,1),DG(9.4,('«اشرح','الدرس ده»'),'real',2,0,-1),DG(10.5,('بيرجعله','الرد'),'real',2,2,-1),DG(12.0,('الموقع','بيعرضه للطالب'),'real',2,2,0)],
 [D(0,('كل مطعم','ليه منيو')),D(1.7,('اللي تقدر','تطلبه وإزاي')),D(3.6,('الـ API','ليه وثائق')),D(5.6,('الطلب بيتكتب','إزاي')),D(7.5,('برومبتنا','فيه سطر بالإنجليزي')),DOC(8.6,('Do not guess','package versions'),'api',[1],BL,'من البرومبت'),DOC(11.0,('or copy','outdated snippets'),'api',[1],BL,'من البرومبت'),DOC(14.4,('متخمّنش',''),'api',[2,3],BL,'من البرومبت'),DOC(15.9,('افتح التوثيق','الرسمي الأول'),'api',[2,3],BL,'من البرومبت')],
 [D(0,('حاجتين','مهمين')),D(1.4,('الأولى','المفتاح')),D(2.9,('المطعم مش بيخدم','أي حد غريب')),D(5.2,('الـ API بيطلب مفتاح','بيعرّف إنت مين')),D(8.3,('القسم','الجاي'))],
 [D(0,('التانية','الحدود')),D(1.3,('المطعم ممكن','يقولك')),D(2.4,('مقدرش أخدم','خمسين طلب')),D(3.8,('في نفس','اللحظة')),D(5.2,('الـ API','ليه حد أقصى')),D(6.8,('لعدد','الطلبات'))],
 [D(0,('بعض الخدمات','مجانية لحد معين')),D(2.2,('وبعدها','بتتحاسب')),D(3.8,('لازم تعرف','حدود الخدمة')),D(5.6,('وتحط حد أقصى','في موقعك')),D(8.0,('برومبتنا','فيه سطر')),DOC(9.5,('Implement a simple','per-user daily cap'),'cap',[1,2],RD,'من البرومبت'),D(12.0,('ما كانش موجود','في النتيجة التانية'))],
 [D(0,('الجملة اللي','لازم نفتكرها')),D(2.0,('الـ API','هو الجرسون')),D(3.4,('بيوصّل طلب','من برنامج لبرنامج')),D(6.0,('وليه','مفتاح وحدود'))],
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
    labs=['زبون','جرسون','مطبخ'] if mode=='rest' else ['الموقع','API','Gemini']
    L=Image.new('RGBA',(W,H),(14,17,30,255));d=ImageDraw.Draw(L)
    xs=[1060,640,220];y0,y1=430,550
    for i,x in enumerate(xs):
        lit=(hl==i)
        d.rounded_rectangle((x-120,y0,x+120,y1),22,fill=ORG+(255,) if lit else (24,28,46,255),outline=ORG+(255,),width=4)
        if mode=='real' and i==2:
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
    clip=p['clip'];ss=p['ss'];eqs="eq=brightness=-0.25:saturation=0.9"
    if p['kind'] in('dark','type','kb','doc','cyc','dg'):
        states=p['states'] if p['kind'] in('type','kb') else None
        bs=O+'bs%02d.mp4'%j
        if p['kind'] in('dark','doc','cyc','dg'): {'dark':darkbg,'doc':docbg,'cyc':cycbg,'dg':dgbg}[p['kind']](*( [O+'bg%02d.png'%j] if p['kind']=='dark' else [O+'bg%02d.png'%j,p['states']] ));extra_paste(O+'bg%02d.png'%j,p.get('extra'));subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',f"{d:.3f}",'-i',O+'bg%02d.png'%j,'-c:v','libx264','-crf','24','-pix_fmt','yuv420p',bs],check=True)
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
    if p['kind'] in('type','kb','doc','cyc','dg'): txt_layer(p['cap'][0],56,WHT,640,120,maxw=1000,glow=False).save(a);txt_layer(p['cap'][1],100,ORG,640,250,maxw=1000).save(b)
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
