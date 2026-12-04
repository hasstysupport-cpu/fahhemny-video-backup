import sys,os,glob,time
sys.path.insert(0,'/downloads/v3/b2')
import body as B
from render import mask_boxes, T
rng=range(int(sys.argv[1]),int(sys.argv[2])+1)
for i in rng:
    out=f'{B.OUT}/{i:02d}.mp4'
    if os.path.exists(out): continue
    t0=time.time()
    prev=None
    if i>1:
        j=i-1; mb=mask_boxes(j) or {}; nfr=len(glob.glob(f'/downloads/v3/full/seg/{j:02d}/*.jpg'))
        prev=B.compose(j,T[str(j)]['dur']-.05,mb,nfr)
    B.render_part(i,prev)
    print(i,'done',round(time.time()-t0,1),'s dur',T[str(i)]['dur'],time.strftime('%X'),flush=True)
