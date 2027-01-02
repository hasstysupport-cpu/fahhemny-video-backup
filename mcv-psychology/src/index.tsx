import {Challenge} from './Challenge';
import {Story, type Timed} from './Story';
import React from 'react';
import {registerRoot, Composition, AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring, Sequence, delayRender, continueRender} from 'remotion';

type Scene = Timed & {text: string; headline: string; start: number; frames: number; visual?: string};
type Props = {title: string; duration: number; scenes: Scene[]};
const fontHandle = delayRender('Load Arabic font');
if (typeof document !== 'undefined') {
  const font = new FontFace('PlexArabic', 'url(' + staticFile('font.ttf') + ')', {weight:'700'});
  font.load().then(f => {document.fonts.add(f); continueRender(fontHandle);}).catch(e => {throw e;});
}

const clamp = (n:number, a:number, b:number, c:number, d:number) => interpolate(n,[a,b],[c,d],{extrapolateLeft:'clamp',extrapolateRight:'clamp'});
const colors = ['#63aaff','#ffe15b','#77e3ce','#b7a2ff'];
const Illustration: React.FC<{kind:string;color:string}> = ({kind,color}) => {
  const f = useCurrentFrame();
  const pulse = 1 + 0.025 * Math.sin(f/9);
  return <svg viewBox="0 0 800 700" style={{position:'absolute',top:610,left:140,width:800,height:700}}>
    <g transform={'translate(400 350) scale('+pulse+') translate(-400 -350)'} stroke={color} strokeWidth="13" strokeLinecap="round" strokeLinejoin="round" fill="none">
      {kind==='anchor' ? <>
        <rect x="95" y="120" width="265" height="360" rx="42" fill="#202d43"/>
        <rect x="440" y="120" width="265" height="360" rx="42" fill="#202d43"/>
        <text x="228" y="350" textAnchor="middle" fontSize="150" fill={color} stroke="none" fontFamily="PlexArabic">٢٠</text>
        <text x="573" y="350" textAnchor="middle" fontSize="150" fill={color} stroke="none" fontFamily="PlexArabic">٧٠</text>
        <path d="M228 520V590M573 520V590M165 590H291M510 590H636"/>
      </> : kind==='globe' ? <>
        <circle cx="400" cy="340" r="235" fill="#202d43"/>
        <path d="M260 170Q335 120 430 155L505 205L475 278L535 330L478 390L448 505L365 560L325 470L270 420L225 320Z" fill={color} stroke="none"/>
        <path d="M175 340H625M400 105Q310 210 310 340T400 575M400 105Q490 210 490 340T400 575"/>
      </> : kind==='cafe' ? <>
        <path d="M145 470H655M220 470L180 610M580 470L620 610"/>
        <rect x="285" y="235" width="230" height="205" rx="35" fill="#202d43"/>
        <path d="M515 285Q620 280 610 365Q600 430 515 395"/>
        <path d="M320 205Q300 150 340 105M400 205Q380 145 420 90M480 205Q460 150 500 110"/>
        <circle cx="675" cy="180" r="85" fill="#202d43"/><path d="M675 180V125M675 180L720 205"/>
      </> : kind==='peak' ? <>
        <path d="M115 545H690M145 565V105"/>
        <path d="M145 470L250 430L330 475L430 145L520 420L635 360" strokeWidth="22"/>
        <circle cx="430" cy="145" r="28" fill={color}/>
        <path d="M430 85V25M395 50L430 20L465 50"/>
      </> : kind==='ending' ? <>
        <path d="M175 590V160H535V590M245 590V245H465V590" fill="#202d43"/>
        <path d="M560 300Q650 300 650 390Q650 490 530 510"/>
        <path d="M560 300L600 255M560 300L605 340"/>
        <path d="M650 205L670 145L690 205L750 225L690 245L670 305L650 245L590 225Z" fill={color} stroke="none"/>
      </> : kind==='phone' ? <>
        <rect x="260" y="90" width="280" height="500" rx="48" fill="#202d43"/>
        <path d="M350 125 H450 M360 550 H440 M305 245 H495 M305 295 H450 M305 345 H470"/>
        {[0,1,2].map(i=><circle key={i} cx={565+i*30} cy={180-i*25} r={9+i*2} fill={color}/>)}
      </> : kind==='memory' ? <>
        <path d="M400 150 C330 70 230 120 225 205 C140 225 150 335 200 375 C150 470 250 545 330 510 Q370 565 400 515 Q445 565 485 510 C575 540 650 460 600 380 C665 305 630 225 565 205 C555 120 460 90 400 150 Z" fill="#202d43"/>
        <path d="M400 150 V515 M225 205 Q280 210 300 265 M200 375 Q255 335 310 365 M330 510 Q320 440 350 410 M565 205 Q515 215 490 265 M600 380 Q545 335 490 365 M485 510 Q480 440 450 410"/>
      </> : kind==='clock' ? <>
        <circle cx="400" cy="350" r="215" fill="#202d43"/>
        {Array.from({length:12},(_,i)=><path key={i} d="M400 155 V180" transform={'rotate('+i*30+' 400 350)'}/>)}
        <path d="M400 350 V220 M400 350 L510 405"/>
        <circle cx="400" cy="350" r="15" fill={color}/>
      </> : kind==='choice' ? <>
        <path d="M400 560 V360 Q400 290 260 230 L220 190 M400 360 Q400 290 540 230 L580 190 M180 195 L220 150 L265 190 M535 190 L580 150 L620 195"/>
        <circle cx="400" cy="560" r="32" fill={color}/>
      </> : kind==='habit' ? <>
        <path d="M220 310 A190 190 0 0 1 555 240 L575 270 M580 390 A190 190 0 0 1 245 460 L225 430 M520 265 L575 270 L590 215 M280 435 L225 430 L210 485"/>
        <circle cx="400" cy="350" r="55" fill={color}/>
      </> : <>
        <circle cx="400" cy="350" r="180" fill="#202d43"/>
        <path d="M340 280 Q350 220 410 225 Q475 230 475 285 Q475 320 430 345 Q400 365 400 405"/>
        <circle cx="400" cy="455" r="12" fill={color}/>
      </>}
    </g>
  </svg>;
};
const Experiment:React.FC<{kind:string;frames:number}> = ({kind,frames})=>{
 const f=useCurrentFrame(), t=f/frames, cup=kind.startsWith('mug'), second=kind.includes('reverse'), reveal=kind.endsWith('show'), target=second?9:26;
 const value=kind.split('-')[1];
 return <svg viewBox="0 0 800 770" style={{position:'absolute',top:530,left:112,width:800,height:770}}>
 <defs><linearGradient id="glaze"><stop stopColor="#245ba3"/><stop offset=".28" stopColor="#86dbff"/><stop offset=".8" stopColor="#3384dc"/><stop offset="1" stopColor="#20458c"/></linearGradient></defs>
 <rect x="5" y="5" width="790" height="748" rx="60" fill="#0b1426" stroke="#425474" strokeWidth="3"/>
 {cup?<g>
 <ellipse cx="395" cy="534" rx="281" ry="39" fill="#233451"/>
 <g transform={'translate(0 '+(-13*Math.sin(t*Math.PI))+')'}>
 <path d="M540 229 C780 144 729 463 531 434" stroke="#408de1" strokeWidth="49" fill="none"/>
 <path d="M173 164 H562 L545 460 Q540 532 368 532 Q195 532 190 460Z" fill="url(#glaze)"/>
 <ellipse cx="367" cy="164" rx="194" ry="53" fill="#173658" stroke="#b6ebff" strokeWidth="14"/>
 <ellipse cx="367" cy="177" rx="159" ry="29" fill="#703b20"/>
 <path d="M366 258 L390 318 456 322 405 365 421 430 366 393 311 430 327 365 276 322 342 318Z" fill="#ffe268"/>
 </g>
 <g transform={'translate(400 '+(646+35*Math.max(0,1-f/8))+')'}>
 <rect x="-268" y="-62" width="536" height="124" rx="62" fill="#ffe268"/>
 <text textAnchor="middle" y="23" fill="#102038" fontSize="66">{value==='both'?'١٠  ←  ٣٠':value==='gift'?'هدية':value==='mine'?'صار لي':value==='ask'?'بكم؟':value+' ريال'}</text></g>
 </g>:<g>
 {Array.from({length:36},(_,i)=> <g key={i} transform={'translate('+(115+i%6*114)+' '+(95+Math.floor(i/6)*111)+')'} stroke={reveal&&i===target?'#ffe265':'#dbf4ff'} strokeWidth="9" fill="none">
 <circle r="32"/>{(second?i!==target:i===target)&&<path d="M0 12 V49"/>}
 {reveal&&i===target&&<circle r={51+2*Math.sin(f/5)} strokeWidth="5"/>}</g>)}
 <rect x="62" y="703" width={676*(reveal?1:1-t)} height="10" rx="5" fill="#ffe265"/>
 </g>}</svg>
};
const GrayContrast: React.FC<{kind: string; frames: number}> = ({kind, frames}) => {
  const frame = useCurrentFrame();
  const isGuess = kind === 'gray-guess';
  const removeBackgrounds = kind === 'gray-reveal'
    ? clamp(frame, 0, 16, 0, 1)
    : isGuess || kind === 'gray-context' ? 0 : 1;
  const surface = (value: number) => {
    const channel = Math.round(value + (67 - value) * removeBackgrounds);
    return 'rgb(' + channel + ',' + channel + ',' + channel + ')';
  };
  const patch = '#828282';
  return (
    <div lang="ar" style={{position:'absolute', top:590, left:120, width:800}}>
      <div style={{display:'flex', gap:16, direction:'ltr'}}>
        {[18, 244].map((level, index) => (
          <div key={level} style={{flex:1, textAlign:'center', color:'#eaf1fc'}}>
            <div style={{
              height:454, borderRadius:32, background:surface(level),
              outline:'2px solid #7686a2', display:'grid', placeItems:'center',
            }}>
              <div style={{width:142, height:142, background:patch}} />
            </div>
            <div style={{fontSize:62, marginTop:24}}>{index === 0 ? 'أ' : 'ب'}</div>
          </div>
        ))}
      </div>
      {isGuess ? (
        <div style={{height:9, marginTop:22, background:'#34425b', borderRadius:8}}>
          <div style={{
            width:clamp(frame, 0, Math.max(frames - 1, 1), 100, 0) + '%',
            height:9, borderRadius:8, background:'#ffe15b',
          }} />
        </div>
      ) : (
        <div dir="rtl" style={{textAlign:'center', marginTop:18, color:'#ffe15b', fontSize:49}}>
          {kind === 'gray-context' ? 'الخلفية تغيّر الإحساس' : 'نفس درجة الرمادي'}
        </div>
      )}
    </div>
  );
};

const LengthIllusion: React.FC<{kind: string; frames: number}> = ({kind, frames}) => {
  const frame = useCurrentFrame();
  const guess = kind === 'length-guess';
  const repeat = kind === 'length-context';
  const reveal = kind === 'length-reveal';
  const fins = guess || repeat ? 1 : reveal ? clamp(frame, 0, 16, 1, 0) : 0;
  const guides = reveal ? clamp(frame, 12, 25, 0, 1) : guess || repeat ? 0 : 1;
  return (
    <div lang="ar" style={{position:'absolute',left:82,top:572,width:806}}>
      <svg viewBox="0 0 806 660" width="806" height="660" aria-hidden="true">
        <rect x="2" y="3" width="802" height="638" rx="48" fill="#111e32" stroke="#415475" strokeWidth="3"/>
        <g opacity={guides} stroke="#ffe15b" strokeWidth="4" strokeDasharray="9 13">
          <path d="M207 133V568M599 133V568"/>
        </g>
        {[214, 482].map((y, index) => {
          const distance = index === 0 ? -70 : 70;
          return <g key={y}>
            <path d={`M207 ${y}H599`} fill="none" stroke="#d9ecff" strokeWidth="13" strokeLinecap="round"/>
            <g opacity={fins} stroke="#d9ecff" strokeWidth="13" strokeLinecap="round" strokeLinejoin="round" fill="none">
              <path d={`M${207 + distance} ${y - 58}L207 ${y}l${distance} 58M${599 - distance} ${y - 58}L599 ${y}l${-distance} 58`}/>
            </g>
            <text x="70" y={y + 13} fill="#ffe15b" textAnchor="middle" fontFamily="PlexArabic" fontSize="52">{index === 0 ? 'أ' : 'ب'}</text>
          </g>;
        })}
      </svg>
      {guess && <div style={{height:9,background:'#34425b',borderRadius:8,margin:'10px 45px 0'}}>
        <div style={{height:9,borderRadius:8,background:'#ffe15b',width:clamp(frame,0,Math.max(frames-1,1),100,0)+'%'}}/>
      </div>}
    </div>
  );
};

const ImpliedTriangle: React.FC<{kind:string; frames:number}> = ({kind, frames}) => {
  const frame = useCurrentFrame();
  const guess = kind === 'triangle-guess';
  const reveal = kind === 'triangle-reveal';
  const turn = reveal ? clamp(frame, 0, 26, 0, 65) : kind === 'triangle-explain' ? 65 : 0;
  return <div lang="ar" style={{position:'absolute',left:100,top:540,width:808}}>
    <svg viewBox="0 0 800 700" width="808" height="707" aria-hidden="true">
      <rect x="2" y="2" width="796" height="696" rx="46" fill="#142039" stroke="#496185" strokeWidth="3"/>
      {[[400,154,90],[176,542,-30],[624,542,-150]].map(([x,y,angle],i)=>
        <g key={x} transform={`translate(${x} ${y}) rotate(${angle + (i === 1 ? -turn : turn)})`}>
          <path d="M0 0 L88.335 -51 A102 102 0 1 0 88.335 51 Z" fill="#e0f2ff"/>
        </g>
      )}
    </svg>
    {guess && <div style={{margin:'18px 40px 0',height:10,borderRadius:8,background:'#34425b'}}>
      <div style={{height:10,borderRadius:8,background:'#ffe15b',width:clamp(frame,0,Math.max(frames-1,1),100,0)+'%'}}/>
    </div>}
  </div>;
};

const RotationPuzzle: React.FC<{kind:string; frames:number}> = ({kind, frames}) => {
  const frame = useCurrentFrame();
  const angle = kind === 'rotate-guess' ? 0 : kind === 'rotate-reveal' ? clamp(frame, 0, 33, 0, 90) : 90;
  const tiles = [[-1,-1],[0,-1],[-1,0],[-1,1],[0,1],[1,1]];
  return <div lang="ar" style={{position:'absolute',left:88,top:572,width:832}}>
    <svg viewBox="0 0 832 630" width="832" height="630" aria-hidden="true">
      <rect x="3" y="3" width="826" height="624" rx="48" fill="#111e32" stroke="#415475" strokeWidth="4"/>
      {[216,616].map((x,i)=><g key={x}>
        <rect x={x-185} y="96" width="370" height="414" rx="34" fill="#1b2b45"/>
        <g transform={`translate(${x} 303) rotate(${i===0 ? angle : 90})`}>
          {tiles.map(([u,v],j)=><rect key={j} x={u*78-36} y={v*78-36} width="72" height="72" rx="10" fill={i===0?'#80c7ff':'#ffe15b'}/>)}
          <rect x="-126" y="-126" width="24" height="24" rx="8" fill="#101725"/>
        </g>
        <text x={x} y="577" textAnchor="middle" fontFamily="PlexArabic" fontSize="48" fill="#e9f2ff">{i===0?'أ':'ب'}</text>
      </g>)}
    </svg>
    {kind==='rotate-guess' && <div style={{height:10,margin:'20px 44px 0',background:'#34425b',borderRadius:8}}>
      <div style={{height:10,borderRadius:8,background:'#ffe15b',width:clamp(frame,0,Math.max(frames-1,1),100,0)+'%'}}/>
    </div>}
  </div>;
};

const SceneView: React.FC<{scene:Scene; index:number}> = ({scene,index}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const enter = spring({frame,fps,config:{damping:18,stiffness:110}});
  const color = colors[index % colors.length];
  const words = scene.text.split(/\s+/);
  const chunks:string[] = [];
  for (let i=0;i<words.length;i+=6) chunks.push(words.slice(i,i+6).join(' '));
  const caption = chunks[Math.min(chunks.length-1,Math.floor(frame/Math.max(1,scene.frames/chunks.length)))];
  return <AbsoluteFill style={{background:'#101725', color:'#fff',fontFamily:'PlexArabic, sans-serif', overflow:'hidden'}}>
    <AbsoluteFill style={{background:'radial-gradient(ellipse at 50% 36%, '+color+'33, transparent 64%)'}}/>
    <div style={{position:'absolute',top:100,left:80,right:80,display:'flex',justifyContent:'space-between',alignItems:'center',fontSize:34,color:'#d2ddf1'}}><span>MCV</span><span dir="rtl">ليش؟</span></div>
    <div style={{position:'absolute',top:230,left:75,right:75, height:330,display:'flex',alignItems:'center',justifyContent:'center',textAlign:'center',fontSize:78,lineHeight:1.45, direction:'rtl',opacity:/^(gray|length|triangle|rotate)-/.test(scene.visual ?? '') ? 1 : clamp(frame,0,12,0,1),translate:'0 '+(/^(gray|length|triangle|rotate)-/.test(scene.visual ?? '') ? 0 : 45*(1-enter))+'px'}}>{scene.headline}</div>
    {scene.visual?.startsWith('rotate-') ? <RotationPuzzle kind={scene.visual} frames={scene.frames}/> : scene.visual?.startsWith('triangle-') ? <ImpliedTriangle kind={scene.visual} frames={scene.frames}/> : scene.visual?.startsWith('length-') ? <LengthIllusion kind={scene.visual} frames={scene.frames}/> : scene.visual?.startsWith('gray-') ? <GrayContrast kind={scene.visual} frames={scene.frames}/> : scene.visual && /^(mug-|seek-)/.test(scene.visual) ? <Experiment kind={scene.visual} frames={scene.frames}/> : scene.visual ? <Illustration kind={scene.visual} color={color}/> : <svg viewBox="0 0 800 700" style={{position:'absolute',top:610,left:140,width:800,height:700}}>
      {index%3===0 ? <>
        {[0,1,2,3].map(i=><circle key={i} cx="400" cy="340" r={65+i*65+Math.sin(frame/12-i)*12} fill="none" stroke={color} strokeWidth={i===0?15:5} opacity={1-i*.16}/>)}
        <text x="400" y="390" textAnchor="middle" fontSize="125" fill={color} fontFamily="sans-serif">?</text>
      </> : index%3===1 ? <>
        {[0,1,2,3,4].map(i=><g key={i} transform={'translate('+(135+i*130)+' 350)'}><rect x="-43" y={-100-40*Math.sin(frame/14+i)} width="86" height="240" rx="40" fill={color} opacity={.45+i*.11}/></g>)}
      </> : <>
        <path d="M150 460 Q400 80 650 460" stroke={color} strokeWidth="12" fill="none" strokeDasharray="18 12"/>
        {[0,1,2,3,4].map(i=><circle key={i} cx={150+i*125} cy={460- Math.sin(i*Math.PI/4)*190} r={32+8*Math.sin(frame/10+i)} fill={color}/>)}
      </>}
    </svg>}
    <div dir="rtl" style={{position:'absolute',bottom:275,left:75,right:75,minHeight:150,borderRadius:35,background:'#202d43',border:'2px solid '+color+'77',display:'flex',alignItems:'center',justifyContent:'center',textAlign:'center',padding:'20px 36px',fontSize:52,lineHeight:1.5}}>{caption}</div>
  </AbsoluteFill>;
};

const Short: React.FC<Props> = ({duration,scenes}) => <AbsoluteFill style={{background:'#101725'}}>
  <Audio src={staticFile('voice.wav')}/>
  {scenes.map((s,i)=><Sequence key={i} from={s.start} durationInFrames={s.frames}>{s.captions && (s.visual==="stroop"||s.visual==="spotlight") ? <Challenge scene={s} index={i}/> : s.captions ? <Story scene={s} index={i}/> : <SceneView scene={s} index={i}/>}</Sequence>)}
  {!scenes[0].captions && <Progress duration={duration}/>}
</AbsoluteFill>;
const Progress:React.FC<{duration:number}> = ({duration}) => {
  const f=useCurrentFrame();
  return <div style={{position:'absolute',bottom:110,left:80,right:80,height:9,background:'#34425b',borderRadius:10}}><div style={{width:clamp(f,0,duration-1,0,100)+'%',height:'100%',background:'#ffe15b',borderRadius:10}}/></div>;
};
const Root:React.FC = () => <Composition id="PsychologyShort" component={Short} width={1080} height={1920} fps={30} durationInFrames={1350}
  defaultProps={{title:'ليش؟',duration:1350,scenes:[{text:'ليش نتذكر المواقف؟',headline:'ليش نتذكر؟',start:0,frames:1350}]}}
  calculateMetadata={({props})=>({durationInFrames:props.duration})}/>;
registerRoot(Root);
