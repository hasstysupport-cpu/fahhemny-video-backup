const pp=require('puppeteer-core');const fs=require('fs');
(async()=>{const [,,page,name,dur,fps]=process.argv;const D=+dur,F=+(fps||30);
const b=await pp.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--font-render-hinting=none','--allow-file-access-from-files'],headless:'new'});
const p=await b.newPage();await p.setViewport({width:1280,height:720});await p.goto('file:///tmp/rec/'+page);await p.evaluate(()=>document.fonts.ready);
const dir='/tmp/rec/frames/'+name;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
const N=Math.round(D*F);for(let i=0;i<N;i++){await p.evaluate(t=>window.render(t),i/F);await p.screenshot({path:`${dir}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:88});}
await b.close();console.log('frames',N)})();
