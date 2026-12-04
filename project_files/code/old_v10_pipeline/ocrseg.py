import subprocess,os,json,csv,io,glob
FPS=2
for i in range(1,40):
    out=f'ocr/{i:02d}.json'
    if i in {3,4,5,6,7,8,9,10,11,12,13,17,19,25,32,37,38,39}: continue
    if os.path.exists(out):continue
    fs=sorted(glob.glob(f'seg/{i:02d}/*.jpg'))
    step=30//FPS; res={}
    for k in range(0,len(fs),step):
        tmp='/tmp/o.png'
        subprocess.run(['ffmpeg','-y','-v','error','-i',fs[k],'-vf','scale=1000:-1','-update','1',tmp],check=True)
        r=subprocess.run(['tesseract',tmp,'stdout','--psm','11','-c','tessedit_create_tsv=1'],capture_output=True,text=True)
        rows=list(csv.reader(io.StringIO(r.stdout),delimiter='\t',quoting=csv.QUOTE_NONE))[1:]
        w=[]
        for q in rows:
            try:
                if len(q)>=12 and q[11].strip() and float(q[10])>10: w.append([int(q[6])//2,int(q[7])//2,int(q[8])//2,int(q[9])//2,q[11],int(q[2]),int(q[3]),int(q[4]),int(q[5])])
            except: pass
        res[k]=w
    json.dump(res,open(out,'w')); print(i,len(res),flush=True)
