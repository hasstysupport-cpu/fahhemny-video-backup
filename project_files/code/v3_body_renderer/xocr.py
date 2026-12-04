import sys,os,json,glob,re,subprocess,time
from PIL import Image
PH=[1,2,14,15,16,18,20,21,22,23,24,26,27,28,29,30,31,33,34,35,36]
PAT=re.compile(r"m[ce]e?v|mcv|mahm|madk|hmoud|mohamed|moud|kour|\bai's|@|eyj|ghp_|sbp_|sk-|gmail",re.I)
STEP=12; lim=float(sys.argv[1]); S=time.time()
for i in PH:
    out=f'xmask/{i:02d}.json'
    if os.path.exists(out): continue
    fr=sorted(glob.glob(f'/downloads/v3/full/seg/{i:02d}/*.jpg')); res={}; k0=0
    pp=f'xmask/{i:02d}.part'
    if os.path.exists(pp):
        d=json.load(open(pp)); res={int(a):b for a,b in d['res'].items()}; k0=d['k']
    done=True
    for k in range(k0,len(fr),STEP):
        if time.time()-S>lim:
            done=False; json.dump({'res':res,'k':k},open(pp,'w')); break
        im=Image.open(fr[k]).convert('L'); im=im.resize((im.width*2,im.height*2),Image.LANCZOS); im.save('/tmp/x.png')
        t=subprocess.run(['tesseract','/tmp/x.png','-','--psm','11','tsv'],capture_output=True,text=True).stdout.split('\n')[1:]
        bx=[]
        for ln in t:
            c=ln.split('\t')
            if len(c)<12 or not c[11].strip(): continue
            if PAT.search(c[11]):
                x,y,w,h=[int(v)/2 for v in c[6:10]]; bx.append([x-10,y-8,x+w+10,y+h+8])
        if bx: res[k]=bx
    if done: json.dump(res,open(out,'w')); print(i,'done',len(res))
    else: break
