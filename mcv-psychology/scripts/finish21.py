"""Create the final visual editions of Lesh episodes 8/9.

Usage: python3 mcv-psychology-finish21.py artifacts/ep8 8
The input directory must contain the workflow short.mp4 and metadata.json.
The script keeps the verified Algieba audio and replaces only the generic
workflow graphics with episode-specific motion graphics.
"""
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
from pathlib import Path
import json, math, re, subprocess as sp, sys
import numpy as np

folder=Path(sys.argv[1]); number=int(sys.argv[2])
source=folder/'short.mp4'; episode=json.loads((folder/'metadata.json').read_text())
W,H,FPS=1080,1920,30
INK='#0B1327'; PANEL='#142849'; WHITE='#F5F7FF'; YELLOW='#FFDA5B'
BLUE='#65C3FF'; MINT='#86F0D1'; PURPLE='#AB95FF'; RED='#FF806E'
FONT='/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf'

@lru_cache(None)
def font(size): return ImageFont.truetype(FONT,size)

def duration():
    s=sp.check_output(['ffprobe','-v','error','-show_entries','format=duration',
                       '-of','default=nw=1:nk=1',str(source)],text=True)
    return float(s)

def scene_starts(count):
    cmd=['ffmpeg','-v','error','-i',str(source),'-vf',
         'fps=10,crop=900:300:90:150,scale=180:60,format=gray','-f','rawvideo','-']
    p=sp.Popen(cmd,stdout=sp.PIPE)
    frames=[]
    while True:
        b=p.stdout.read(180*60)
        if len(b)<180*60: break
        frames.append(np.frombuffer(b,np.uint8).astype(np.float32))
    arr=np.array(frames); diff=((arr[1:]-arr[:-1])**2).mean(1)
    picks=[]
    for i in np.argsort(diff)[::-1]:
        t=(i+1)/10
        if t<1.2: continue
        if all(abs(t-x)>1.2 for x in picks): picks.append(t)
        if len(picks)>=count-1: break
    return [0.0]+sorted(picks)

TOTAL=duration(); STARTS=scene_starts(len(episode['scenes'])); EDGES=STARTS+[TOTAL]

def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def rr(d,xy,r,fill,outline=None,width=3): d.rounded_rectangle(xy,r,fill,outline,width)
def circle(d,x,y,r,fill,outline=None,width=3): d.ellipse((x-r,y-r,x+r,y+r),fill,outline,width)
def line(d,pts,fill,width=6): d.line(pts,fill,width,joint='curve')
def textfit(d,xy,s,size,fill=WHITE,maxw=880,anchor='mm'):
    while size>20 and d.textbbox((0,0),s,font=font(size),direction='rtl')[2]>maxw: size-=2
    d.text(xy,s,font=font(size),fill=fill,anchor=anchor,direction='rtl',align='center')

def wrap(d,s,size,maxw=850,maxlines=2):
    words=s.split(); lines=[]; cur=''
    for w in words:
        n=(cur+' '+w).strip()
        if cur and d.textbbox((0,0),n,font=font(size),direction='rtl')[2]>maxw:
            lines.append(cur); cur=w
        else: cur=n
    if cur: lines.append(cur)
    if len(lines)>maxlines:
        lines=lines[:maxlines-1]+[' '.join(lines[maxlines-1:])]
        while d.textbbox((0,0),lines[-1],font=font(size),direction='rtl')[2]>maxw and size>36:size-=2
    return lines,size

def chunks(s):
    out=[]
    for sentence in re.split(r'(?<=[.؟!])\s+|،\s*',s):
        w=sentence.strip().split()
        while len(w)>7: out.append(' '.join(w[:6])); w=w[6:]
        if w: out.append(' '.join(w))
    return out or [s]

def caption_for(scene,q):
    c=chunks(scene['text']); weights=[max(1,len(x.split())) for x in c]
    target=q*sum(weights); n=0
    for i,w in enumerate(weights):
        n+=w
        if target<=n:return c[i]
    return c[-1]

def phone(d,x,y,opened=True):
    rr(d,(x-190,y-340,x+190,y+340),54,'#080D19',BLUE,7)
    rr(d,(x-163,y-292,x+163,y+270),34,'#DCEBFA')
    d.rectangle((x-48,y-326,x+48,y-310),fill='#475671')
    if opened:
        circle(d,x,y-45,82,PURPLE)
        textfit(d,(x,y+92),'التطبيق',53,INK,280)
        for k in range(3): rr(d,(x-120,y+145+k*43,x+120,y+169+k*43),12,'#AAC5DD')
    circle(d,x,y+307,17,'#606C84')

def room(d,show_cup=True,flash=False):
    if flash:
        d.rectangle((115,530,965,1240),fill=WHITE); return
    rr(d,(115,530,965,1240),42,'#E8DCC9',BLUE,6)
    d.rectangle((145,565,935,925),fill='#CBE7F0')
    d.rectangle((145,925,935,1205),fill='#D0A976')
    # table
    rr(d,(290,900,790,1000),24,'#8B593B')
    d.rectangle((340,990,375,1160),fill='#70422D'); d.rectangle((705,990,740,1160),fill='#70422D')
    # book
    rr(d,(390,847,565,910),13,PURPLE); line(d,[(475,848),(475,908)],WHITE,3)
    # plant
    rr(d,(650,820,735,925),18,'#B54C51')
    for dx,dy in [(-48,-80),(0,-105),(48,-75),(-32,-30),(35,-34)]:
        circle(d,692+dx,838+dy,39,MINT)
    if show_cup:
        rr(d,(235,820,335,925),18,YELLOW,INK,5)
        line(d,[(335,845),(382,850),(382,892),(336,900)],INK,8)

def eye(d,x,y,r,open_amt=1):
    h=max(8,int(r*.55*open_amt))
    d.polygon([(x-r,y),(x,y-h),(x+r,y),(x,y+h)],fill=WHITE)
    circle(d,x,y,r*.34,BLUE); circle(d,x,y,r*.15,INK); circle(d,x-r*.1,y-r*.1,r*.05,WHITE)

def visual8(d,i,q,t):
    if i==0:
        eye(d,540,845,245,1)
        circle(d,540,845,340,None,PURPLE,8)
        for a in range(0,360,45):
            rad=math.radians(a+t*14); circle(d,540+math.cos(rad)*345,845+math.sin(rad)*345,8,YELLOW)
    elif i==1:
        local=q*(EDGES[i+1]-EDGES[i])
        flick=local>2.2 and int((local-2.2)/.35)%2==1
        gone=local>2.55
        room(d,not gone,flick)
        textfit(d,(540,1280),'وش تغيّر؟',68,YELLOW)
    elif i==2:
        room(d,False)
        circle(d,285,870,95,None,RED,13)
        line(d,[(216,790),(352,950)],RED,11); line(d,[(350,790),(216,950)],RED,11)
        textfit(d,(540,1280),'الكوب الأصفر',64,YELLOW)
    elif i==3:
        # two scenes separated by a blank
        rr(d,(85,565,500,1140),35,PANEL,BLUE,5); rr(d,(580,565,995,1140),35,PANEL,PURPLE,5)
        for x,cup in [(292,True),(787,False)]:
            d.rectangle((x-150,830,x+150,940),fill='#8B593B')
            rr(d,(x-45,735,x+45,830),15,YELLOW if cup else PANEL)
            circle(d,x+95,760,45,MINT)
        rr(d,(505,555,575,1150),5,WHITE)
        textfit(d,(540,1240),'الومضة تقطع حركة التغيير',49,YELLOW)
    elif i==4:
        for k in range(6):
            x=225+(k%2)*610; y=635+(k//2)*240
            rr(d,(x-185,y-82,x+185,y+82),28,PANEL,[BLUE,PURPLE,YELLOW][k%3],4)
            circle(d,x-80,y,35,YELLOW if k==4 else BLUE)
            rr(d,(x-15,y-42,x+120,y+42),16,'#304B72')
        # spotlight
        d.polygon([(540,520),(340,1240),(740,1240)],fill='#FFDA5B22')
        circle(d,540,535,45,YELLOW)
    elif i==5:
        eye(d,330,860,165,1)
        d.polygon([(490,820),(910,650),(910,1070)],fill='#65C3FF22')
        for k in range(12):
            x=560+(k%4)*95; y=710+(k//4)*150
            circle(d,x,y,18,YELLOW if k in (3,8) else '#385779')
        circle(d,845,1010,70,None,RED,9)
    elif i==6:
        for x,label in [(330,'النظر'),(750,'الذكاء')]:
            rr(d,(x-180,650,x+180,1070),45,PANEL,BLUE,5)
            eye(d,x,805,105,1)
            textfit(d,(x,980),label,56,WHITE,300)
            line(d,[(x-110,1110),(x+110,610)],RED,17)
        textfit(d,(540,1245),'مو اختبار',70,YELLOW)
    else:
        room(d,q>.55)
        # rewind badge
        circle(d,820,610,92,PURPLE)
        d.arc((756,546,884,674),35,320,fill=WHITE,width=15)
        d.polygon([(750,585),(800,584),(770,625)],fill=WHITE)

def elevator(d,door=0):
    rr(d,(150,520,930,1215),38,'#1E3557',BLUE,6)
    gap=150*door
    d.rectangle((205,575,535-gap,1165),fill='#6B7B91')
    d.rectangle((545+gap,575,875,1165),fill='#6B7B91')
    line(d,[(540-gap,580),(540-gap,1162)],'#A9BDD0',5)
    line(d,[(540+gap,580),(540+gap,1162)],'#A9BDD0',5)
    rr(d,(900,700,965,930),18,'#263D5C')
    circle(d,933,765,15,YELLOW); circle(d,933,860,15,RED)

def loop(d,active=0):
    pts=[(540,635),(810,925),(270,925)]
    labels=['إشارة','سلوك','نتيجة']
    colors=[YELLOW,BLUE,MINT]
    for j,(x,y) in enumerate(pts):
        circle(d,x,y,130,PANEL,colors[j],8 if j==active else 4)
        textfit(d,(x,y+12),labels[j],54,colors[j],220)
    for a,b in [(0,1),(1,2),(2,0)]:
        x1,y1=pts[a];x2,y2=pts[b]
        line(d,[(x1,y1),(x2,y2)],PURPLE,13)

def visual9(d,i,q,t):
    if i==0:
        phone(d,540,865,True)
        circle(d,840,610,78,YELLOW)
        textfit(d,(840,625),'؟',82,INK,120)
    elif i==1:
        elevator(d,0)
        phone(d,540,870,True)
        textfit(d,(540,1290),'نفس المكان • نفس الفعل',48,YELLOW)
    elif i==2:
        elevator(d,ease(q))
        phone(d,540,900,True)
        textfit(d,(540,1290),'التطبيق مفتوح',55,YELLOW)
    elif i==3:
        loop(d,min(2,int(q*3)))
        textfit(d,(540,1215),'السياق صار إشارة',55,YELLOW)
    elif i==4:
        loop(d,0)
        for k in range(5):
            circle(d,165+k*185,1220,14,YELLOW if k<4 else BLUE)
        textfit(d,(540,1320),'التكرار يقوّي الرابط',52,WHITE)
    elif i==5:
        phone(d,330,875,True)
        rr(d,(600,690,930,1060),45,PANEL,MINT,6)
        textfit(d,(765,820),'مو تشخيص',58,MINT,290)
        textfit(d,(765,940),'ومو حكم',50,WHITE,290)
    elif i==6:
        elevator(d,0)
        phone(d,540,900,False)
        circle(d,540,900,125,None,YELLOW,8)
        textfit(d,(540,1285),'وش صار قبل الحركة؟',54,YELLOW)
    else:
        for j,(lab,col) in enumerate([('وين كنت؟',BLUE),('وش شفت؟',PURPLE),('وش الإشارة؟',YELLOW)]):
            y=650+j*230
            rr(d,(175,y-75,905,y+75),32,PANEL,col,5)
            textfit(d,(540,y+8),lab,61,col,650)

def make_frame(f):
    t=f/FPS
    bg=Image.new('RGB',(W,H),INK); d=ImageDraw.Draw(bg,'RGBA')
    # moving blue/purple glow and subtle star field
    for k,(col,x0,y0) in enumerate([(BLUE,220,680),(PURPLE,860,960)]):
        x=x0+70*math.sin(t*.37+k); y=y0+90*math.cos(t*.29+k)
        for r in range(560,40,-40):
            alpha=int(2+9*(1-r/560)); circle(d,x,y,r,col+f'{alpha:02x}')
    for k in range(36):
        x=50+(k*271)%980; y=230+(k*613)%1200
        circle(d,x,y,3+(k%3),('#294A72' if k%2 else '#3D365F'))
    i=max(0,min(len(STARTS)-1,sum(t>=s for s in STARTS)-1))
    a,b=EDGES[i],EDGES[i+1]; q=(t-a)/max(.1,b-a)
    scene=episode['scenes'][i]
    # header
    textfit(d,(890,125),'ليش؟',58,YELLOW,240)
    textfit(d,(145,125),'MCV',36,BLUE,190)
    z=int(28*(1-ease((t-a)*3)))
    textfit(d,(540,315+z),scene['headline'],76,WHITE,900)
    (visual8 if number==8 else visual9)(d,i,q,t)
    cap=caption_for(scene,q)
    lines,sz=wrap(d,cap,58,850,2)
    y0=1450-45*(len(lines)-1)
    rr(d,(80,y0-62,1000,y0+72+86*(len(lines)-1)),30,'#142849F2',BLUE,3)
    for j,s in enumerate(lines): textfit(d,(540,y0+j*86),s,sz,YELLOW if j==len(lines)-1 else WHITE,850)
    rr(d,(110,1685,970,1697),6,'#2B4161')
    d.rounded_rectangle((110,1685,110+860*t/TOTAL,1697),6,fill=YELLOW)
    textfit(d,(540,1780),f'{i+1} / {len(STARTS)}',32,'#8EA9C7',220)
    return bg

out=folder/f'MCV-Lesh-{number:02d}.mp4'
cmd=['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}',
     '-r',str(FPS),'-i','-','-i',str(source),'-map','0:v','-map','1:a',
     '-c:v','libx264','-threads','4','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',
     '-c:a','copy','-movflags','+faststart',str(out)]
p=sp.Popen(cmd,stdin=sp.PIPE)
for f in range(round(TOTAL*FPS)): p.stdin.write(make_frame(f).tobytes())
p.stdin.close()
if p.wait()!=0: raise SystemExit('ffmpeg encode failed')
print(json.dumps({'output':str(out),'duration':TOTAL,'starts':STARTS},ensure_ascii=False))
