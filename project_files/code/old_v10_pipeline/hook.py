import sys,os,re,json,math,subprocess,glob
sys.path.insert(0,'/downloads/v3/full')
import opener as O
from opener import *
WD=os.environ.get('HKWAV','/downloads/hk_wav/')
O.SP='/'
O.WAV=[WD+'h%d'%i for i in range(6)]
O.TXT=["احنا دلوقتي في عصر الـ AI، وعمل موقع بقى أسهل بكتير من زمان.",
"تدي الـ AI شوية أوامر، ويعملك الموقع كله.",
"بس هل الكلام ده حقيقي؟ وهل ينفع يتطبق فعلا؟",
"احنا في رحلتنا دي قررنا نعمل موقع كامل للـ AI، ونمشي معاه خطوة بخطوة.",
"وعايزين نعرف حاجتين. هل ده بيستبدل المبرمجين ولا لأ؟ وهل الطريق ده سهل ولا لأ؟",
"عشان كده، هنبدأ الطريق ده مع بعض، ونكتشف."]
O.TERMS=[[('عصر','bot','عصر الذكاء الاصطناعي'),('أسهل','zap','أسهل بكتير'),('زمان','history','من زمان')],
[('أوامر','message-square-text','شوية أوامر'),('الموقع','globe','الموقع كله')],
[('حقيقي','help-circle','حقيقي؟'),('ينفع','check','ينفع يتطبق؟')],
[],
[('المبرمجين','users','يستبدل المبرمجين؟'),('سهل','route','الطريق سهل؟')],
[]]
TT=['عصر الـ AI','أوامر وموقع كامل','هل ده حقيقي؟','الرحلة','سؤالين','يلا نكتشف']
HH=['bot','sparkles','help-circle','route','help-circle','rocket']
ST=[('lightbulb','الفكرة'),('message-square-text','البرومبت'),('globe','الموقع'),('rocket','النشر')]
BG=[DEEP,PAPER,DEEP,PAPER,INK,DEEP]
def pathxy(u):
    x=1750-1580*u;y=850+62*math.sin(u*math.pi*2.2);return x,y
def route(im,t,d,light,prog,rev):
    dr=ImageDraw.Draw(im);col=(255,255,255,70) if not light else (17,18,22,50)
    pts=[pathxy(i/80) for i in range(81)]
    ov=Image.new('RGBA',im.size,(0,0,0,0));od=ImageDraw.Draw(ov)
    od.line(pts,fill=col,width=14,joint='curve')
    n=int(80*prog)
    if n>1:od.line(pts[:n+1],fill=(232,117,53,255),width=14,joint='curve')
    im.alpha_composite(ov)
    for i,(ic,lab) in enumerate(ST):
        u=i/3;x,y=pathxy(u);a=clamp((t-rev[i])/.4)
        if a<=0:continue
        paste_s(im,tile('lu',ic,TILEC[i],130),x,y,(.5+.5*ob(a)) if a<1 else 1,clamp(a*2))
        f=font(40);tw=f.getlength(lab,direction='rtl');L=Image.new('RGBA',(int(tw)+40,70),(0,0,0,0))
        ImageDraw.Draw(L).text((20,6),lab,font=f,fill=((255,255,255,255) if not light else INK+(255,)),direction='rtl',language='ar')
        paste_s(im,L,x,y+100 if i%2==0 else y-105,1,clamp(a*2))
    x,y=pathxy(prog);dr=ImageDraw.Draw(im);dr.ellipse((x-22,y-22-0,x+22,y+22),fill=RED,outline=(255,255,255),width=6)
def cap3(im,pt,d,light,y0=470):
    col=INK if light else (255,255,255);cur=None
    for ch in d['chunks']:
        if ch[0][0]-.02<=pt:cur=ch
    if cur is None:return
    idx=d['chunks'].index(cur);nxt=d['chunks'][idx+1][0][0] if idx+1<len(d['chunks']) else d['dur']+.3
    if pt>nxt-.02:return
    mg=[]
    for t0,w in cur:
        if mg and re.fullmatch(r'[A-Za-z0-9.\-+#]+',w) and re.fullmatch(r'[A-Za-z0-9.\-+# ]+',mg[-1][1]):mg[-1]=(mg[-1][0],mg[-1][1]+' '+w)
        else:mg.append((t0,w))
    cur=mg;MAXW=1560
    def lay(size):
        sp=int(size*.28);items=[wimg(w,size,col) for _,w in cur];lines=[[]];cw=0
        for (t0,w),(img,tw) in zip(cur,items):
            if cw+tw+(sp if lines[-1] else 0)>MAXW and lines[-1]:lines.append([]);cw=0
            lines[-1].append((t0,img,tw));cw+=tw+(sp if len(lines[-1])>1 else 0)
        return lines,sp
    lines,sp=lay(96)
    if len(lines)>2:lines,sp=lay(80)
    out=clamp((nxt-pt)/.15);n=len(lines);yy=y0-(n-1)*60
    for li,ln in enumerate(lines):
        tot=sum(t for _,_,t in ln)+sp*(len(ln)-1);x=960+tot/2
        for t0,img,tw in ln:
            u=clamp((pt-t0)/.22)
            if u>0:paste_s(im,img,x-tw/2,yy+li*120+26*(1-oc(u)),.75+.25*ob(u) if u<1 else 1,clamp(u*2.5)*out)
            x-=tw+sp
def comp(k,d,t):
    c=BG[k];light=sum(c)/3>150;im=bg(c).copy();col=INK if light else (255,255,255)
    # title
    u=clamp((t-.05)/.4);title=TT[k];sz=130;ff=font(sz)
    while ff.getlength(title,direction='rtl')>1500 and sz>60:sz-=4;ff=font(sz)
    tw=ff.getlength(title,direction='rtl');L=Image.new('RGBA',(int(tw)+80,int(sz*1.7)),(0,0,0,0));ImageDraw.Draw(L).text((40,10),title,font=ff,fill=col+(255,),direction='rtl',language='ar')
    paste_s(im,L,960+(tw)/2*0-0,135+20*(1-oc(u)),.85+.15*ob(u) if u<1 else 1,clamp(u*2))
    th=tile('lu',HH[k],TILEC[k],150);paste_s(im,th,960+tw/2+130,140,1,clamp(u*2))
    prog=0;rev=[9e9]*4
    if k==1:
        _,seg,a,b=SRC[1] if False else ('s',1,36.0,48.5);fr=foot(1,a+(b-a)*min(1,t/d['dur'])).crop((0,0,500,524)).resize((420,440))
        frame_box(im,750,640,420,440 if False else 440,26) if False else None
        frame_box(im,750,610,420,440,26);im.paste(fr,(750,610))
    if k in(3,5):
        L_=d['dur'];
        if k==3:rev=[L_*q for q in(.12,.35,.55,.75)];prog=min(.78,.78*t/L_)
        else:rev=[-1]*4;prog=min(1,.15+.85*t/(d['dur']*.9))
        route(im,t,d,light,prog,rev)
    act=[x for x in d['terms'] if x[0]<=t]
    n=len(d['terms'])
    pos={1:[(1590,830),(330,830)],2:[(1440,830),(480,830)],4:[(1440,830),(480,830)],0:[(1590,830),(960,830),(330,830)]}.get(k,[])
    for j,x in enumerate(act):
        u=clamp((t-x[0])/.38);cd=card2(x[1],x[2],k+j,light);p=pos[j] if k!=1 else pos[j]
        paste_s(im,cd,p[0],p[1],.55+.45*ob(u) if u<1 else 1,clamp(u*2.5))
    cap3(im,t,d,light)
    return im.convert('RGB')
def rsec(k,prev,TI):
    out=f'/downloads/v3/full/hk/s{k+1}.mp4'
    if os.path.exists(out):return None
    d=TI[k];n=int(round(d['dur']*30));tmp=out+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-f','mp4',tmp],stdin=subprocess.PIPE)
    last=None
    for i in range(n):
        t=i/30;fr=comp(k,d,t)
        if prev is not None and t<.42:fr=R.trans(prev,fr,t/.42)
        p.stdin.write(fr.tobytes());last=fr
    p.stdin.close();p.wait();os.rename(tmp,out);return last
if __name__=='__main__':
    TI=[O.timing(k) for k in range(6)]
    json.dump(TI,open('/downloads/v3/full/hk/timing.json','w'),ensure_ascii=False)
    a=sys.argv[1]
    if a=='test':
        k=int(sys.argv[2]);ts=[float(x) for x in sys.argv[3:]];ims=[comp(k,TI[k],t).resize((960,540)) for t in ts]
        S=Image.new('RGB',(1920,540*((len(ims)+1)//2)))
        for i,m in enumerate(ims):S.paste(m,((i%2)*960,(i//2)*540))
        S.save('/downloads/v3/full/hk_test.png')
    else:
        prev=None
        for k in range(6):
            r=rsec(k,prev,TI);prev=r if r is not None else None
            print(k+1,'done',flush=True)
