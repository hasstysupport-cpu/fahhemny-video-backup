import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
FB='/downloads/v3/fonts/IBMPlexSansArabic-Bold.ttf'; FM='/downloads/v3/fonts/IBMPlexSansArabic-Medium.ttf'
def F(sz,b=True): return ImageFont.truetype(FB if b else FM,sz,layout_engine=ImageFont.Layout.RAQM)
INK=(0x11,0x12,0x16); PAPER=(0xF4,0xF3,0xEF); COB=(0x24,0x58,0xD8); DEEP=(0x18,0x2A,0x77); RED=(0xD8,0x4A,0x43); ORG=(0xE8,0x75,0x35)
def cl(x,a=0,b=1): return min(max(x,a),b)
def eo(u): u=cl(u); return 1-(1-u)**3
def eio(u): u=cl(u); return 3*u*u-2*u**3
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
rad=np.clip(1-np.sqrt(((xx-W/2)/(W*0.6))**2+((yy-H*0.45)/(H*0.7))**2),0,1)**2
_ink=np.array(INK,np.float32)/255; _deep=np.array(DEEP,np.float32)/255; _cob=np.array(COB,np.float32)/255
BG0=_ink+_deep*(rad[...,None]*0.5)
gm=np.zeros((H+240,W),np.float32)
for y in range(0,H+240,120): gm[y:y+2,:]=1
for x in range(0,W,120): gm[:,x:x+2]=1
gfade=np.clip(1-np.sqrt(((xx-W/2)/(W*0.55))**2+((yy-H/2)/(H*0.6))**2),0,1)
def bg(t):
    g=np.roll(gm,int(t*18)%120,0)[:H]
    return BG0+(_cob*(g*gfade*0.10)[...,None])
class Lay:
    def __init__(s): s.o=Image.new('RGBA',(W,H),(0,0,0,0)); s.g=Image.new('RGBA',(W,H),(0,0,0,0)); s.d=ImageDraw.Draw(s.o); s.gd=ImageDraw.Draw(s.g)
    def rr(s,box,r,fill=None,outline=None,w=2,glow=None,ga=0):
        s.d.rounded_rectangle(box,r,fill=fill,outline=outline,width=w)
        if glow: s.gd.rounded_rectangle(box,r,fill=glow+(int(255*ga),))
    def ell(s,box,fill=None,outline=None,w=2,glow=None,ga=0):
        s.d.ellipse(box,fill=fill,outline=outline,width=w)
        if glow:
            if fill is None: s.gd.ellipse(box,outline=glow+(int(255*ga),),width=w+4)
            else: s.gd.ellipse(box,fill=glow+(int(255*ga),))
    def line(s,pts,fill,w=3,glow=None,ga=0):
        s.d.line(pts,fill=fill,width=w,joint='curve')
        if glow: s.gd.line(pts,fill=glow+(int(255*ga),),width=w+4)
    def apply(s,frame):
        g=np.asarray(s.g,np.float32)/255
        gb=np.asarray(s.g.resize((W//4,H//4),Image.BILINEAR).filter(ImageFilter.GaussianBlur(7)).resize((W,H),Image.BICUBIC),np.float32)/255
        frame=frame+gb[...,:3]*gb[...,3:4]*2.2
        o=np.asarray(s.o,np.float32)/255; a=o[...,3:4]
        return frame*(1-a)+o[...,:3]*a
def col(c,a=1.0): return c+(int(255*cl(a)),)
# ---------- scene L2: network + pulses
rs=np.random.default_rng(5); NODES=rs.random((52,4))
def scene_L2(t,cuts):
    f=bg(t); L=Lay()
    pts=[]
    for i,(a,b,c,d) in enumerate(NODES):
        x=a*W+math.sin(t*0.5+c*6.28)*70+ (t*10*(d-0.5)); y=b*H+math.cos(t*0.4+d*6.28)*55
        pts.append((x%W,y%H))
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            dx=pts[i][0]-pts[j][0]; dy=pts[i][1]-pts[j][1]; dd=math.hypot(dx,dy)
            if dd<250: L.d.line([pts[i],pts[j]],fill=col(COB,0.8*(1-dd/250)),width=2)
    for i,(x,y) in enumerate(pts):
        r=3+int(NODES[i][2]*4); L.ell((x-r,y-r,x+r,y+r),fill=col(PAPER if i%7 else ORG,0.8),glow=COB,ga=0.8)
    for c0 in cuts:
        u=(t-c0)/0.9
        if 0<u<1:
            r=int(120+u*900); L.ell((W//2-r,H//2-r,W//2+r,H//2+r),outline=col(ORG if c0==cuts[0] else COB,0.6*(1-u)),w=4,glow=ORG,ga=0.25*(1-u))
    return L.apply(f)
# ---------- scene L6: prompt -> site -> review/fix
rs2=np.random.default_rng(9); CODEW=[int(rs2.integers(140,520)) for _ in range(13)]; CODEC=[PAPER,COB,ORG,COB,PAPER,COB,ORG,PAPER,COB,COB,ORG,PAPER,COB]
CMD='اعمل لي موقع تعليمي'
cmdm=Image.new('L',(760,90),0); _d=ImageDraw.Draw(cmdm); _bb=_d.textbbox((0,0),CMD,font=F(56)); CW=_bb[2]-_bb[0]
_d.text((740-CW-_bb[0],10-_bb[1]+10),CMD,font=F(56),fill=255)
CMDA=np.asarray(cmdm,np.float32)/255
def scene_L6(t,cuts):
    s0,s1,s2=cuts[0],cuts[1],cuts[2]
    f=bg(t); L=Lay()
    # prompt panel
    L.rr((150,150,890,430),30,fill=col((18,20,28),0.96),outline=col(COB,0.9),w=3,glow=COB,ga=0.25)
    for i,c in enumerate([RED,ORG,PAPER]): L.ell((190+i*34,184,208+i*34,202),fill=col(c,0.9))
    L.d.text((860,198),'Prompt',font=F(30,False),fill=col((150,160,190)),anchor='rm')
    # typing reveal from right
    prog=eio((t-s0-0.1)/0.95)
    # send
    press=cl((t-(s0+1.15))/0.2)
    # glow button
    bx,by=220,385
    L.ell((bx-30,by-30,bx+30,by+30),fill=col(ORG,1),glow=ORG,ga=0.5+0.4*math.sin(press*3.14) if press>0 else 0.35)
    L.line([(bx-10,by+8),(bx,by-10),(bx+10,by+8)],fill=col(INK,1),w=5)
    # code panel
    L.rr((150,470,890,860),30,fill=col((18,20,28),0.96),outline=col(COB,0.6),w=2)
    scan=cl((t-s2)/1.3)
    for i in range(13):
        y=520+i*27
        ta=s1+i*0.11
        if t<ta: continue
        w=int(CODEW[i]*eo((t-ta)/0.2)); c=CODEC[i]
        bad=i in(4,9); err=bad and (s2+0.55<=t<s2+1.45)
        fixed=bad and t>=s2+1.45
        cc=RED if err else c
        L.rr((200,y,200+w,y+12),6,fill=col(cc,0.9 if err else 0.7),glow=(RED if err else None),ga=0.5)
        if err: L.rr((172,y-3,186,y+15),7,fill=col(RED,1),glow=RED,ga=0.7)
        if fixed:
            u=eo((t-(s2+1.45))/0.25); cx,cy=179,y+6
            L.line([(cx-7,cy),(cx-2,cy+6),(cx+8,cy-6)],fill=col(ORG,u),w=4,glow=ORG,ga=0.6*u)
    if 0<scan<1:
        sy=int(470+scan*390); L.rr((160,sy-3,880,sy+3),3,fill=col(COB,0.9),glow=COB,ga=0.9)
    # browser
    L.rr((960,150,1770,860),30,fill=col((20,22,30),0.97),outline=col(COB,0.9),w=3,glow=COB,ga=0.22)
    for i,c in enumerate([RED,ORG,PAPER]): L.ell((1000+i*34,184,1018+i*34,202),fill=col(c,0.9))
    L.rr((1130,176,1730,210),17,fill=col((34,38,52),1))
    def blk(box,r,ts,fill,dy=26,outline=None,ga=0):
        u=eo((t-(s1+ts))/0.32)
        if u<=0: return
        b=(box[0],box[1]+int((1-u)*dy),box[2],box[3]+int((1-u)*dy))
        L.rr(b,r,fill=col(fill,u) if fill else None,outline=col(outline,u) if outline else None,w=2,glow=(outline or fill),ga=ga*u)
    blk((1010,250,1720,330),14,0.05,(30,34,48))
    blk((1010,370,1500,430),12,0.25,ORG,ga=0.4)
    blk((1010,450,1650,478),10,0.4,(70,78,104)); blk((1010,494,1560,522),10,0.46,(54,60,84))
    blk((1010,560,1180,620),16,0.6,COB,ga=0.5)
    for i in range(3):
        x=1010+i*240; blk((x,660,x+220,830),20,0.8+i*0.18,None,outline=COB,ga=0.25)
    out=L.apply(f)
    # typed command text (white) revealed from right
    if prog>0:
        vis=int(CW*prog+40); m=np.zeros((90,760),np.float32); m[:,760-vis:]=CMDA[:,760-vis:]
        y0=300-45; x0=150+20
        out[y0:y0+90,x0:x0+760]=out[y0:y0+90,x0:x0+760]*(1-m[...,None])+np.array(PAPER,np.float32)/255*m[...,None]
        cx=x0+760-vis+ (0 if prog>=1 else 0)
        if int(t*3)%2==0 and prog<1.0 or prog>=1 and int(t*3)%2==0:
            out[y0+8:y0+84,max(0,cx-6):cx-2]=np.array(ORG,np.float32)/255
    return out
# ---------- scene L7: ring + cards
def scene_L7(t,cuts):
    c0,c1,c2=cuts[0],cuts[1],cuts[2]; f=bg(t); L=Lay()
    cx,cy,R=620,470,250
    u=cl((t-c0)/(cuts[3]-c0 if len(cuts)>3 else 3.5))
    n=36
    for i in range(n):
        a=-math.pi/2+i*2*math.pi/n; lit=(i/n)<=eio((t-c0)/ (c2-c0+1.1))
        r1=R-(26 if lit else 16); r2=R
        c=ORG if lit else (70,78,104)
        L.line([(cx+r1*math.cos(a),cy+r1*math.sin(a)),(cx+r2*math.cos(a),cy+r2*math.sin(a))],fill=col(c,1 if lit else 0.8),w=8 if lit else 5,glow=(ORG if lit else None),ga=0.7)
    L.ell((cx-R+60,cy-R+60,cx+R-60,cy+R-60),outline=col(COB,0.7),w=3,glow=COB,ga=0.3)
    L.ell((cx-14,cy-14,cx+14,cy+14),fill=col(ORG,1),glow=ORG,ga=0.8)
    ha=-math.pi/2+eio((t-c0)/(c2-c0+1.1))*2*math.pi*0.92
    L.line([(cx,cy),(cx+(R-80)*math.cos(ha),cy+(R-80)*math.sin(ha))],fill=col(PAPER,1),w=6,glow=PAPER,ga=0.3)
    # cards
    def card(x,y,tt,kind):
        u=eo((t-tt)/0.4)
        if u<=0: return
        dy=int((1-u)*40)
        L.rr((x,y+dy,x+520,y+dy+170),26,fill=col((20,22,30),0.97*u),outline=col(COB,u),w=3,glow=COB,ga=0.2*u)
        L.ell((x+30,y+dy+30,x+86,y+dy+86),fill=col(ORG if kind==0 else COB,u),glow=ORG if kind==0 else COB,ga=0.5*u)
        for k,(wd) in enumerate([300,220,160]):
            L.rr((x+110,y+dy+36+k*30,x+110+int(wd*u),y+dy+48+k*30),6,fill=col((90,100,130) if k else PAPER,0.9*u))
    card(1000,170,c0+0.3,0); card(1090,400,c1+0.1,1); card(1000,630,c2+0.1,0)
    return L.apply(f)
# ---------- scene L10: agent checklist
ROWS=['تصميم الصفحة','كتابة الكود','مراجعة الأخطاء','نشر الموقع']
_rm=[]
for r_ in ROWS:
    im=Image.new('L',(520,70),0); d=ImageDraw.Draw(im); bb=d.textbbox((0,0),r_,font=F(44)); d.text((510-(bb[2]-bb[0])-bb[0],12-bb[1]+8),r_,font=F(44),fill=255); _rm.append(np.asarray(im,np.float32)/255)
def scene_L10(t,cuts):
    c0,c1=cuts[0],cuts[1]; f=bg(t); L=Lay()
    L.rr((520,150,1400,820),34,fill=col((18,20,28),0.97),outline=col(COB,0.95),w=3,glow=COB,ga=0.28)
    # agent badge
    pulse=0.5+0.5*math.sin(t*6)
    L.ell((560,190,596,226),fill=col(ORG,1),glow=ORG,ga=0.5+0.4*pulse)
    L.d.text((1360,208),'Agent',font=F(40),fill=col(PAPER),anchor='rm')
    times=[c0+0.35,c0+0.95,c1+0.15,c1+0.7]
    ys=[300,430,560,690]; done=0
    for i in range(4):
        y=ys[i]; u=eo((t-times[i])/0.3); 
        if t>=times[i]: done+=1
        L.rr((580,y,640,y+60),14,outline=col(COB if u<=0 else ORG,1),fill=col(ORG,u) if u>0 else None,w=3,glow=ORG if u>0 else None,ga=0.6*u)
        if u>0: L.line([(594,y+32),(607,y+44),(628,y+16)],fill=col(INK,u),w=6)
    pg=sum(eo((t-tt)/0.5) for tt in times)/4
    L.rr((580,760,1340,776),8,fill=col((40,44,60),1)); 
    if pg>0: L.rr((580,760,580+int(760*pg),776),8,fill=col(ORG,1),glow=ORG,ga=0.6)
    out=L.apply(f)
    for i in range(4):
        m=_rm[i]; y=ys[i]-4; x0=680+ (1340-680) - 520 + 0
        out_=out[y:y+70,1340-520:1340]
        a=0.25+0.75*eo((t-times[i]+0.15)/0.3)
        out[y:y+70,1340-520:1340]=out_*(1-m[...,None]*a)+np.array(PAPER,np.float32)/255*m[...,None]*a
    return out
SCENES={'L2':scene_L2,'L6':scene_L6,'L7':scene_L7,'L10':scene_L10}
