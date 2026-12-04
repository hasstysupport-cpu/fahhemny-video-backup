import re,json,subprocess,glob,sys
sys.path.insert(0,'/downloads/v3')
from parts import M
from data import *
txt=open(glob.glob('/downloads/script_v2-*.md')[0]).read()
secs=re.split(r'^## مقطع (\d+).*$',txt,flags=re.M)
S={int(secs[i]):secs[i+1].strip() for i in range(1,len(secs),2)}
dur=json.load(open('dur.json'))
def sil(i):
    r=subprocess.run(['ffmpeg','-v','info','-i',f'/downloads/{M[i]}.wav','-af','silencedetect=noise=-34dB:d=0.16','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)];en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
    return list(zip(st,en))
out={}
for i in range(1,40):
    D=dur[str(i)];t=S[i]
    sents=[s.strip() for s in re.split(r'(?<=[.؟?!:])\s+',t) if s.strip()]
    sl=[(a,b) for a,b in sil(i) if a>0.3 and b<D-0.05 and b-a<3]
    # speech bounds
    s0=0.15;s1=D-0.2
    tot=sum(len(s) for s in sents);cum=0;bounds=[s0]
    for k,s in enumerate(sents[:-1]):
        cum+=len(s);f=s0+(s1-s0)*cum/tot
        best=min(sl,key=lambda x:abs((x[0]+x[1])/2-f),default=None)
        if best and abs((best[0]+best[1])/2-f)<0.12*D+1.0 and (best[0]+best[1])/2>bounds[-1]+0.5: bounds.append((best[0]+best[1])/2)
        else: bounds.append(f)
    bounds.append(s1)
    words=[];chunks=[]
    for k,s in enumerate(sents):
        a,b=bounds[k],bounds[k+1]
        # shrink to speech: start after silence end if a is mid silence
        ws=s.split();wt=[len(w)+1.5 for w in ws];c=sum(wt);t0=a;
        for w,x in zip(ws,wt):
            words.append((t0,w));t0+=(b-a-0.12)*x/c
    # chunks of <=8 words, break after commas
    cur=[]
    for t0,w in words:
        cur.append((t0,w))
        if len(cur)>=8 or (len(cur)>=4 and re.search(r'[،,.؟:]$',w)): chunks.append(cur);cur=[]
    if cur:
        if chunks and len(cur)<3: chunks[-1]+=cur
        else: chunks.append(cur)
    # terms
    terms=[];seen=set();low=t.lower()
    full=' '.join(w for _,w in words)
    def wt_at(pos):
        c=0
        for t0,w in words:
            c+=len(w)+1
            if c>=pos:return t0
        return words[-1][0]
    cand=[]
    for m in re.finditer(r"[A-Za-z][A-Za-z0-9.\-]*(?: (?:AI|Studio|Page|Mode|Fonts|Sans|Arabic|Trivia|DB|Access|Token|Level|Security|Key|Keys))*",full):
        k=m.group(0).strip('.').lower()
        k=re.sub(r'^(ال|ب|ل|و)','',k) if False else k
        if k in STOP or len(k)<2: continue
        if k=='ai' : continue
        cand.append((m.start(),m.group(0).strip('.'),k))
    for p,lab,k in cand:
        key=k.replace('next.js','nextjs')
        if key in seen:continue
        seen.add(key)
        if k in BRAND: terms.append((wt_at(p),'brand',BRAND[k],lab))
        elif k in LATIN_ICON: terms.append((wt_at(p),'lu',LATIN_ICON[k],lab))
        else:
            first=k.split()[0]
            if first in BRAND: terms.append((wt_at(p),'brand',BRAND[first],lab))
            else: terms.append((wt_at(p),'lu','sparkles' if len(k)>2 else 'tag',lab))
    for key,ic,lab in AR:
        p=full.find(key)
        if p>=0 and lab not in seen:
            seen.add(lab);terms.append((wt_at(p),'lu',ic,lab))
    terms.sort()
    # drop terms too close: min gap .9s
    tt=[]
    for x in terms:
        if tt and x[0]-tt[-1][0]<.9:x=(tt[-1][0]+.9,)+x[1:]
        if x[0]<D-1.2: tt.append(x)
    out[i]=dict(dur=D,words=words,chunks=chunks,terms=tt,bounds=bounds)
    print(i,len(sents),len(sl),len(chunks),[t[3] for t in tt][:8],flush=True)
for k in out:
    out[k]['terms']=[(t[0],t[1],t[2],'7AE2FF' if t[3]=='AE2FF' else t[3]) for t in out[k]['terms']]
json.dump(out,open('timing.json','w'),ensure_ascii=False)
