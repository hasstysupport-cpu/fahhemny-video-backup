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
      {kind==='phone' ? <>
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
    <div style={{position:'absolute',top:230,left:75,right:75, height:330,display:'flex',alignItems:'center',justifyContent:'center',textAlign:'center',fontSize:78,lineHeight:1.45, direction:'rtl',opacity:clamp(frame,0,12,0,1),translate:'0 '+(45*(1-enter))+'px'}}>{scene.headline}</div>
    {scene.visual ? <Illustration kind={scene.visual} color={color}/> : <svg viewBox="0 0 800 700" style={{position:'absolute',top:610,left:140,width:800,height:700}}>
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
