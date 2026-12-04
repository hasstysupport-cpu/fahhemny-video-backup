import sys,os,re,json,math,subprocess,bisect
sys.path.insert(0,'/downloads/v3/full')
import hook as H
from hook import *
from PIL import ImageFilter
TI=json.load(open('/downloads/v3/full/hk/timing.json'));OFF=json.load(open('/downloads/v3/full/hk/off.json'))
TOT=OFF[-1]+TI[-1]['dur']+.3;END=TOT;TOT=TOT+1.0
KEY={0:['عصر','أسهل'],1:['الموقع'],2:['حقيقي','ينفع'],3:['رحلتنا','موقع'],4:['المبرمجين','سهل','حاجتين'],5:['نكتشف','نبدأ']}
SEGS=[1,31,36,14,15,16,18,20,21,22,23,24,26,33,34,35,2]
ICONS={'عصر':'bot','AI':'bot','أسهل':'zap','أوامر':'message-square-text','الموقع':'globe','موقع':'globe','حقيقي':'help-circle','ينفع':'help-circle','رحلتنا':'route','خطوة':'route','المبرمجين':'users','سهل':'route','نكتشف':'rocket','نبدأ':'rocket','حاجتين':'help-circle','الطريق':'route'}
def clean(w):
    w=re.sub('[،.]','',w);return w
beats=[]
for k,d in enumerate(TI):
    ws=[(t+OFF[k],clean(w)) for t,w in d['words']];m=[]
    for t,w in ws:
        if m and w=='AI' and m[-1][1].endswith('الـ'):m[-1]=(m[-1][0],m[-1][1]+' AI')
        elif m and re.fullmatch('[A-Za-z]+',w) and re.fullmatch('[A-Za-z ]+',m[-1][1][-2:] if False else 'x'):m.append((t,w))
        else:m.append((t,w))
    cur=[]
    for t,w in m:
        iskey=any(x in strip(w) for x in KEY[k])
        if cur and (len(cur)>=2 or t<3.4):beats.append((k,cur));cur=[]
        cur.append((t,w))
        if strip(w)=='حاجتين':beats.append((k,cur));cur=[]
    if cur:beats.append((k,cur))
# beat records
B=[]
for i,(k,ws) in enumerate(beats):
    st=ws[0][0]-.03 if i else 0
    B.append(dict(k=k,ws=ws,st=max(0,st)))
for i,b in enumerate(B):b['en']=B[i+1]['st'] if i+1<len(B) else TOT
def beat_bg(i,b):
    txt=' '.join(strip(w) for _,w in b['ws']);ic=None
    for kk,v in ICONS.items():
        if kk in txt:ic=v;break
    cream=any(x in txt for x in('حاجتين','نكتشف','رحلتنا','خطوة'))
    if cream:return ('cream',ic or 'rocket')
    if ic and i%2==0:return ('icon',ic)
    return ('foot',i)
_bgc={}
def make_bg(i):
    if i in _bgc:return _bgc[i]
    b=B[i];kind,x=beat_bg(i,b)
    if kind=='cream':
        im=bg(PAPER).copy().convert('RGB');st=Image.new('L',(1920,1080),0);sd=ImageDraw.Draw(st)
        for xo in(-200,500,1200):sd.polygon([(xo,0),(xo+330,0),(xo+330-500,1080),(xo-500,1080)],fill=34)
        st=st.filter(ImageFilter.GaussianBlur(40));im=Image.composite(Image.new('RGB',(1920,1080),(120,118,100)),im,st)
    elif kind=='icon':
        base=bg(DEEP if i%4 else INK).copy();base.alpha_composite(tile('lu',x,TILEC[i%6],760).point(lambda v:int(v*.33)) if False else Image.eval(tile('lu',x,TILEC[i%6],760),lambda v:v) ,(0,0)) if False else None
        if x=='help-circle':
            q,_=wimg('?',1000,(232,117,53));a=q.split()[3].point(lambda v:int(v*.35));q.putalpha(a);paste_s(base,q,960,520,1,1)
        else:
            t_=tile('lu',x,TILEC[i%6],760);a=t_.split()[3].point(lambda v:int(v*.3));t_.putalpha(a);base.alpha_composite(t_,(580,160))
        im=base.convert('RGB')
    else:
        seg=SEGS[(i*5+1)%len(SEGS)];m,n=O.mb(seg);f=int(((i*37)%100)/100*max(1,n-2))
        fr=R.get_foot(seg,f,m,n).convert('RGB');y0=140+(i*97)%420;band=fr.crop((0,y0,500,y0+281))
        band=band.resize((1920,1080),Image.LANCZOS).filter(ImageFilter.GaussianBlur(10))
        im=Image.eval(band,lambda v:int(v*.55))
    _bgc[i]=im;return im
TI_k3=(OFF[3],OFF[3]+TI[3]['dur'])
def beat_img(i,t):
    b=B[i];kind,_=beat_bg(i,b);light=kind=='cream';col=INK if light else (255,255,255)
    im=make_bg(i).copy().convert('RGBA')
    counter=any(strip(w)=='حاجتين' for _,w in b['ws'])
    if any(x in strip(w) for _,w in b['ws'] for x in('رحلتنا','خطوة')) or (b['k']==3 and light):
        d_=ImageDraw.Draw(im);gs=(TI_k3[0],TI_k3[1]);pr=clamp((t-gs[0])/(gs[1]-gs[0]))
        pts=[(1850-1780*u_/60,860+110*math.sin(u_/60*5.2)-0*u_) for u_ in range(61)];n_=int(60*pr)
        d_.line(pts,fill=(232,117,53,255),width=12,joint='curve')
        px,py=pts[min(60,n_)];d_.ellipse((px-20,py-20,px+20,py+20),fill=(232,117,53,255),outline=(255,255,255,255),width=6)
    items=[]
    for j,(wt,w) in enumerate(b['ws']):
        if wt>t:continue
        iskey=any(x in strip(w) for x in KEY[b['k']]);c=(232,117,53) if iskey else col
        sz=190 if len(w)<8 else (150 if len(w)<12 else 120)
        if iskey and light:
            img0,tw0=wimg(w,sz,(255,255,255));pw=int(tw0+90);ph=int(sz*1.45);img=Image.new('RGBA',(pw,ph),(0,0,0,0));ImageDraw.Draw(img).rounded_rectangle((0,0,pw-1,ph-1),ph//2,fill=(17,18,40,255));img.alpha_composite(img0,(int((pw-tw0)/2),int((ph-img0.height)/2)));tw=pw
        else:img,tw=wimg(w,sz,c)
        items.append((wt,img,tw,sz))
    ys=[410,650] if len(b['ws'])>1 else ([690] if counter else [540])
    if len(items)==1 and len(b['ws'])>1:ys=[410,650]
    for j,(wt,img,tw,sz) in enumerate(items):
        u=clamp((t-wt)/.2);y=ys[min(j,len(ys)-1)]
        if counter and j==0:
            pass
        paste_s(im,img,960,y+30*(1-oc(u)),.7+.3*ob(u) if u<1 else 1,clamp(u*3))
    if counter:
        n=min(2,1+int(max(0,t-b['ws'][0][0])/.14)) if t>=b['ws'][0][0]-.0 else 0
        if t>=b['ws'][0][0]-.25:
            ci,_=wimg(str(n),330,(232,117,53));u=clamp((t-b['ws'][0][0]+.25)/.25);paste_s(im,ci,960,400,.7+.3*ob(u) if u<1 else 1,clamp(u*3))
    return im.convert('RGB')
def frame(T):
    if T>=END:
        f=Image.new('RGB',(1920,1080),INK);im=f.convert('RGBA');u=clamp((T-END)/.3);ii,_=wimg('فهّمني AI',210,(232,117,53));paste_s(im,ii,960,540,.8+.2*ob(u) if u<1 else 1,clamp(u*3));return im.convert('RGB')
    i=max(0,bisect.bisect_right([b['st'] for b in B],T)-1);t=T;b=B[i]
    f=beat_img(i,t);u=(T-b['st'])/.16
    if i and u<1:
        pb=make_bg(i-1);f=R.trans(pb,f,clamp(u))
        # keep text of current over transitioning: rebuild with bg trans then overlay current text only
    return f
def events():
    ev=[(0.0,'thump')]
    for i,b in enumerate(B):
        first=i==0 or B[i-1]['k']!=b['k']
        if i:ev.append((b['st'],'whoosh' if first else 'swipe'))
        for wt,w in b['ws']:
            if any(x in strip(w) for x in KEY[b['k']]):ev.append((wt,'pop' if 'ينفع' not in w else 'sparkle'))
            if strip(w)=='حاجتين':ev.append((wt+.14,'ding'))
    ev.append((TOT-1.5,'ding'));return ev
if __name__=='__main__':
    if sys.argv[1]=='test':
        ts=[float(x) for x in sys.argv[2:]];ims=[frame(t).resize((960,540)) for t in ts]
        S=Image.new('RGB',(1920,540*((len(ims)+1)//2)))
        for i,m in enumerate(ims):S.paste(m,((i%2)*960,(i//2)*540))
        S.save('/downloads/v3/full/hk2_test.png')
    else:
        json.dump(events(),open('/downloads/v3/full/hk2/events.json','w'))
        n=int(TOT*30);out='/downloads/v3/full/hk2/v.mp4'
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(n):p.stdin.write(frame(i/30).tobytes())
        p.stdin.close();p.wait();print('done',flush=True)
