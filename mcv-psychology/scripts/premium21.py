from PIL import Image,ImageDraw,ImageFont
import json,math,sys,subprocess as sp,numpy as np
from functools import lru_cache
from pathlib import Path
from math import sin,cos,pi
n=int(sys.argv[1])
p=Path(str(n))
ep=json.loads((p/'metadata.json').read_text())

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
bg=Image.fromarray((np.array([8,14,29])+v[:,:,None]*(np.array([21,45,85]) if n==8 else np.array([43,34,71]))).astype('uint8'))
del a,b,v
def actor(x,y,j,talk,smile):
 skin=['#e69966','#ffbc85'][j];hair='#141729'

 box(x,y+209,242,273,68,[F,'#4591c7'][j])
 box(x,y+78,62,91,25,skin)
 y+=int(5*sin(4*t+j))
 for side in (-1,1):dot(x+side*88,y+4,22,skin)
 box(x,y,180,204,78,skin)
 box(x,y-72,192,89,43,hair)
 for k in range(4):dot(x-60+37*k,y-91+12*sin(k*2),38,hair)
 shift=int(-13*lift)
 for a in [-35,35]:
  xx=x+a+shift
  line([xx-14,y-12,xx+14,y-17],hair,8)
  if (t+.48*j)%2.8<.15:line([xx-9,y+6,xx+9,y+6],hair,5)
  else:dot(xx,y+6+9*lift,9,hair)
 if talk:box(x+shift,y+56,35,12+17*(1+sin(t*21)),10,hair)
 elif smile:d.arc((x+shift-26,y+22,x+shift+26,y+64),12,168,hair,6)
 else:line([x-15+shift,y+60,x+16+shift,y+55],hair,6)
import wave
speed=1 if n==8 else 1.09
dur=[51.712,63.915][n-8]
def room(cup):
 box(520,831,834,688,53,'#334f78','#55749a',6)
 box(360,716,350,370,24,'#172e55','#aacbef',15)
 dot(285,612,45,Y);dot(305,596,42,'#172e55')
 for j in range(7):
  x=220+j*47;h=75+(j*89)%116
  box(x,883-h/2,46,h,2,'#0b1932')
  for k in range(2):box(x-7,900-h+k*29,11,15,2,Y if j%2 else B)
 line([360,541,360,892],F,10);line([197,697,522,697],F,10)
 dot(765,650,103,D);dot(765,643,96,F)
 for j in range(12):dot(765+78*cos(j*pi/6),643+78*sin(j*pi/6),5,L)
 line([720,614,765,643,807,595],L,10);dot(765,643,9,R)
 box(520,1108,834,162,38,'#744450');box(520,1056,856,69,26,'#db8d64');line([128,1036,905,1036],'#ffbf8e',6)
 for j in range(3):
  x=481+(j%2)*24;y=1016-j*46
  box(x,y,226,47,13,[B,R,A][j]);box(x+9,y,209,26,9,'#fff2ce')
  line([x+30,y-12,x+30,y+22],L,12)
 for j in range(5):
  x=768+90*sin(j*1.4);y=787+j*28
  line([770,951,x,y],M,7)
  d.ellipse((x-31,y-46,x+31,y+32),[M,'#39bb98'][j%2])
 poly([(697,920),(846,920),(824,1041),(716,1041)],F);box(771,930,165,34,12,B)
 if cup:
  dot(316,982,36,None,Y,16);box(258,982,121,120,25,Y);box(258,926,119,19,9,'#fff1b1');box(258,926,101,10,5,'#683b38');line([216,949,216,1001],F,7)
def phone(x,y,u,on):
 def rect(a,b,w,h,r,c):box(x+a*u,y+b*u,w*u,h*u,r*u,c)
 rect(0,0,152,275,27,'#9fbcdf');rect(0,0,142,264,24,D)
 if on:
  rect(0,0,129,246,19,'#4166c6')
  rect(0,-16,85,89,25,Y)
  poly([(x-11*u,y-38*u),(x+22*u,y-16*u),(x-11*u,y+6*u)],D)
  for j in range(3):dot(x+(j-1)*32*u,y+75*u,9*u,[R,M,A][j])
 rect(0,-110,53,12,6,D);rect(0,111,51,5,2,F)
def liftScene():
 global lift
 opened=ease((t-16.6)*1.7)*(1-ease(t-22))+ease(t-62)
 box(516,839,793,751,57,'#695c97')
 box(507,866,596,671,20,D)
 for j in range(6):line([253+j*100,560,253+j*100,1185],L,4)
 box(505,579,430,15,7,Y)
 for j in [-1,1]:
  w=283-265*opened;x=507+j*(290-w/2)
  box(x,869,w,640,5,'#8da8d0','#c6d9ee')
  line([x,563,x,1176],'#a1bddf',int(w*.35))
 box(507,501,181,72,18,D);poly([(445,513),(461,485),(477,513)],Y);label(530,495,'0'+str(max(1,6-int(t%8))),38,Y)
 box(855,827,71,162,22,L)
 for j in [-1,1]:dot(855,827+j*35,21,Y if j<0 else B)
 box(512,1194,816,30,12,'#a796cf')
 lift=sum(ease((t-a)*2.7)-ease((t-b)*2) for a,b in [(-2,1.4),(3.3,8.7),(11.8,17.9),(19.15,24),(26,46),(48.5,50),(56,65)])
 x=575+100*(1-ease(t-17.6))+35*sin(t*2)*(17<t<18.8)*sin((t-17)*pi/1.8); y=825-48*ease(t-17.6)+40*ease(t-23)
 for j in [-1,1]:box(x+j*59,1135,87,116,24,D)
 actor(x,y,1,6.4<t<8.35,9<t<15)
 line([x-92,y+139,x-135,y+270],'#326498',65)
 px=x-186-35*lift;py=y+259-245*lift
 line([x-135,y+270,px,py+44],'#ffbc85',43)
 dot(px,py+46,49,'#ffbc85');phone(px,py,.82,t<1.2 or 3.85<t<9 or 12.6<t<47 or t>57)
 dot(px+49,py+32+13*sin(t*7),18,'#ffbc85')
 if 4<t<8.5 or 20.8<t<23.6 or 51<t<54:label(x-174,y-123+12*sin(t*5),'؟',137,Y)
def frame(f):
 global t,d
 t=f*speed/fps
 im=bg.copy();d=ImageDraw.Draw(im)
 for k in range(36):star(60+(k*277)%946,240+(k*731)%1060+13*sin(t+k),5+3*sin(t*2+k),'#51668c')
 if n==8:
  room(t<11.53 or (18.69<t<25.33 and (t-18.69)%3<1.4) or (25.33<t<33.62 and (t-25.33)%2<1) or t>33.62)
  if 11.38<t<11.54 or (18.69<t<25.33 and 1.23<(t-18.69)%3<1.41) or (25.33<t<33.62 and .85<(t-25.33)%2<1.01):box(520,831,862,738,43,L)
  if 13.96<t<18.69 or t>47.8:
   dot(265,980,110+9*sin(t*6),None,Y,10);line([265,767,265,844],Y,9);poly([(243,827),(287,827),(265,859)],Y)
  if 33.62<t<41:
   x=526+256*sin(t*1.6);y=806+155*cos(t*1.6)
   line([x+82,y+82,x+156,y+156],Y,32);dot(x,y,121,None,F,13);dot(x,y,105,None,B,4)
  if 41<t<45.7:
   box(520,834,605,371,51,D,B,5);label(520,754,'قوة النظر',68);label(520,897,'الذكاء',68)
   for y in [754,897]:line([336,y+33,711,y-30],R,10)
 else:
  liftScene()
  if 2.68<t<3.86 or 21.39<t<23.65:
   box(515,833,804,754,53,L);phone(514,829,2.26,t>4)
   if t<4:label(514,816,'+ ١ دقيقة',50,Y)
  if 24<t<39:
   box(512,830,840,810,55,'#222344',A,5)
   for j in range(3):
    x=756-241*j; y=629+14*sin(t*3+j)
    box(x,y,189,138,23,F);box(x,y-52,189,40,14,R);label(x,y+10,['الأحد','الاثنين','الثلاثاء'][j],38,D)
   for j in range(2):
    x=671+61*j;box(x,934,58,249,6,B);line([x,835,x,1030],F,6)
   box(703,783,90,36,6,D);poly([(690,793),(703,772),(716,793)],Y)
   phone(303,921,1.14,True)
   for j in range(6):dot(580-31*j,918,7+7*(int(t*6)%6==j),Y)
   label(703,1117,'الانتظار',52);label(303,1117,'فتح التطبيق',49,Y)
 # Gentle camera push, fixed during perceptual test
 zoom=0 if n==8 and 4<t<14 else .045*(1-cos(t*1.32)) if n==9 else .025*(1-cos((t-4 if t<4 else t-14)*1.3))
 if zoom:
  area=im.crop((28,393,1012,1275));u=int(984*zoom/2);v=int(882*zoom/2)
  im.paste(area.crop((u,v,984-u,882-v)).resize((984,882),Image.Resampling.BILINEAR),(28,393))
 label(850,157,'ليش؟',65,Y);label(166,159,'MCV',44,B)
 j=sum(t>=a for a in starts)-1
 label(508,317,heads[j],76,Y,838)
 k=sum(t>=a for a in cuts)-1
 label(507,1416+25*(1-ease((t-cuts[k])*5)),caps[k],72,F,836)
 box(506,1553,762,9,4,L);line([887,1553,887-762*t/dur,1553],B,10);dot(887-762*t/dur,1553,10,Y)
 return im
if n==8:
 starts=[0,5.48,9.62,11.55,13.96,18.69,25.33,33.62,40.95,45.72]
 heads='اختبر انتباهك|احفظ التفاصيل|ركّز الحين|وش تغيّر؟|هنا كان الكوب|بين الصورتين|تجربة الومضة|عمى التغيير|تجربة مبسّطة|من أول مرة؟'.split('|')
 cuts=[0,1.73,4.37,5.48,6.46,7.68,8.59,9.62,10.24,12.86,13.97,15.87,17.56,18.69,20.85,22.45,25.33,29.15,30.73,33.62,34.36,35.81,37.59,40.95,43.11,45.72,47.85,49.94]
 caps='ركّز في هالمشهد|عندك ثانيتين تكتشف التغيير|مستعد؟|طاولة|كوب أصفر|كتاب|ونبتة|ركّز|المشهد بيتبدّل الحين|لاحظت؟|الكوب الأصفر اختفى|إذا ما شفته من أول مرة|أنت مو لحالك|الومضة بين الصورتين|تخفي حركة التغيير|فيصعب على انتباهك يلقطه|صور تبدّلت وبينها ومضة|حتى تغييرات كبيرة|احتاجت انتباه مركّز|يسمّونه|عمى التغيير|عيونك تستقبل المشهد|مو كل التفاصيل بنفس القوة|هذي نسخة مبسّطة|ما تقيس نظرك ولا ذكاءك|ارجع شوف أول لقطة|لاحظت اختفاء الكوب؟|ولا بعد ما قلت لك؟'.split('|')
 fx=[(4.4,590),(11.4,300),(13.99,870),(14.14,1190),(34.4,573),(45.8,810)]
else:
 starts=[0,2.7,6.33,9.15,15.21,19.81,23.69,31.25,39.05,47.14,51.47,54.54,58.8]
 heads='سالم وجوّاله|بعد دقيقة|«ما قررت أفتحه!»|كل يوم|وصل المصعد|نظرة وحدة|المكان صار إشارة|كيف تبدأ العادة؟|وين قرارك؟|اليوم الثاني|وقف لحظة|جرّب تلاحظ|وش إشارتك؟'.split('|')
 cuts=[0,2.71,3.92,6.33,9.15,11.82,15.21,16.36,18.5,19.81,21.41,23.69,25,27.5,31.25,33.1,35.62,39.05,41.9,43.13,47.14,49.81,51.47,54.54,55.6,58.82,60.03,61.25]
 caps='سالم أقفل جوّاله|وبعد دقيقة|لقاه فاتح نفس التطبيق|أنا أصلًا ما قررت أفتحه!|كل ما ينتظر المصعد|يفتح التطبيق نفسه|هالمرّة|فتح باب المصعد بسرعة|دخل سالم|ونزّل عينه|التطبيق كان مفتوح!|مع التكرار|مكان الانتظار نفسه|صار إشارة تسهّل السلوك|أبحاث العادات توضّح|تكرار الاستجابة بسياق متشابه|يربط السلوك بإشارات السياق|مو كل تصرّف خارج سيطرتك|ولا هو تشخيص|هي طريقة نفهم بداية السلوك|قبل ما يفتح الجوّال|وقف وسأل نفسه|وش صار قبل الحركة مباشرة؟|المرّة الجاية|راقب اللي سبق فتح التطبيق|وين كنت؟|وش شفت؟|وش الإشارة اللي بدأت العادة؟'.split('|')
 fx=[(1.23,333),(3.95,852),(16.56,987),(16.83,740),(21.41,852),(24.2,520),(31.25,651),(47.15,987),(47.4,740),(51.5,470)]
assert len(cuts)==len(caps)
if len(sys.argv)>2:
 sheet=Image.new('RGB',(864,1152))
 for k,s in enumerate(map(float,sys.argv[2:])):sheet.paste(frame(round(s*fps/speed)).resize((216,384)),(216*(k%4),384*(k//4)))
 sheet.save(f'{n}.jpg',quality=92);quit()
snd=np.zeros(int(48000*dur/speed))
for sec,hz in fx:
 a=int(sec*48000/speed);x=np.arange(19200)/48000
 snd[a:a+len(x)]+=.058*np.sin(2*pi*hz*x)*np.exp(-12*x)*np.minimum(1,x*170)
with wave.open(f'{n}/fx.wav','wb') as w:
 w.setparams((1,2,48000,0,'NONE',''));w.writeframes((snd*32767).astype('<i2').tobytes())
proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',str(source),'-i',f'{n}/fx.wav','-filter_complex',f'[1:a]atempo={speed},aresample=48000[a];[a][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.94:level=0:latency=1[out]','-map','0:v','-map','[out]','-c:v','libx264','-threads','4','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'Lesh-0{n}-Final.mp4'],stdin=sp.PIPE)
for f in range(round(dur*fps/speed)):proc.stdin.write(frame(f).tobytes())
proc.stdin.close();sys.exit(proc.wait())
