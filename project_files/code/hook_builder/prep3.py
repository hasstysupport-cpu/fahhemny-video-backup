# analyse L2..L13 wavs: trim, durations, dips; build shots.json + layout
import numpy as np, subprocess, json, sys
sr=24000
def rd(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout
    return np.frombuffer(r,dtype=np.float32).copy()
SPEC=json.load(open('spec.json'))   # {"L2":{"file":..., "chunks":[[l1,key,clip],...]}, ...}
T=9.73; GAP=0.22
lines=[]; shots=[]
for name in ['L%d'%i for i in range(2,14)]:
    s=SPEC[name]; a=rd(s['file']); w=int(.01*sr)
    e=np.array([float(np.sqrt((a[i:i+w]**2).mean())) for i in range(0,len(a)-w,w)]); m=e.max()
    idx=np.where(e>0.08*m)[0]; i0=max(0,idx[0]-3); i1=min(len(e),idx[-1]+6)
    seg=a[i0*w:i1*w]; dur=len(seg)/sr
    ee=e[i0:i1]
    # chunk boundaries proportional to char count, snapped to quietest point within +-0.25s
    ch=s['chunks']; lens=np.array([max(1,len((c[0]+' '+c[1]).replace(' ',''))) for c in ch],float); cum=np.cumsum(lens)/lens.sum()
    cuts=[0.0]
    for c in cum[:-1]:
        t0=c*dur; lo=max(0,int((t0-0.25)*100)); hi=min(len(ee),int((t0+0.25)*100))
        j=lo+int(np.argmin(ee[lo:hi])) if hi>lo else int(t0*100)
        cuts.append(j/100)
    cuts.append(dur)
    lines.append({'name':name,'start':T,'dur':dur,'file':s['file'],'i0':i0*w/sr,'i1':i1*w/sr})
    for k,c in enumerate(ch):
        shots.append({'start':round(T+cuts[k],3),'end':round(T+cuts[k+1],3),'l1':c[0],'key':c[1],'clip':c[2],'line':name})
    T=T+dur+GAP
# extend: first shot of each line starts at line start (already), last shot of line extends to next line start
for i in range(len(shots)-1): shots[i]['end']=shots[i+1]['start']
shots[-1]['end']=round(T+0.4,3)
json.dump({'lines':lines,'shots':shots,'total':shots[-1]['end']},open('shots.json','w'),ensure_ascii=False,indent=1)
print('total',shots[-1]['end']); 
for s in shots: print(s['start'],s['end'],s['clip'],s['l1'],'|',s['key'])
