import json,subprocess,re,csv,io
off=json.load(open('offsets.json'));T=json.load(open('timing.json'))
cards={3,4,5,6,7,8,9,10,11,12,13,17,19,25,32,37,38,39}
SENS=re.compile(r'@|gmail|ghp_|github_pat|sbp_|vcp_|sk-|aiza|eyj|hotmail',re.I)
res=[]
for i in range(1,40):
    if i in cards:continue
    o=off[str(i)];D=T[str(i)]['dur'];t=1.0
    while t<D-.5:
        subprocess.run(['ffmpeg','-y','-v','error','-ss',str(o+t),'-i','fahhemny_full.mp4','-frames:v','1','-vf','crop=520:990:127:45,scale=1040:-1','/tmp/v.png'])
        r=subprocess.run(['tesseract','/tmp/v.png','stdout','--psm','11'],capture_output=True,text=True).stdout
        for w in r.split():
            if SENS.search(w) or (len(w)>=20 and re.search(r'\d',w)):res.append((i,round(t,1),w))
        t+=2.0
    print(i,len(res),flush=True)
json.dump(res,open('verify.json','w'),ensure_ascii=False)
print('DONE')
