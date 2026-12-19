"""Lesh 06/07. Run with Python + Pillow (RAQM), NumPy and FFmpeg, from a folder
containing font.ttf (IBM Plex Sans Arabic Bold), and 6/ and 7/
with each original workflow's short.mp4 and metadata.json. python finish20.py 6"""
from PIL import Image,ImageDraw,ImageFont
import json,math,sys,subprocess as sp,numpy as np
from functools import lru_cache
from pathlib import Path
from math import sin,cos,pi
n=int(sys.argv[1])
p=Path(str(n))
ep=json.loads((p/'metadata.json').read_text())
meta={"6":{"duration":63.13333,"starts":[0,8,18.48,25.2,34.3,42.55,48.72,56.5],"words":[8,9.34,10.62,11.97,13.29,14.45,15.72,16.91],"cues":[[[3.96,7],[5.12,9]],[],[[21,5],[22.66,9]],[[27.19,4],[29.11,6],[30.78,9],[32.44,12]],[[36.56,4],[38.86,7],[39.98,9]],[[44.3,4],[46.4,9]],[[51,6],[52.68,10],[54.2,12]],[[57.9,2],[59.38,6],[61.3,8]]]},"7":{"duration":54.03333,"starts":[0,6,12.44,19.26,26.72,32.37,39.63,48.66],"cues":[[[1.54,4],[3.18,7]],[[7.36,3],[9.32,8],[10.96,12]],[[13.86,3],[15.28,6],[16.78,8],[17.95,12]],[[21.38,4],[22.4,6],[23.5,8]],[[27.81,2],[30.57,7]],[[33.79,3],[35.02,7],[36.77,11]],[[41.19,4],[43.05,9],[44.91,14]],[[49.99,4],[51.85,7]]]}}[str(n)]
source=p/'short.mp4'
fps=30
W,H=1080,1920
Y='#ffda5b'; B='#65c3ff'; A='#ab95ff'; F='#f5f7ff'; D='#0b1327'; L='#223959'; M='#86f0d1'; R='#ff806e'
@lru_cache(None)
def font(sz):return ImageFont.truetype('font.ttf',sz)
def label(x,y,s,sz,c=F,w=870):
 while font(sz).getlength(s)>w:sz-=2
 d.text((x,y),s,fill=c,font=font(sz),anchor='mm',direction='rtl')
def box(x,y,w,h,r,c,b=None,k=3):d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),r,c,b,k)
def dot(x,y,r,c,b=None,k=3):d.ellipse((x-r,y-r,x+r,y+r),c,b,k)
def line(x,c,w=6):d.line(x,c,w,joint='curve')
def poly(x,c):d.polygon(x,c)
def ease(x):return 1-(1-min(1,max(0,x)))**3
def star(x,y,r,c):
 poly([(x+cos(j*pi/4)*r*(.28 if j%2 else 1),y+sin(j*pi/4)*r*(.28 if j%2 else 1)) for j in range(8)],c)
a,b=np.mgrid[:H,:W];v=np.exp(-((a-810)/670)**2-((b-500)/610)**2)
bg=Image.fromarray((np.array([8,14,29])+v[:,:,None]*(np.array([21,45,85]) if n==6 else np.array([43,34,71]))).astype('uint8'))
del a,b,v
words='سرير مخدّة لحاف حلم ليل راحة تثاؤب نعاس'.split()
def moon(x,y):
 dot(x,y,112,Y);dot(x+47,y-39,98,'#1d365b')
 for i in range(5):star(x+55+i*19,y-15-50*sin(1.6*i+t),10+5*sin(t*3+i),F)
def memory(i,q,z):
 x=510;y=844+z
 for a in range(3):
  r=245+a*66
  dot(x,y,r,None,'#294668',3)
  u=t*.38*(-1)**a+a*2
  dot(x+cos(u)*r,y+sin(u)*r,8,[B,M,Y][a])
 if i==0:
  for k in range(8):
   a=pi*k/4-.5+t*.13
   xx=x+318*cos(a);yy=y+322*sin(a)
   box(xx,yy,112,138,20,L,B if k!=int(t*3)%8 else Y,4)
   label(xx,yy,'؟',69,Y if k==int(t*3)%8 else B)
  label(x,y-18,'٨',218,Y)
  label(x,y+114,'كلمات',55)
 elif i==1:
  j=max(0,sum(t>=s for s in meta['words'])-1)
  box(x,y,585,401,55,'#112440',B,5)
  label(x,y-126,str(j+1)+' من 8',43,B)
  label(x,y+5,words[j],124,Y)
  for k in range(8):dot(x+(k-3.5)*48,y+132,13,Y if k<=j else L)
 elif i==2:
  for j,s in enumerate(['أول كلمة','آخر كلمة']):
   xx=690-j*360
   box(xx,y,306,393,45,'#152846',B if not j else Y,5)
   label(xx,y-98,s,51);label(xx,y+43,'؟',136,B if not j else Y)
 elif i==3:
  label(x,y-90,'نوم',171,Y)
  for j,s in enumerate(['إي','لا']):
   box(685-350*j,y+134,297,121,60,L,B)
   label(685-350*j,y+128,s,58)
 elif i in (4,7):
  for j,s in enumerate(words):
   xx=695-j%2*370;yy=y-275+j//2*144
   box(xx,yy,330,115,26,'#122643',Y if j in (0,7) else '#395575')
   label(xx,yy-4,s,55,Y if j in (0,7) else F)
  if t>=39.94:
   label(x,y+310,'نوم',83,R);line([x-102,y+340,x+102,y+291],R,9)
 else:
  for j,s in enumerate(words):
   a=pi*j/4+t*.08
   xx=x+330*cos(a);yy=y+337*sin(a)
   line([xx,yy,x,y],'#3d6080',4)
   box(xx,yy,202,101,38,'#142943',B,3);label(xx,yy-3,s,45)
  dot(x,y,168,'#1d365b',Y,5)
  if i==5:moon(x-10,y+10)
  else:label(x,y-7,'نوم',101,Y)

def frame(f):
 global d,t
 t=f/fps
 im=bg.copy();d=ImageDraw.Draw(im)
 for k in range(28):
  star(61+((k*277)%946),210+((k*731)%1050)+12*sin(t*2+k),5+4*sin(t*2+k),['#36567c','#688db6','#435376'][k%3])
 label(863,145,'ليش؟',58,Y)
 label(158,145,'MCV',40,B)
 edges=meta['starts']+[meta['duration']]
 i=max(0,min(7,sum(t>=s for s in edges)-1))
 a=edges[i];q=min(1,(t-a)/(edges[i+1]-a))
 z=round(53*(1-ease((t-a)*4)))
 sc=ep['scenes'][i]
 label(510,310+z,'بعد نص ساعة…' if n==7 and i==1 else sc['headline'],78,F,830)
 (memory if n==6 else cinema)(i,q,z)
 cues=meta['cues'][i]
 parts=sc['text'].split()
 starts=[0]+[c[1] for c in cues]+[len(parts)]
 m=sum(t>=c[0] for c in cues)
 cap=' '.join(parts[starts[m]:starts[m+1]])
 if i!=1 or n!=6:
  strings=[cap]
  if font(60).getlength(cap)>810:
   cut=min(range(1,len(cap.split())),key=lambda j:abs(len(' '.join(cap.split()[:j]))-len(cap)/2))
   strings=[' '.join(cap.split()[:cut]),' '.join(cap.split()[cut:])]
  for j,s in enumerate(strings):label(507,1440+87*(j-(len(strings)-1)/2),s,62,F if not j else Y,815)
 else:label(510,1440,'ركّز معي',55,B)
 box(510,1614,802,9,4,L)
 line([110,1614,110+800*t/meta['duration'],1614],Y,8)
 return im
def ticket(x,y):
 box(x,y,690,285,33,Y)
 for s in [-1,1]:dot(x+s*345,y,27,'#262548')
 for j in range(10):line([x-152,y-125+j*26,x-152,y-112+j*26],D,4)
 for j in range(21):
  xx=x-293+j*6
  line([xx,y-76,xx,y+79],D,2+j%4)
 label(x+82,y-61,'سينما',55,D)
 label(x+82,y+41,'٥٠ ريال',94,D)
 star(x+235,y-63,25,D)
def clock(x,y,r):
 dot(x,y,r+10,'#162240',B,8)
 for j in range(12):
  a=j*pi/6
  line([x+(r-30)*cos(a),y+(r-30)*sin(a),x+(r-11)*cos(a),y+(r-11)*sin(a)],B,5)
 for a,l in [(t*1.8,r*.77),(t*.15,r*.44)]:line([x,y,x+sin(a)*l,y-cos(a)*l],Y,11)
 dot(x,y,14,F)
def actor(x,y,j,talk,smile):
 skin=['#e69966','#ffbc85'][j];hair='#141729'
 box(x,y+150,303,512,90,'#602846','#a64863',8)
 box(x,y+209,242,273,68,[F,'#4591c7'][j])
 box(x,y+78,62,91,25,skin)
 y+=int(5*sin(4*t+j))
 for side in (-1,1):dot(x+side*88,y+4,22,skin)
 box(x,y,180,204,78,skin)
 box(x,y-72,192,89,43,hair)
 for k in range(4):dot(x-60+37*k,y-91+12*sin(k*2),38,hair)
 shift=12 if j==0 else -12
 for a in [-35,35]:
  xx=x+a+shift
  line([xx-14,y-12,xx+14,y-17],hair,8)
  if (t+.48*j)%2.8<.15:line([xx-9,y+6,xx+9,y+6],hair,5)
  else:dot(xx,y+8,8,hair)
 if talk:box(x+shift,y+56,35,12+17*(1+sin(t*21)),10,hair)
 elif smile:d.arc((x+shift-26,y+22,x+shift+26,y+64),12,168,hair,6)
 else:line([x-15+shift,y+60,x+16+shift,y+55],hair,6)
def cinema(i,q,z):
 x=510;y=850+z
 for j in range(2):
  xx=236+j*548
  poly([(xx,y-412),(x-425,y+236),(x+425,y+236)],['#292949','#303259'][j])
  dot(xx,y-412,11,Y)
 if i in (0,3,5,6):
  clock(x,y-151,183)
  yy=y+150+12*sin(t*3)
  ticket(x,yy)
  if i in (5,6):
   line([x-303,yy+112,x-303+583*ease(q*3),yy+112-220*ease(q*3)],R,19)
   label(x,y+368,'الساعة لسه بيدك' if i==5 else 'وش باقي لك؟',56,Y)
 else:
  box(x,y-154,845,439,42,'#122440',B,6)
  if i==1:
   poly([(x-97,y-220),(x+97,y-220),(x+73,y-6),(x-73,y-6)],R)
   for j in [-1,0,1]:line([x+55*j,y-220,x+40*j,y-8],F,25)
   for k in range(17):dot(x-84+42*(k%5),y-214-21*(k//5)-abs(sin(t*4+k))*32,26,Y if k%3 else F)
  else:
   label(x,y-232,['','','نطلع نتمشّى؟','','لو كانت ببلاش؟','','','وين نتمشّى؟'][i],76,Y)
   for j in range(5):
    xx=x+124-62*j;yy=y-107+14*sin(j*2+t*5)
    box(xx,yy,25,48,12,B)
  for j in range(2):
   actor(321+j*373,y+74-(int(110*sin(pi*q)**6) if i==2 and j==0 else 0),j,j==(1 if i in (2,4) and q<.57 else 0),i in (1,7))
  for j in range(3):box(175+j*339,y+471,326,208,60,'#422339','#803650',6)
  box(x,y+600,1080,270,0,D)


if len(sys.argv)>2:
 for i,s in enumerate(meta['starts']):frame(round((s+1)*fps)).resize((243,432)).save(str(p/f's{i}.png'))
else:
 cmd=['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',str(source),'-map','0:v','-map','1:a','-c:v','libx264','-threads','4','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',f'MCV-Lesh-0{n}.mp4']
 if n==6:
  cmd[cmd.index('copy'):cmd.index('copy')+1]=['aac','-b:a','192k','-af','atempo=1.08','-vf','setpts=PTS/1.08,fps=30']
 proc=sp.Popen(cmd,stdin=sp.PIPE)
 for f in range(round(meta['duration']*fps)):proc.stdin.write(frame(f).tobytes())
 proc.stdin.close()
 assert proc.wait()==0

