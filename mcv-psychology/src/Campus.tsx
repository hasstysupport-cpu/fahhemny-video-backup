import React from 'react';
import {spring} from 'remotion';
const ink='#10111B', paper='#fffdf7', blue='#2448DB', gold='#FFE247', sky='#A3C8FF',tan='#EAB187';
const bounce=(f:number)=>Math.sin(f/13);
const ease=(frame:number)=>spring({frame:Math.max(0,frame),fps:30,config:{damping:20,stiffness:115}});
const stain=<g fill="#884321"><path d="M-29 -3Q-32 -19 -18 -15Q-18 -28 -4 -23Q5 -12 13 -16Q27 -19 24 -5Q33 13 14 11Q8 24 -10 17Q-32 22 -29 -3"/><circle cx="35" cy="-17" r="5"/><circle cx="-23" cy="29" r="6"/><circle cx="-40" cy="12" r="3"/></g>;
const Bag=({grey=false}:{grey?:boolean})=><g stroke={ink} strokeWidth={10} strokeLinejoin="round">
 <path d="M-54 -137Q-53 -236 39 -195L55 -143" fill="none" strokeWidth="20"/>
 <path d="M-131 -63Q-121 -170 -14 -176Q107 -181 122 -67L134 151Q132 187 90 187H-89Q-140 186 -138 135Z" fill={grey?'#787C88':blue}/>
 <path d="M-102 -39Q-83 -146 7 -142Q98 -144 100 -47" stroke={grey?'#454751':'#142A94'} fill="none"/>
 <path d="M-117 42Q-117 8 -78 7H54Q93 6 93 54L101 139H-118Z" fill={grey?'#9698A3':'#4167F8'}/>
 <path d="M-98 43L72 43" strokeWidth="7"/><path d="M-67 42v28" stroke={paper} strokeWidth="8"/>
 <path d="M-49 -72l34-29 31 29-31 28Z" fill={grey?'#BBBFC5':gold} strokeWidth="6"/>
 <path d="M-25 -81v19M-10 -81v19" strokeWidth="5"/>
</g>;
const Student=({f,friend=false,worry=false,pack=false,book=0,look=0,talk=false}:{f:number;friend?:boolean;worry?:boolean;pack?:boolean;book?:number;look?:number;talk?:boolean})=>{
 const skin=friend?'#B88268':tan;
 const cloth=friend?gold:paper;
 return <g stroke={ink} strokeWidth={9} strokeLinejoin="round" strokeLinecap="round">
  {pack&&<g transform="translate(-216 135) rotate(-9)"><Bag/></g>}
  <path d="M-183 318L-163 83Q-157 21 -60 8L61 7Q164 20 170 100L186 318Z" fill={cloth}/>
  <path d="M-120 166L-127 313M117 172L134 315" fill="none"/>
  {!friend&&<>
   <path d="M-58 7L-54 69L1 97L55 69L58 8L0 2Z" fill="#ede9e2" strokeWidth="6"/>
   <path d="M1 91V312M52 177H114L114 245Q89 261 52 245Z" stroke="#a7a5af" fill="none" strokeWidth="5"/>
   {[119,168,217,266].map(y=><circle key={y} cx="13" cy={y} r="4" fill={ink} stroke="none"/>)}
   <g transform="translate(79 130) scale(.94)" stroke="none">{stain}</g>
   {pack&&<path d="M-121 35Q-69 78 -93 241L-145 238Q-111 123 -162 77Z" fill={blue}/>}
  </>}
  <g transform={`translate(${look} ${bounce(f)*4}) rotate(${worry?-5:2+bounce(f)*2} 0 0)`}>
   <path d="M-111 -125Q-110 -238 0 -234Q127 -226 118 -92L120 -23Q114 57 18 51Q-64 45 -79 -19Q-132 -3 -144 -50Q-150 -98 -104 -84Z" fill={skin}/>
   <path d={friend?'M-111 -85Q-159 -99 -124 -163Q-155 -223 -94 -222Q-57 -305 -2 -263Q47 -289 77 -238Q144 -238 133 -185L110 -151Q9 -197 -50 -136L-68 -55Z':'M-110 -83Q-157 -146 -108 -206L-146 -229L-59 -233Q-5 -289 75 -262L64 -240Q175 -262 144 -175Q138 -132 52 -148L-52 -170L-75 -59Z'} fill={ink}/>
   <path d="M41 -85L53 -49L32 -46M-125 -55L-106 -44" fill="none" strokeWidth={6}/>
   {[-17,79].map((x,j)=><g key={x} transform={`translate(${x} -84)`}>
    <path d="M-21 -34L17 -37" transform={`rotate(${worry?(j?22:-22):0})`}/>
    {f%114>109?<path d="M-10 0L10 0"/>:<ellipse rx="6" ry="11" fill={ink} cx={Math.min(8,look/2)}/>}
   </g>)}
   {talk?<ellipse cx="34" cy="-10" rx={16} ry={6+7*Math.abs(Math.sin(f/3))} fill={ink}/>:<path d={worry?'M7 -3Q27 -23 58 -7':'M1 -21Q36 8 66 -24'} fill="none"/>}
   {worry&&<g strokeWidth={6} stroke="#cd6556"><path d="M-55 -45l-5 14m21 -14l-5 14m22 -14l-5 14"/></g>}
  </g>
  {book>0&&<g transform={`translate(31 ${193+350*(1-book)}) rotate(-8)`}>
    <rect x="-103" y="-117" width="223" height="269" rx="18" fill={gold}/>
    <path d="M-69 -117V148M-29 -58H76M-29 -32H44" fill="none" strokeWidth="7"/>
    <rect x="-139" y="2" width="82" height="77" rx="33" fill={skin}/><path d="M-99 26h39m-39 22h39" strokeWidth="6"/>
  </g>}
 </g>
};
const Room=({f}:{f:number})=><g stroke={ink} strokeWidth={9} strokeLinejoin="round">
 <path d="M109 735V80Q109 32 154 32H642V735Z" fill={sky}/>
 <path d="M153 726V80H630V726Z" fill="#dce5f6"/>
 <path d="M642 35L826 133V740L642 728Z" fill={gold}/>
 <path d="M674 112L788 163V354L674 320Z" fill={paper}/>
 <path d="M693 433l50 11" strokeWidth="20" strokeLinecap="round"/>
 <path d="M59 738H853" strokeLinecap="round"/>
 <circle cx="260" cy="176" r="62" fill={paper}/><path d="M260 126V176L291 193" fill="none"/>
 <path d="M160 520H651V550H160" fill={blue}/>
</g>;
const Door=({f,reveal}:{f:number;reveal:boolean})=><>
 <Room f={f}/>
 <g transform={`translate(${532+5*bounce(f)} 384) scale(1.09)`}><Student f={f} pack worry/></g>
 {reveal&&f<135&&<g transform="translate(290 544) rotate(-9)" fill="none" strokeLinecap="round">
  <ellipse rx="172" ry="218" stroke={ink} strokeWidth="22" pathLength="1" strokeDasharray="1" strokeDashoffset={1-ease(f)}/>
  <ellipse rx="172" ry="218" stroke={gold} strokeWidth="13" pathLength="1" strokeDasharray="1" strokeDashoffset={1-ease(f)}/>
 </g>}
</>;
const Peer=({x,f}:{x:number;f:number})=><g transform={`translate(${x} 377) scale(.57)`}><Student f={f} friend look={15*bounce(f)}/></g>;
export const Campus:React.FC<{i:number;c:number;f:number;hold:number}>=({i,c,f,hold})=>{
 const lit=i===1, after=i===2;
 const zoom=i===0?.47*ease(f-100):0;
 return <svg width={890} height={816} viewBox="0 0 900 820">
   <defs>
    <clipPath id="room"><rect x="16" y="12" width="868" height="772" rx="64"/></clipPath>
    <linearGradient id="light" x1="0" y1="0" x2="0" y2="1"><stop stopColor={gold} stopOpacity=".76"/><stop offset="1" stopColor={gold} stopOpacity=".18"/></linearGradient>
   </defs>
   <g clipPath="url(#room)">
   {i===0||i===5?<g transform={`translate(610 500) scale(${1+zoom}) translate(-610 -500)`}><Door f={f} reveal={i===5}/></g>:
    lit||i===3?<>
     <rect x="26" y="25" width="846" height="736" rx="70" fill="#1c2338"/>
     <path d="M27 205H880M27 341H880M27 484H880" stroke="#3d4661" strokeWidth="9"/>
     <g opacity={c>2&&lit?.39:.8}><Peer x={140} f={f+42}/><Peer x={740} f={f}/></g>
     <path d="M17 500H884V610H17Z" fill="#34405E" stroke={ink} strokeWidth="9"/>
     <g transform={`translate(${lit?0:90*bounce(f)} 0)`}>
      <path d="M413 47H485L825 764H75Z" fill="url(#light)"/>
      <rect x="385" y="24" width="130" height="35" rx="17" fill={gold}/>
     </g>
     <g transform="translate(451 397) scale(1.11)"><Student f={f} worry={lit||c<2} book={lit?ease(f-77):0} look={c>2&&lit?bounce(f)*10:0}/></g>
     <path d="M10 685H886V805H10Z" fill={sky} stroke={ink} strokeWidth="11"/>
     <rect x="69" y="707" width="187" height="28" rx="13" fill={ink}/><circle cx="94" cy="721" r="7" fill={gold}/>
     {!lit&&c>=2&&<g transform={`translate(676 490) scale(${ease(f-131)})`}><path d="M-96 72L-174 170" stroke={gold} strokeWidth="31" strokeLinecap="round"/><circle r="118" fill={paper} stroke={gold} strokeWidth="16"/><g transform="scale(2.1)">{stain}</g></g>}
     {lit&&c===5&&<text x="450" y="128" fill={paper} fontSize="59" textAnchor="middle" direction="rtl">أكيد شافها!</text>}
    </>:after?<>
     <circle cx="450" cy="449" r="325" fill={sky}/>
     <g transform="translate(242 445) scale(.91)"><Student f={f} worry={c<4} talk={c===1||c===2}/></g>
     <g transform="translate(654 445) scale(-.91 .91)"><Student f={f+24} friend talk={c===4}/></g>
     <path d="M60 737H840" stroke={ink} strokeWidth="10" strokeLinecap="round"/>
     <g transform={`translate(${c>=3?560:342} ${112+5*bounce(f)}) rotate(-4)`}>
       <rect x="-229" y="-78" width="458" height="157" rx="68" stroke={ink} strokeWidth="10" fill={gold}/>
       <path d={c>=3?'M80 70L118 120L142 70':'M-80 70L-118 120L-142 70'} fill={gold} stroke={ink} strokeWidth="10"/>
       <text y="19" textAnchor="middle" fontSize="56" direction="rtl" fill={ink}>{['فهد وخويّه','تكفى قل لي','كانت واضحة؟','…','أيّ بقعة؟'][c]}</text>
     </g>
    </>:<>
     <circle cx="450" cy="400" r="333" fill="#262834" stroke="#535563" strokeDasharray="7 16" strokeWidth="6"/>
     <g transform={`translate(450 ${406+bounce(f)*10}) scale(1.34)`}><Bag grey/></g>
     <circle cx="450" cy="425" r="101" fill={ink} stroke={paper} strokeWidth={9}/>
     <text x="450" y="470" textAnchor="middle" fontSize="139" fill={paper}>{hold<0?'؟':hold<30?'٢':'١'}</text>
    </>}
    </g>
 </svg>
};
