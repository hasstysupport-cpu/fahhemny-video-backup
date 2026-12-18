import React from 'react';
import {AbsoluteFill, spring, useCurrentFrame} from 'remotion';
import type {Timed} from './Story';
import {Campus} from './Campus';

type Card={word:string;ink:string;ms:number;color:string};
type Stage=Timed & {holdAt?:number;holdFrames?:number;cards?:Card[];answers?:string[][]};
const black='#10111B',ivory='#F9F3E8',lemon='#FFE247',royal='#2448DB',sky='#539BFF';
const palette:Record<string,string>={'أزرق':sky,'أخضر':'#3DE08B','أصفر':lemon,'أحمر':'#FF5353'};
const nums='١٢٣٤٥٦';
const pulse=(f:number)=>Math.sin(f*.083);
const pop=(f:number)=>spring({frame:Math.max(0,f),fps:30,config:{stiffness:177,damping:18}});
const box=(y:number,h:number):React.CSSProperties=>({position:'absolute',top:y,height:h,left:70,width:890,textAlign:'center',display:'flex',alignItems:'center',justifyContent:'center'});
const Timer:React.FC<{left:number}>=({left})=><div style={{...box(1240,24)}}>
 <div style={{width:566,height:14,borderRadius:10,background:'#464856',overflow:'hidden'}}><div style={{width:Math.max(0,left)*100+'%',height:'100%',background:ivory,borderRadius:10}}/></div>
</div>;
const Intro:React.FC<{f:number;c:number;round:number}>=({f,c,round})=>{
 const angle=f*.38;
 return <svg viewBox="0 0 900 800" style={{width:900,height:800}}>
  <circle cx="450" cy="400" r="310" fill={black} stroke="#353746" strokeWidth={3}/>
  <g transform={`rotate(${angle} 450 400)`}>
   {Array.from({length:48},(_,i)=><path key={i} transform={`rotate(${i*7.5} 450 400)`} d={i%4?'M450 37v11':'M450 24v24'} stroke={i%4?'#787985':ivory} strokeWidth={5} strokeLinecap="round"/>)}
   {Object.values(palette).map((color,i)=><path key={i} d="M450 116A284 284 0 0 1 734 400" transform={`rotate(${i*90+4} 450 400)`} stroke={color} pathLength="100" strokeDasharray="89 11" strokeWidth={56} fill="none"/>)}
  </g>
  {round===5?<g transform={`translate(450 403) rotate(${-f*2})`} stroke={lemon} strokeWidth="30" strokeLinecap="round" fill="none" strokeLinejoin="round">
    <path d="M-128 -4A129 129 0 1 1 -54 116 M-179 -68L-128 -4L-54 -74"/></g>:
   <g transform={`translate(450 420) scale(${.95+.05*pop(f)+.02*pulse(f)})`}>
    <text textAnchor="middle" direction="rtl" fill={ivory} y={27} fontSize={round===0?134:185}>{round===0?'جاهز؟':round===1?'١':'٢'}</text>
    <path d="M-116 80Q8 65 122 78" fill="none" stroke={lemon} strokeLinecap="round" strokeWidth="15" strokeDasharray="260" strokeDashoffset={260*(1-pop(f))}/>
   </g>}
 </svg>
};
const Answers:React.FC<{rows:string[][]}>=({rows})=><>
 <div style={{...box(350,168),fontSize:105,color:lemon}}>راجع إجاباتك</div>
 {rows.map((row,i)=><div key={i} style={{...box(646+i*332,292),gap:20,direction:'rtl'}}>
 {row.map((word,j)=><div key={j} style={{background:'#202230',borderRadius:44,width:263,padding:'22px 0 34px',display:'flex',flexDirection:'column',alignItems:'center',gap:10}}>
 <div style={{fontSize:46,color:ivory}}>{nums[i*3+j]}</div>
 <div style={{width:69,height:69,borderRadius:'50%',background:palette[word]}}/>
 <div style={{fontSize:61,color:palette[word]}}>{word}</div>
 </div>)}</div>)}
</>;
const Explain:React.FC<{c:number;f:number;index:number}>=({c,f,index})=>{
 const highlight=c>=3;
 return <div style={{display:'flex',flexDirection:'column',alignItems:'center',gap:22}}>
  <div style={{fontSize:53,color:ivory,opacity:index===3&&c===0?0:1}}>{highlight?'لون الخط':'معنى الكلمة'}</div>
  <div style={{height:300,width:695,background:'#1D2030',borderRadius:78,transform:'rotate(-3deg)',display:'grid',placeItems:'center',border:'5px solid '+(highlight?sky:'#434555'),fontSize:189,color:sky}}>أحمر</div>
  <svg width="460" height="120" viewBox="0 0 460 120"><path d="M230 7V39Q230 65 140 65H69V103M230 7V39Q230 65 315 65H391V103" stroke="#6A6B78" strokeWidth="8" fill="none"/>
  <path d={highlight?'M230 7V39Q230 65 140 65H69V103L52 86M69 103L86 86':'M230 7V39Q230 65 315 65H391V103L374 86M391 103L408 86'} stroke={lemon} strokeWidth="8" fill="none" opacity={index===3&&c===0?0:1}/></svg>
  <div style={{display:'flex',direction:'rtl',gap:50,fontSize:73}}>
    {['أحمر','أزرق'].map((v,j)=><div key={j} style={{width:278,background:highlight===!!j?lemon:'#323443',borderRadius:38,color:highlight===!!j?black:ivory,opacity:index===3&&(c===0||j===1&&!highlight)?0:1,transform:`translateY(${pulse(f)*4}px)`}}>{v}</div>)}
  </div>
 </div>
};
export const Challenge:React.FC<{scene:Stage;index:number}>=({scene,index})=>{
 const f=useCurrentFrame(),t=1000*(f+scene.start)/30;
 const c=scene.captions!.reduce((a,s,i)=>s.startMs<=t+1?i:a,0);
 const cue=scene.captions![c],beat=pop((t-cue.startMs)*.03);
 const game=scene.visual==='stroop',hold=f-(scene.holdAt??9999),length=scene.holdFrames??1;
 const light=!game&&[0,2,5].includes(index);
 const foreground=light?black:ivory,accent=light?royal:lemon;
 const base:React.CSSProperties={background:light?ivory:black,fontFamily:'PlexArabic,sans-serif',fontWeight:700,color:foreground,overflow:'hidden'};
 const asking=index===4&&!game&&hold>=0;
 if(game&&hold>=0&&scene.cards){
  const span=length/scene.cards.length,j=Math.min(2,Math.floor(hold/span)),card=scene.cards[j];
  return <AbsoluteFill dir="rtl" lang="ar" style={base}>
    <div style={{...box(302,140),fontSize:61}}>قول لون الخط</div>
    <div style={{...box(501,96),gap:19,direction:'rtl'}}>{Array.from(nums).map((n,k)=><div key={k} style={{borderRadius:50,width:72,height:72,fontSize:43,background:k===j+(index-1)*3?ivory:'#2a2c39',color:k===j+(index-1)*3?black:'#c5c6cd'}}>{n}</div>)}</div>
    <div style={{...box(666,475),fontSize:222,color:card.color}}>{card.word}</div>
    <Timer left={1-(hold-span*j)/span}/>
  </AbsoluteFill>;
 }
 if(game&&hold>=0&&scene.answers)return <AbsoluteFill style={base} lang="ar" dir="rtl"><Answers rows={scene.answers}/></AbsoluteFill>;
 const titles=game?['قول اللون','الجولة الأولى','الحين أسرع!','وش قلت في الأولى؟','تأثير ستروب','كم جبت من ست؟']:['كم واحد لاحظ؟','الكل يطالعني؟',c===4?'أيّ بقعة؟':'بعد المحاضرة','تأثير بقعة الضوء','تذكّر أول لقطة','كانت زرقا!'];
 const words=titles[index];
 return <AbsoluteFill style={base} dir="rtl" lang="ar">
  <div style={{position:'absolute',top:111,left:85,color:light?ivory:black,background:foreground,fontSize:32,padding:'4px 19px',letterSpacing:4,direction:'ltr'}}>MCV • {game?'04':'05'}</div>
  <div style={{position:'absolute',top:83,right:116,fontSize:65,color:accent,transform:'rotate(-6deg)'}}>ليش؟</div>
  <div style={{...box(224,191),fontSize:words.length>15?88:105,color:accent,transform:`rotate(-3deg) translateY(${(1-pop(f))*25}px)`}}>{words}</div>
  <div style={{...box(429,843),transform:`scale(${.96+pop(f)*.04})`}}>
   {game?(index===3||index===4?<Explain f={f} c={c} index={index}/>:<Intro f={f} c={c} round={index}/>):<Campus i={index} f={f} c={c} hold={hold}/>}
  </div>
  {asking?<><Timer left={1-hold/length}/><div style={{...box(1300,192),fontSize:78}}>وش لونها؟</div></>:
  <div style={{...box(1319,208),transform:`rotate(-2deg) translateY(${(1-beat)*13}px)`}}>
  <div style={{maxWidth:780,background:lemon,color:black,fontSize:cue.text.length>23?60:67,lineHeight:1.36,padding:'12px 30px 21px',boxShadow:'-11px 12px 0 '+royal,textWrap:'balance'}}>{cue.text}</div></div>}
  <div style={{...box(1594,12),gap:14}}>{Array.from(nums).map((n,j)=><div key={n} style={{width:j===index?105:45,height:9,background:j===index?accent:foreground,borderRadius:10,opacity:j===index?1:.23}}/>)}</div>
 </AbsoluteFill>
};
