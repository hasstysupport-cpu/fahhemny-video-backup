import React from 'react';
import {AbsoluteFill, spring, useCurrentFrame} from 'remotion';
type Caption={text:string;startMs:number;endMs:number;timestampMs:number|null;confidence:number|null};
export type Timed={headline:string;visual?:string;start:number;frames:number;captions?:Caption[]};
const ink='#10111b',paper='#f8f3e9',gold='#ffe247',blue='#2448db',sky='#87baff';
const cycle=(n:number)=>Math.sin(n*Math.PI*2);
const many=(n:number,draw:(i:number)=>React.ReactNode)=>Array.from({length:n},(_,i)=><React.Fragment key={i}>{draw(i)}</React.Fragment>);
const Star=({x,y,r=1,color=gold}:{x:number;y:number;r?:number;color?:string})=><path transform={`translate(${x} ${y}) scale(${r})`} fill={color} d="M0 -40 Q3 -3 32 0 Q3 3 0 40 Q-3 3 -32 0 Q-3 -3 0 -40"/>;
const Note=({x,y,a=0,s=1,color=gold}:{x:number;y:number;a?:number;s?:number;color?:string})=><g transform={`translate(${x} ${y}) rotate(${a}) scale(${s})`} fill={color}>
 <ellipse rx="31" ry="21" transform="rotate(-20)"/><ellipse cx="91" cy="-18" rx="31" ry="21" transform="rotate(-20 91 -18)"/>
 <path d="M16 0 V-112 L119 -135 V-18 H105 V-100 L30 -84 V0Z"/>
</g>;
const Disc=({f,r,x,y}:{f:number;r:number;x:number;y:number})=><g transform={`translate(${x} ${y}) scale(${r/250}) rotate(${f*1.8})`}>
 <circle r="250" fill={ink} stroke={paper} strokeWidth="5"/>
 {many(22,i=><circle r={98+i*6.8} stroke={i%5===0?'#72747f':'#39394a'} fill="none" strokeWidth="2"/>)}
 <path d="M0 -240 A240 240 0 0 1 100 -218 L40 -93 L0 -101Z M0 240 A240 240 0 0 1 -100 218 L-40 93 L0 101Z" fill={paper} opacity=".24"/>
 <circle r="92" fill={gold}/><path d="M-92 0A92 92 0 0 1 92 0" fill={blue}/><circle r="17" fill={paper} stroke={ink} strokeWidth={7}/>
</g>;
const Wave=({f,x,y,n=21,color=paper}:{f:number;x:number;y:number;n?:number;color?:string})=><g transform={`translate(${x} ${y})`}>{many(n,i=>{
 const h=13+Math.abs(cycle(i/9+f/51)*cycle(i/19-f/84))*115;
 return <rect x={i*21} y={-h/2} rx="7" width="13" height={h} fill={i%5===0?gold:color}/>;
})}</g>;
const Music=({k,f,c}:{k:string;f:number;c:number})=>{
 const bob=cycle(f/95)*10;
 if(k==='vinyl')return <>
  <circle cx="440" cy="360" r="302" fill={blue}/>
  <Disc f={c===3?133:f} r={252} x={409} y={361}/>
  <g transform={`rotate(${c>=3?-12:0} 676 143)`} stroke={paper} fill={ink} strokeWidth="18" strokeLinejoin="round"><path d="M676 143V348L567 473" fill="none"/><circle cx="676" cy="143" r="36"/><path d="M600 426l31 29-58 67-32-29Z" fill={gold} stroke={ink} strokeWidth={8}/></g>
  {c===3?<g stroke={gold} strokeWidth={19}><path d="M342 288l142 142m0-142L342 430"/></g>:<><Note x={126} y={222+bob} s={.98} a={-13}/><Note x={689} y={603-bob} a={18} s={.78}/></>}
  {c===2&&<g transform="translate(230 503)" stroke={ink} strokeWidth="13"><circle r="110" fill={paper}/><path d="M0 -80V0L55 25" transform={`rotate(${f*4})`} fill="none"/></g>}
 </>;
 if(k==='recall'||k==='loop')return <>
  <circle cx="423" cy="344" r="300" fill={k==='loop'?blue:gold}/>
  <path fill={ink} stroke={paper} strokeWidth="6" d="M222 647L260 516C70 249 316 34 517 125Q652 175 645 307L701 392Q708 418 646 417L631 514Q627 555 549 544L521 645Z"/>
  <path d="M556 326q24 -22 45 0M588 462q18 8 44 -6M311 380c-47-52-86 24-8 57" fill="none" stroke={paper} strokeWidth="11" strokeLinecap="round"/>
  <Disc f={f} x={412} y={288} r={143}/>
  {k==='loop'?<g transform={`rotate(${f*1.25} 412 288)`} fill="none" stroke={gold} strokeWidth="15" strokeLinecap="round" strokeLinejoin="round">
   <path d="M242 281A170 170 0 0 1 550 188L557 146M550 188L506 184 M582 295A170 170 0 0 1 274 388L267 430M274 388L318 392"/>
  </g>:<g stroke={blue} strokeWidth="25" fill="none"><path d="M211 360V309A199 199 0 0 1 609 309"/><rect x="194" y="300" width="91" height="151" rx="44" fill={sky}/></g>}
  <Note x={635+bob} y={193-bob} a={15} s={.76} color={k==='loop'?gold:blue}/><Wave x={306} y={552} f={f} n={10}/>
 </>;
 if(k==='repeat')return <>{many(3,i=><g transform={`translate(${105+39*i} ${103+i*173+bob*(i-1)}) rotate(-5 290 72)`}>
  <rect width="586" height="154" rx="77" fill={i===c%3?blue:ink} stroke={paper} strokeWidth="4"/>
  <Disc f={f+i*20} x={83} y={77} r={62}/><Wave x={181} y={77} f={f+i*15} n={17} color={i===c%3?paper:sky}/>
 </g>)}</>;
 return <g transform={`translate(0 ${bob})`}>
  <circle cx="437" cy="357" r="278" fill={blue}/><path d="M163 387V339A275 275 0 0 1 713 339V387" stroke={paper} fill="none" strokeWidth={34}/>
  {[152,711].map(x=><rect key={x} x={x-57} y={326} width="114" height="206" rx="52" fill={ink} stroke={gold} strokeWidth={16}/>)}
  <Note x={366} y={423} s={1.55} a={cycle(f/80)*10}/><Wave x={288} y={539} n={15} f={f}/>
 </g>;
};
const Person=({x,y,f,other=false,worried=false,laugh=false,scale=1}:{x:number;y:number;f:number;other?:boolean;worried?:boolean;laugh?:boolean;scale?:number})=>{
 const face=other?'#c28e72':'#f0c598',shirt=other?gold:blue;
 return <g transform={`translate(${x} ${y+(laugh?9*cycle(f/13):4*cycle(f/62))}) scale(${other?-scale:scale} ${scale})`} stroke={ink} strokeWidth="8" strokeLinejoin="round" strokeLinecap="round">
  <path d="M-151 208L-143 108Q-127 40 -41 34H42Q124 44 138 110L151 208Z" fill={shirt}/>
  <path d="M-47 20V51Q0 105 47 51V11Z" fill={face}/><path d="M-90 139L-99 205M92 133L99 205" fill="none"/>
  <g transform={`rotate(${worried?-7:laugh?cycle(f/16)*5:2})`}>
  <path d="M-89 -103Q-97 -198 3 -187Q109 -187 101 -81L107 -46Q126 42 32 51Q-58 60 -78 -16Q-111 -6 -122 -38Q-132 -78 -89 -71Z" fill={face}/>
  <path d={other?"M-90 -72Q-133 -129 -106 -156Q-134 -205 -68 -209Q-42 -256 9 -222Q47 -249 73 -207Q149 -215 114 -147Q85 -115 3 -141L-52 -130L-64 -54Z":"M-90 -70Q-145 -163 -62 -199L-84 -226Q-32 -212 2 -221Q132 -257 131 -170Q114 -113 3 -139L-52 -149L-57 -53Z"} fill={ink}/>
  <path d="M39 -81L50 -51L32 -48" fill="none" strokeWidth={6}/>
  {[-9,75].map(j=><g key={j} transform={`translate(${j} -74)`}><path d="M-16 -28L15 -32" transform={`rotate(${worried?(j<0?-24:24):0})`}/>{laugh||f%112<4?<path d="M-9 0Q0 -14 11 0" fill="none"/>:<ellipse rx="4" ry="8" fill={ink}/>}</g>)}
  <path d={worried?"M9 -7Q35 -23 58 -8":laugh?"M-5 -22Q28 -11 69 -25Q43 45 -5 -22Z":"M5 -13Q35 9 60 -15"} fill={laugh?paper:'none'}/>
  {worried&&<g stroke="#d96955" strokeWidth="6"><path d="M-50 -37l-6 14m20-14-6 14m20-14-6 14"/></g>}
  </g>
 </g>;
};
const People=({k,c,f}:{k:string;c:number;f:number})=>{
 const bob=cycle(f/83)*11;
 const night=k==='night',replay=k==='review',doubt=k==='thought';
 const after=k==='laugh',walk=k==='bye'&&c>=2;
 if(night||doubt)return <>
  {night?<><path d="M685 47A89 89 0 1 0 775 161A91 91 0 0 1 685 47" fill={gold}/><rect x="130" y="217" width="586" height="393" rx="88" fill={paper} transform="rotate(-7 420 410)"/></>:<circle cx="416" cy="410" r="235" fill={blue}/>}
  <Person x={420} y={425} worried={night||c<4} f={f} scale={1.08}/>
  {night&&<path d="M115 586Q136 530 309 561T724 534V665H115Z" fill={blue} stroke={ink} strokeWidth="12"/>}
  <g transform={`translate(315 ${106+bob}) rotate(-7)`} fill={gold} stroke={ink} strokeWidth="6">
  <rect x="-165" y="-70" width="330" height="136" rx="68"/><circle cx="38" cy="100" r="17"/><circle cx="75" cy="132" r="10"/>
  <text x="0" y="18" stroke="none" textAnchor="middle" fill={ink} fontSize={49} direction="rtl">{night?(c<2?'مع السلامة':'ليش قلتها؟'):(c<4?'وش يعني؟':'ما ندري')}</text>
  </g>
 </>;
 const happy=after||c===4||replay;
 return <>
 <circle cx={422} cy={362} r="302" fill={replay?blue:sky}/>
 <g transform={`translate(${walk?Math.min(72,Math.max(0,(f-90)*.6))-42:0} 0)`}>
 <Person x={267} y={421} f={f} worried={!after&&!replay&&c===2} laugh={happy}/>
 <Person x={590} y={421} other f={f+7} laugh={happy}/>
 </g>
 {replay?<g transform={`translate(${410+170*cycle(f/164)} ${344+bob})`} stroke={gold} fill="none" strokeWidth="22">
  <circle r="129" fill="#ffffff18"/><path d="M90 90L201 201" strokeWidth={41} strokeLinecap="round"/>
 </g>:<g transform={`translate(422 ${113+bob}) rotate(-4)`}>
  <path d="M-173 -66H172Q226 -66 226 0T172 66H-73L-130 110L-127 66H-173Q-226 66 -226 0T-173 -66Z" fill={gold} stroke={ink} strokeWidth="9"/>
  {walk&&c<4?<g transform={`translate(${bob} 0)`} fill="none" stroke={ink} strokeWidth="14" strokeLinecap="round">{[-90,61].map(x=><path key={x} transform={`translate(${x} 0)`} d="M-45 0H55M21 -29L55 0L21 29"/>)}</g>:<text x={0} y={19} fill={ink} direction="rtl" fontSize="60" textAnchor="middle">{happy?'ههههه':'مع السلامة!'}</text>}
 </g>}
 {replay&&<g transform="translate(237 625)"><rect width={376} height={11} rx={6} fill={paper}/><circle cx={376*(1-(f%90)/90)} cy={6} r={20} fill={gold}/></g>}
 </>;
};
export const Story:React.FC<{scene:Timed;index:number}>=({scene,index})=>{
 const f=useCurrentFrame(),k=scene.visual!,t=(scene.start+f)*1000/30;
 const cues=scene.captions!,c=cues.reduce((v,a,j)=>a.startMs<=t+1?j:v,0);
 const cue=cues[c],beat=spring({fps:30,frame:Math.max(0,Math.round((t-cue.startMs)*.03)),config:{damping:16,stiffness:180}});
 const intro=spring({fps:30,frame:f,config:{damping:18,stiffness:140}});
 const music=['vinyl','recall','loop','repeat','tune'].includes(k);
 const dark=music?index%2===0:index%2!==0;
 const bg=dark?ink:paper,fg=dark?paper:ink,accent=dark?gold:blue;
 const [a,b]=scene.headline.split('|');
 const caption=cue.text;
 return <AbsoluteFill style={{background:bg,color:fg,fontFamily:'PlexArabic,sans-serif',fontWeight:700,overflow:'hidden'}}>
  <div style={{position:'absolute',top:110,left:88,background:fg,color:bg,padding:'3px 17px',letterSpacing:5,fontSize:31}}>MCV • {music?'02':'03'}</div>
  <div dir="rtl" lang="ar" style={{position:'absolute',top:85,right:119,fontSize:63,color:accent,transform:'rotate(-7deg)'}}>ليش؟</div>
  <div dir="rtl" lang="ar" style={{position:'absolute',top:239,width:1000,left:17,textAlign:'center',fontSize:a.length>14?90:104,lineHeight:1.25,transform:`translateY(${(1-intro)*25}px)`}}>
    <div>{a}</div><div style={{color:accent,fontSize:b.length>13?92:112,transform:'rotate(-3deg)'}}>{b}</div>
  </div>
  <svg viewBox="0 0 840 720" style={{position:'absolute',width:944,height:810,top:491,left:41}}>
   <defs><pattern id="dots" width="17" height="17" patternUnits="userSpaceOnUse"><circle r="3.3" cx="6" cy="6" fill={fg}/></pattern></defs>
   <circle cx="414" cy="364" r="345" fill="url(#dots)" opacity={.19}/>
   <g transform={`translate(420 360) scale(${.88+.12*intro+.032*f/scene.frames}) translate(-420 -360)`}>
    {music?<Music k={k} c={c} f={f}/>:<People k={k} c={c} f={f}/>}
   </g>
   {many(4,j=><Star x={[68,731,97,774][j]} y={[307,258,543,491][j]} color={accent} r={.74+cycle(f/71+j*.3)*.29} />)}
  </svg>
  <div dir="rtl" lang="ar" style={{position:'absolute',top:1306,left:77,width:855,height:206,display:'flex',alignItems:'center',justifyContent:'center',transform:`rotate(-2deg) translateY(${10*(1-beat)}px)`}}>
   <div style={{background:gold,color:ink,textAlign:'center',padding:'13px 29px 21px',fontSize:caption.length>24?59:67,lineHeight:1.35,boxShadow:'-10px 12px 0 '+blue,textWrap:'balance'}}>{caption}</div>
  </div>
  <div style={{position:'absolute',top:1585,left:347,display:'flex',gap:14}}>{many(5,j=><div style={{height:9,borderRadius:10,background:j===index?accent:fg,opacity:j===index?1:.25,width:j===index?108:44}}/>)}</div>
 </AbsoluteFill>
};
