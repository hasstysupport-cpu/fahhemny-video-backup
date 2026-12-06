// shared helpers: ease, lerp, cursor path, ripple, typing
const E=t=>t<0?0:t>1?1:t*t*(3-2*t);
const clamp=(t,a,b)=>Math.max(a,Math.min(b,t));
const seg=(t,a,b)=>E((t-a)/(b-a));
function cursor(t,pts){ // pts: [{t,x,y,tap?}] times when cursor arrives
  let p=pts[0];let x=p.x,y=p.y;
  for(let i=1;i<pts.length;i++){const a=pts[i-1],b=pts[i];
    if(t>=a.t&&t<=b.t){const k=E((t-a.t)/(b.t-a.t));x=a.x+(b.x-a.x)*k;y=a.y+(b.y-a.y)*k;break}
    if(t>b.t){x=b.x;y=b.y}}
  const c=document.getElementById('cur');c.style.transform=`translate(${x}px,${y}px)`;
  const rs=document.getElementById('rips');rs.innerHTML='';
  pts.forEach(p=>{if(p.tap){const d=t-p.t;if(d>=0&&d<0.6){const k=d/0.6;const r=document.createElement('div');r.className='rip';r.style.left=(p.x-10-26*k)+'px';r.style.top=(p.y-10-26*k)+'px';r.style.width=(20+52*k)+'px';r.style.height=(20+52*k)+'px';r.style.opacity=1-k;rs.appendChild(r)}}});
}
function typed(s,t,a,b){const n=Math.floor(clamp((t-a)/(b-a),0,1)*s.length);return s.slice(0,n)}
