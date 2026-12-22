# Lesh 10 & 11 • 22 December 2026

Final motion pass. Use Node with @napi-rs/canvas, Python with numpy and ffmpeg. Place IBM Plex Sans Arabic Bold as font.ttf. Extract Actions runs 51043921684 and 51043953021 into new0 and new1 respectively (short.mp4 and metadata.json). Save the blocks below as named. For i = 0, 1 run python mix.py i then node render.js i replacing i with its number. Publish only the resulting Lesh-10-Circles.mp4 and Lesh-11-Group.mp4. No new TTS required.

## draw.js

```
const {createCanvas,GlobalFonts}=require('@napi-rs/canvas'),fs=require('fs')
GlobalFonts.registerFromPath('font.ttf','Arab')
const c=createCanvas(1080,1920),g=c.getContext('2d'),K='#111220',W='#fff9ed',Y='#ffdf32',B='#3258ff',S='#7fcaff',R='#ff634a',M='#54e1bf',pi=Math.PI
function box(x,y,w,h,r,col){g.fillStyle=col;g.beginPath();g.roundRect(x-w/2,y-h/2,w,h,r);g.fill()}
function dot(x,y,r,col){g.fillStyle=col;g.beginPath();g.arc(x,y,r,0,pi*2);g.fill()}
function line(x,y,X,Z,w,col){g.strokeStyle=col;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(x,y);g.lineTo(X,Z);g.stroke()}
function txt(str,x,y,s,col,max=870){g.font='bold '+s+'px Arab';g.fillStyle=col;g.textAlign='center';g.direction='rtl';g.fillText(str,x,y+s*.32,max)}
function place(x,y,a,s,cb){g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);cb();g.restore()}
function star(x,y,r,col){place(x,y,0,r,()=>{g.fillStyle=col;g.beginPath();g.moveTo(0,-1);for(let j=0;j<4;j++){g.quadraticCurveTo(0,0,1,0);g.rotate(pi/2)}g.fill()})}
const cl=x=>Math.min(1,Math.max(0,x)),E=x=>cl(x)**2*(3-2*cl(x)),P=x=>1-Math.cos(cl(x)*5)*Math.exp(-cl(x)*6),mix=(a,b,u)=>a+(b-a)*u
module.exports={c,g,fs,K,W,Y,B,S,R,M,pi,box,dot,line,txt,place,star,cl,E,P,mix}

```

## render.js

```
const {c,g,fs,K,W,Y,B,S,R,M,pi,box,dot,line,txt,place,star,cl,E,P,mix}=require('./draw')
const id=+process.argv[2],stage=require(id?'./people':'./circles'),{scenes}=require('./new'+id+'/metadata.json')
const {cuts,cues,speed}=require('./time'+id+'.json'),end=cuts[8],fps=30
const bg=createBackground()
function createBackground(){
 box(540,960,1080,1920,0,K)
 for(let x=0;x<1120;x+=33)for(let y=0;y<1930;y+=33)if(Math.abs(x-510)>350||y<315||y>1580)dot(x,y,2.4,'#323346')
 return g.getImageData(0,0,1080,1920)
}
function frame(t){
 let i=cuts.findLastIndex(v=>v<=t);i=Math.min(i,7)
 let d=t-cuts[i],u=d/(cuts[i+1]-cuts[i]),k=cues.findLastIndex(([v])=>v<=t)
 g.putImageData(bg,0,0)
 place(173,149,-.045,1,()=>{box(0,0,198,63,9,B);txt('MCV  /  '+(id+10),0,-5,31,W)})
 place(856,139,-.10,1,()=>txt('ليش؟',0,0,68,Y))
 place(510,293,-.025, i===0?1:.93+.07*P(d*4),()=>txt(scenes[i].headline,0,0,85,W,865))
 stage(i,u,t)
 let [at,caption]=cues[k]
 place(502,1467,-.035,.94+.06*P((t-at)*5),()=>{
 let size=caption.length>23?48:59;g.font='bold '+size+'px Arab'
 let width=Math.min(858,Math.max(247,g.measureText(caption).width+88))
 box(-11,13,width,127,19,B);box(0,0,width,127,19,Y);txt(caption,0,-10,size,K,width-48)})
 for(let j=0;j<8;j++){let x=160+j*97;box(x,1610,82,10,5,j<i?S:'#3e415b');if(i===j)box(x-41+41*u,1610,Math.max(1,82*u),10,5,Y)}
 for(let j of (id?[1,2,4,5,7]:[2,5,7])){
 let a=t-cuts[j]
 if(Math.abs(a)<.21){
 let p=(a+.21)/.42
 if(j%2){place(530,920,-.27,1,()=>{for(let z=0;z<3;z++)box(-1700+3800*p-z*230,0,510,2600,0,[B,W,Y][z])})}
 else{let r=1300*(1-Math.abs(2*p-1));dot(520,910,r,B);dot(520,910,r*.76,Y);dot(520,910,r*.39,W)}
 }
 }
}
if(process.argv[3]){for(const t of process.argv.slice(3)){frame(+t);fs.writeFileSync('p'+id+'-'+t+'.jpg',c.toBuffer('image/jpeg',87))}}
else{const {spawn}=require('child_process'),proc=spawn('ffmpeg',['-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30','-i','-','-i','sound22-'+id+'.wav','-c:v','libx264','-threads','4','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','Lesh-'+(10+id)+(id?'-Group':'-Circles')+'.mp4'],{stdio:['pipe','inherit','inherit']})
let n=0;function go(){while(n<Math.ceil(end/speed*fps)){frame(n++/fps*speed);if(!proc.stdin.write(Buffer.from(c.data())))return proc.stdin.once('drain',go)}proc.stdin.end()}go()}

```

## circles.js

```
const {c,g,fs,K,W,Y,B,S,R,M,pi,box,dot,line,txt,place,star,cl,E,P,mix}=require('./draw')
module.exports=(i,u,t)=>{
 const centers=[635,1115],x=505
 let amount=i===0?1:i===1?1-E((u-.55)*3):i===2?0:i===3?E((u-.15)*5):1
 let flip=i<3?0:i===3?E((u-.43)*2.6):i===4?1:i===5?.5+.5*Math.cos(u*2*pi):i===6?.5+.5*Math.cos(u*3*pi):0
 let match=i===2?E((u-.26)*2.35):i===3?1-E(u*4):0
 for(let j=0;j<2;j++){
 let r=mix(23,69,j?1-flip:flip),d=mix(100,159,j?1-flip:flip),y=centers[j]
 for(let n=0;n<6;n++){
 let angle=pi*n/3+(i===3?flip*pi/3:0)
 let cx=x+Math.cos(angle)*d,cy=y+Math.sin(angle)*d
 if(amount>.001){dot(cx,cy+4,r*amount,'#142493');dot(cx,cy,r*amount,'#537bff')}
 }
 if(!match)txt(j?'٢':'١',839,y,52,S)
 }
 if(i===2){line(x,635,x,1115,3,'#ffffff44');if(match>.98){dot(x,875,73+16*Math.sin(t*5),M);txt('نفس المقاس',x,1100,78,M)}}
 for(let j=1;j>=0;j--){
 let y=mix(centers[j],875,match)
 dot(x,y,54,Y)
 if(i===6||i===2&&u<.28){
 let a=i===6?E(u*7):1
 for(let m of [-1,1])line(x+m*55,y-98*a,x+m*55,y+98*a,5,W)
 line(x-52,y,x+52,y,4,K)
 }
 }
 if(i===1&&u<.55||i===4&&u<.68){
 let q=cl(u/(i===1?.55:.68));box(505,875,280,72,36,'#232943');box(390+115*(1-q),875,Math.max(1,230*(1-q)),12,6,Y)
 }
 if(i===5||i===7){star(200,550,27+6*Math.sin(t*5),Y);star(795,1230,24,W)}
}

```

## people.js

```
const {c,g,fs,K,W,Y,B,S,R,M,pi,box,dot,line,txt,place,star,cl,E,P,mix}=require('./draw')
function person(x,y,scale,n,mood,t,look,arm){
 const skin=['#ffb582','#bf7253','#f09a62','#935344'][n],shirt=[B,M,R,Y][n]
 place(x,y,0,scale,()=>{
 box(0,110,264,151,64,K);box(0,110,250,137,60,shirt)
 box(0,164,249,31,2,shirt)
 box(0,51,67,74,29,K);box(0,51,52,60,25,skin)
 line(-40,139,-40,169,7,K);line(-40,138,29,138,7,K)
 place(0,4*Math.sin(t*3+n),mood===1?-.1:.04*Math.sin(t*3),1,()=>{
 for(let x of [-94,94]){dot(x,-25,26,K);dot(x,-25,18,skin)}
 box(0,-46,199,211,79,K);box(0,-46,184,197,73,skin)
 if(n===2){box(0,-132,225,72,31,K);box(0,-132,213,60,30,R);box(41,-105,189,21,10,K)}
 else{for(let k=0;k<5;k++)dot(-74+k*36,-119+Math.cos(k*1.4+n)*11,34+n*2,K);box(-86,-86,27,83,13,K)}
 for(let a of [-1,1]){
 let xx=a*41
 line(xx-17,-77-a*mood*8,xx+17,-77+a*mood*8,9,K)
 if((t+n*.3)%3.8<.12)line(xx-13,-40,xx+13,-40,6,K)
 else{dot(xx,-41,20,W);dot(xx+look*9,-40,10,K);dot(xx+look*9+3,-44,3,W)}
 }
 line(-3,-35,-9,-15,5,'#773829');line(-9,-15,3,-15,5,'#773829')
 if(mood===2)dot(0,14,10+5*Math.sin(26*t),K)
 else{g.beginPath();g.moveTo(-24,12);g.quadraticCurveTo(0,mood? -1:37,24,12);g.strokeStyle=K;g.lineWidth=7;g.stroke()}
 if(mood===1){line(109,-93,132,-119,8,R);line(118,-74,152,-78,8,R)}
 })
 if(arm){let yy=130-150*arm;line(97,146,152,yy,54,K);line(97,146,152,yy,40,skin);dot(152,yy,30,K);dot(152,yy,23,skin);line(157,yy,157,yy-41,18,skin)}
 })
}
module.exports=(i,u,t)=>{
 const q=i===1||i===4; if(i!==1)box(505,1150,848,420,63,'#424776')
 let shift=i===4?E((u-.07)*2.5):0
 const top=434,step=120
 box(505,677,823,531,54,'#050613');box(505,662,823,531,54,'#252945')
 for(let j=0;j<3;j++){
 let y=top+145+j*step
 let chosen=i===3||i===2&&u>.48
 let col=i===4&&shift===1&&j===2?M:chosen&&j===1?R:W
 box(810,y,78,78,22,col);txt(['أ','ب','ج'][j],810,y-6,46,K)
 line(240,y,240+[310,468,380][j],y,20,col)
 }
 let y=mix(top+33,top+145+step*2-30,shift)
 line(240,y,620,y,20,Y)
 if(i===4&&shift===1)for(let x of [240,620])line(x,y-24,x,y+55,4,M)
 if(q){txt(i===1?'أ   •   ب   •   ج':'',510,1095,88,Y)
 if(i===1){box(505,1212,560,13,6,'#464968');box(225+280*(1-u),1212,Math.max(1,560*(1-u)),13,6,M)}
 else person(505,1192,.85,0,0,t,0,1)
 return}
 let group=[2,5,6].includes(i)
 if(group){
 for(let j=0;j<4;j++){
 let x=191+j*207,active=i===2?[0,.04,.31,0][j]<u:j/7<u
 person(x,1216,.63,j,j===0?1:active?2:0,t,j?-.7:1,active&&j?.85:0)
 if(active||j===0){let label=j===0?'؟':i===6&&j===3?'ج':'ب';box(x,1012,125,89,36,label==='ب'?R:label==='ج'?M:Y);txt(label,x,1002,54,K)}
 }
 }else{
 let spoken=i===0?u>.84:i===3?u>.81:false
 person(428,1171,1,0,spoken&&i===3?2:spoken||i===3?1:0,t,Math.sin(4*t),i===7?E(u*4):0)
 if(i===0)person(797,1201,.75,1,spoken?2:0,t,-1,spoken?1:0)
 place(spoken&&i===0?709:226,1030,-.09,P(u*6),()=>{box(0,0,158,115,44,spoken?R:Y);txt(spoken?'ب':i===3?'…':i===7?'؟':'ج',0,-10,70,K)})
 }
}

```

## mix.py

```
import numpy as np,sys,subprocess,json,wave
i=int(sys.argv[1])
cfg=json.load(open(f'time{i}.json'))
s=cfg['speed']
rate=48000
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f'new{i}/short.mp4','-af',f'atempo={s},highpass=f=65','-ar','48000','-ac','1','-f','f32le','-']),dtype='<f4').astype(float)
n=round(cfg['cuts'][-1]*rate/s)
x=np.pad(x,(0,max(0,n-len(x))))[:n]
x*=.76/max(abs(x))
rng=np.random.default_rng(12)
def fx(at,f,d,v,noise=False):
 a=int(at*rate/s);t=np.arange(int(d*rate))/rate
 w=np.sin(np.pi*t/d)**2
 z=np.sin(2*np.pi*f*t*(1-.24*t/d))
 if noise:z=np.convolve(rng.normal(size=len(t)),np.ones(25)/5,'same')*.5
 x[a:a+len(t)]+=z*w*v
for j,t in enumerate(cfg['cuts'][1:8],1):
 fx(t-.16,200,.26,.044,True)
 fx(t+.04,490 if j%2 else 660,.09,.055)
for t,f in cfg['pops']:fx(t,f,.113,.069)
with wave.open(f'sound22-{i}.wav','wb') as w:
 w.setparams((1,2,rate,0,'NONE','not compressed'));w.writeframes((x.clip(-.98,.98)*32767).astype('<i2').tobytes())

```

## time0.json

```
{
 "cuts": [
  0,
  4.06,
  10.25,
  16,
  22,
  26.2,
  34,
  40.9,
  45.8
 ],
 "cues": [
  [
   0,
   "أي دائرة صفرا أكبر؟"
  ],
  [
   1.95,
   "اللي فوق؟"
  ],
  [
   2.9,
   "ولا اللي تحت؟"
  ],
  [
   4.06,
   "ثبّت اختيارك"
  ],
  [
   5.55,
   "واحد"
  ],
  [
   6.55,
   "اثنين"
  ],
  [
   7.8,
   "الحين خلّنا نشيل"
  ],
  [
   8.95,
   "الدواير الزرقا"
  ],
  [
   10.25,
   "شوف وش يصير"
  ],
  [
   11.3,
   "لو حرّكنا الصفرا اللي فوق"
  ],
  [
   12.65,
   "وحطّيناها على الثانية"
  ],
  [
   14.34,
   "انطبقوا بالضبط!"
  ],
  [
   16,
   "طيب، نرجعهم مكانهم"
  ],
  [
   18.15,
   "هالمرّة بنبدّل مكان"
  ],
  [
   19.5,
   "الدواير الزرقا بس"
  ],
  [
   21,
   "ركّز"
  ],
  [
   22,
   "الحين"
  ],
  [
   23,
   "أي وحدة تحسّها أكبر؟"
  ],
  [
   24.96,
   "تغيّر جوابك؟"
  ],
  [
   26.2,
   "هذي خدعة بصرية"
  ],
  [
   27.65,
   "يسمّونها خداع إبنغهاوس"
  ],
  [
   29.84,
   "الأشياء اللي حول الدائرة"
  ],
  [
   31.4,
   "ممكن تغيّر إحساسك بحجمها"
  ],
  [
   34,
   "راقب الخطّين"
  ],
  [
   35,
   "على أطراف الدائرتين"
  ],
  [
   36.5,
   "حتى والدواير الزرقا تتغيّر"
  ],
  [
   38.35,
   "المسافة بين الخطّين ثابتة"
  ],
  [
   40.9,
   "ارجع لأول لقطة"
  ],
  [
   42.4,
   "وجرّبها مع خويّك"
  ],
  [
   43.93,
   "بس لا تقول له وش اخترت!"
  ]
 ],
 "pops": [
  [
   5.65,
   680
  ],
  [
   6.66,
   810
  ],
  [
   14.45,
   950
  ],
  [
   19,
   520
  ],
  [
   21,
   730
  ]
 ],
 "speed": 1.11
}

```

## time1.json

```
{
 "cuts": [
  0,
  5.65,
  10.78,
  17.2,
  21.34,
  26.64,
  33.73,
  40.8,
  46.6
 ],
 "cues": [
  [
   0,
   "راشد كان متأكّد"
  ],
  [
   1.3,
   "إن الجواب جيم"
  ],
  [
   2.85,
   "لين سمع أول واحد يقول"
  ],
  [
   4.65,
   "باء!"
  ],
  [
   5.65,
   "شوف الخط الأصفر"
  ],
  [
   7.4,
   "أي خط أبيض نفس طوله؟"
  ],
  [
   9.35,
   "اختار في بالك"
  ],
  [
   10.78,
   "الثاني قال باء"
  ],
  [
   12.22,
   "والثالث بعد قال باء"
  ],
  [
   14.17,
   "راشد طالع فيهم"
  ],
  [
   15.7,
   "ورجع يطالع الخطوط"
  ],
  [
   17.2,
   "يوم جاء دوره"
  ],
  [
   18.7,
   "تردّد شوي"
  ],
  [
   19.9,
   "وقال"
  ],
  [
   20.55,
   "باء"
  ],
  [
   21.34,
   "بس خلّنا ننزّل"
  ],
  [
   22.46,
   "الخط الأصفر جنب جيم"
  ],
  [
   24,
   "شفت؟"
  ],
  [
   24.86,
   "راشد كان صح من البداية!"
  ],
  [
   26.64,
   "في تجارب آش"
  ],
  [
   28.17,
   "ناس متّفقين مع الباحث"
  ],
  [
   30.1,
   "تعمّدوا يعطون"
  ],
  [
   31.3,
   "نفس الجواب الغلط"
  ],
  [
   32.57,
   "قبل المشارك"
  ],
  [
   33.73,
   "بعض المشاركين"
  ],
  [
   34.95,
   "سايروا المجموعة"
  ],
  [
   36.02,
   "في بعض المحاولات"
  ],
  [
   37.35,
   "حتى والسؤال بسيط"
  ],
  [
   38.86,
   "وناس تمسّكوا بإجابتهم"
  ],
  [
   40.8,
   "تخيّل لو راشد جاوب أول واحد"
  ],
  [
   43,
   "قبل ما يسمعهم"
  ],
  [
   44.35,
   "تتوقّع كان بيقول إيش؟"
  ]
 ],
 "pops": [
  [
   4.8,
   430
  ],
  [
   11.45,
   440
  ],
  [
   13.4,
   440
  ],
  [
   20.55,
   390
  ],
  [
   23.93,
   830
  ],
  [
   24.2,
   950
  ]
 ],
 "speed": 1.11
}

```
