import sys,os,glob,time,subprocess
sys.path.insert(0,'/downloads/v3/b2')
import body as B
from render import T
mask_boxes = B.mask_boxes
import render as R
LIM=float(sys.argv[1]) if len(sys.argv)>1 else 95
CH=300
t00=time.time()
def nparts():
    return int(round(T[str(i)]['dur']*30))
done_all=True
for i in range(1,40):
    out=f'{B.OUT}/{i:02d}.mp4'
    if os.path.exists(out): continue
    n=int(round(T[str(i)]['dur']*30)); nch=(n+CH-1)//CH
    mb=mask_boxes(i) or {}; nfr=len(glob.glob(f'/downloads/v3/full/seg/{i:02d}/*.jpg'))
    for k in range(nch):
        cf=f'{B.OUT}/{i:02d}_c{k}.mp4'
        if os.path.exists(cf): continue
        if time.time()-t00>LIM: done_all=False; break
        prev=None
        if k==0 and i>1:
            j=i-1; mbj=mask_boxes(j) or {}; nj=len(glob.glob(f'/downloads/v3/full/seg/{j:02d}/*.jpg'))
            prev=B.compose(j,T[str(j)]['dur']-.05,mbj,nj)
        F0=k*CH; F1=min(n,F0+CH)
        tmp=cf+'.tmp.mp4'
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-g','90','-f','mp4',tmp],stdin=subprocess.PIPE)
        for f in range(F0,F1):
            t=f/30; fr=B.compose(i,t,mb,nfr)
            if prev is not None and t<.42: fr=R.trans(prev,fr,t/.42)
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait(); os.rename(tmp,cf)
    else:
        lst=f'{B.OUT}/{i:02d}.txt'
        open(lst,'w').write(''.join(f"file '{B.OUT}/{i:02d}_c{k}.mp4'\n" for k in range(nch)))
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-c','copy',out],check=True)
        print('part',i,'done',flush=True); continue
    break
cnt=len([1 for i in range(1,40) if os.path.exists(f'{B.OUT}/{i:02d}.mp4')])
print('parts done',cnt,'/39',round(time.time()-t00),'s',flush=True)
