import json, sys, subprocess, itertools
which = sys.argv[1]  # 30 or 60
VO = {'30': '/downloads/speech-20261204-104647-489e0185.wav', '60': '/downloads/speech-20261204-104704-467d2bd4.wav'}[which]
TOTAL = {'30': 30.0, '60': 60.0}[which]
PH = {
'30': ["شايف الموقع اللي قدامك ده؟","ده فهّمني AI،","منصة تعليمية عربية بنيناها بمساعدة الذكاء الاصطناعي.","تحط الدرس،","وهي تشرحه وتلخصه وتطلعلك بطاقات مذاكرة.","وبعدها تختبر نفسك وتشوف نتيجتك.","والأغرب إن الرحلة كلها بدأت من الموبايل،","من برومبت.","تعالى أوريك الرحلة كاملة."],
'60': ["شايف الموقع اللي قدامك ده؟","ده فهّمني AI،","منصة تعليمية عربية بنيناها بمساعدة الذكاء الاصطناعي.","فيها دروس وأدوات مذاكرة وشرح واختبارات،","زي ما هتشوف بنفسك.","والأغرب إن الرحلة بدأت من الموبايل،","من برومبت.","البرومبت ده ببساطة رسالة بنكتب فيها للذكاء الاصطناعي إحنا عايزين إيه بالظبط.","وبعتناها لأجنت،","وده برنامج ذكاء اصطناعي مش بس بيرد،","ده بينفذ شغل حقيقي:","يكتب الكود ويجربه ويصلح أخطاءه.","بس خلينا نتفق:","ده مش معناه إن المبرمجين بقوا مش مهمين.","هو بيساعدنا نكتب أسرع،","لكن لازم نفهم المطلوب ونراجع ونختبر بنفسنا.","المشروع فكرته بسيطة:","الطالب يدخل درسه في مكان واحد،","ويطلب شرح مبسط أو ملخص أو بطاقات مذاكرة أو أسئلة تدريبية.","هوريك الرحلة كاملة:","من الفكرة والبرومبت، للأدوات، لأول نسخة، لحد النتيجة النهائية."]}[which]
V = 3.0
out = subprocess.run(['ffmpeg','-hide_banner','-i',VO,'-af','silencedetect=noise=-35dB:d=0.15','-f','null','-'],capture_output=True,text=True).stderr
import re
st=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',out)]
du=[float(x) for x in re.findall(r'silence_duration: ([0-9.]+)',out)]
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',VO]))
ps=[(s,s+d) for s,d in zip(st,du) if s>0.3 and s+d<dur-0.2]
lead=0.0
# speech-only axis
n=len(PH); wts=[len(p) for p in PH]; tot=sum(wts)
cum=[sum(wts[:i+1])/tot for i in range(n-1)]
# expected boundary time on raw axis ~ proportional over [0,dur]
exp=[c*dur for c in cum]
best=None
INF=1e18
m=len(ps)
dp=[[INF]*(m+1) for _ in range(n)]; bk=[[None]*(m+1) for _ in range(n)]
for b in range(n-1):
    for j in range(m):
        cost=(ps[j][0]+ (ps[j][1]-ps[j][0])/2-exp[b])**2
        if b==0: dp[b][j]=cost
        else:
            for k in range(j):
                if dp[b-1][k]+cost<dp[b][j]: dp[b][j]=dp[b-1][k]+cost; bk[b][j]=k
if m>=n-1:
    j=min(range(m),key=lambda j:dp[n-2][j]); idx=[]
    for b in range(n-2,-1,-1):
        idx.append(j); j=bk[b][j]
    idx=idx[::-1]
    bnd=[ps[j] for j in idx]
else:
    bnd=[(e,e) for e in exp]
starts=[0.0]+[b[1] for b in bnd]; ends=[b[0] for b in bnd]+[dur]
starts[0]=0.1
ANCH={'30':[0.1,1.87,3.0,7.0,7.6,11.25,13.46,16.45,17.59],'60':[0.1,1.71,2.9,6.6,9.2,10.5,12.7,13.9,18.8,19.8,22.0,23.8,26.1,27.3,29.3,30.7,33.1,34.6,36.4,40.7,42.0]}[which]
starts=ANCH; ends=[x-0.05 for x in ANCH[1:]]+[dur]
ph=[(V+starts[i],V+ends[i]) for i in range(n)]
print('pauses',len(ps),'phrases',n,file=sys.stderr)
for i,p in enumerate(PH): print(i+1,round(ph[i][0],2),round(ph[i][1],2),p,file=sys.stderr)
S=lambda i: ph[i-1][0]  # start of 1-indexed phrase
subs=[[PH[i],ph[i][0]-0.05,min(ph[i][1]+0.25, ph[i+1][0] if i+1<n else 1e9)] for i in range(n)]
subs=[[t.rstrip('،:').rstrip(),a,b] for t,a,b in subs]
CB=[36,88,216]; PA=[244,243,239]; OR=[232,117,53]; IN=[17,18,22]; RD=[216,74,67]; DP_=[24,42,119]
land=('land',[0,0,1600,900],[640,110,1480,583])
def site(start,end,bg,shots,title=None,stk=None,tc=PA):
    return dict(fn='site',start=start,end=end,ctx=dict(bg=bg,shots=shots,title=title,stickers=stk or [],tc=tc))
sc=[dict(fn='hook',start=0,end=V,ctx={})]
if which=='30':
    vo_end=V+dur
    sc.append(site(V,S(4),CB,[('land',[0,0,1600,900],[640,110,1480,583],0,S(4)-V)],'فهّمني AI — واجهة عربية بالكامل',[]))
    sc.append(site(S(4),S(5)+1.4,PA,[('lesson',[0,0,1600,900],[150,20,1250,639],0,9)],'الدرس',[('شرح',620,150,3,CB,PA,1.0),('ملخص',960,150,-3,OR,PA,1.4),('بطاقات',1300,150,3,IN,PA,1.8)],tc=IN))
    sc.append(site(S(5)+1.4,S(6),PA,[('fc1',[300,0,1100,450],[380,20,1010,375],0,0.9),('fc2',[380,20,1010,375],[380,20,1010,375],0.9,9)],'بطاقات مذاكرة',[],tc=IN))
    sc.append(site(S(6),S(7),CB,[('q1',[250,0,1250,562],[330,20,1130,470],0,1.1),('res1',[250,0,1250,562],[330,20,1130,470],1.1,9)],'اختبر نفسك',[('100%',1500,700,-4,OR,PA,1.2)]))
    sc.append(dict(fn='big',start=S(7),end=S(9),ctx=dict(bg=OR,lines=['من الموبايل','من برومبت'],colors=[PA,IN],size=190)))
    sc.append(dict(fn='roadmap',start=S(9),end=vo_end+2.0,ctx=dict(items=['الفكرة والبرومبت','الأدوات','أول نسخة','النتيجة النهائية'],t0=[0.3,0.9,1.5,2.1])))
    t1=vo_end+2.0
    sc.append(site(t1,27.0,PA,[('dash',[0,0,1600,900],[150,90,1180,669],0,2.5)],'النتيجة النهائية',[],tc=IN))
    sc.append(dict(fn='logo',start=27.0,end=30.0,ctx=dict(tag='الرحلة كاملة في الفيديو')))
    whoosh=[S(4),S(5)+1.4,S(6),S(7),S(9),t1,27.0]; impact=[S(6)+1.1+0.3,S(7)+0.2,27.0]
else:
    vo_end=V+dur
    sc.append(site(V,S(4),CB,[('land',[0,0,1600,900],[640,110,1480,583],0,S(4)-V)],'فهّمني AI — واجهة عربية بالكامل',[]))
    sc.append(site(S(4),S(6),PA,[('dash',[0,0,1600,900],[150,90,1180,669],0,2.4),('lesson',[0,0,1600,900],[150,20,1250,639],2.4,9)],'دروس وأدوات مذاكرة',[('شرح',620,150,3,CB,PA,3.0),('ملخص',960,150,-3,OR,PA,3.5),('اختبار',1300,150,3,IN,PA,4.0)],tc=IN))
    sc.append(dict(fn='big',start=S(6),end=S(8),ctx=dict(bg=OR,lines=['من الموبايل','من برومبت'],colors=[PA,IN],size=190)))
    sc.append(dict(fn='prompt',start=S(8),end=S(9),ctx={}))
    sc.append(dict(fn='agent',start=S(9),end=S(13),ctx={}))
    sc.append(dict(fn='review',start=S(13),end=S(17),ctx={}))
    a=S(17); b=S(20); L_=b-a
    sc.append(site(a,b,CB,[('lesson',[0,0,1600,900],[150,20,1250,639],0,L_*0.2),('fc1',[300,0,1100,450],[380,20,1010,375],L_*0.2,L_*0.38),('fc2',[380,20,1010,375],[380,20,1010,375],L_*0.38,L_*0.5),('q5',[250,0,1250,562],[330,20,1130,470],L_*0.5,L_*0.72),('res1',[250,0,1250,562],[330,20,1130,470],L_*0.72,99)],'درس، بطاقات، اختبار',[('100%',1500,700,-4,OR,PA,L_*0.72+0.3)]))
    sc.append(dict(fn='roadmap',start=b,end=vo_end+1.0,ctx=dict(items=['الفكرة والبرومبت','الأدوات','أول نسخة','النتيجة النهائية'],t0=[(ph[20][0]-b)+x for x in (0.1,1.2,2.4,3.4)] if False else [1.4,3.4,4.9,6.4])))
    t1=vo_end+1.0
    sc.append(site(t1,55.0,PA,[('dash',[0,0,1600,900],[150,90,1180,669],0,3.5)],'النتيجة النهائية',[],tc=IN))
    sc.append(dict(fn='logo',start=55.0,end=60.0,ctx=dict(tag='الرحلة كاملة في الفيديو')))
    whoosh=[S(4),S(6),S(8),S(9),S(13),S(17),b,t1,55.0]; impact=[a+L_*0.72+0.3,55.0]
for i,s in enumerate(sc):
    if i+1<len(sc): s['end']=sc[i+1]['start']
sc[-1]['end']=TOTAL
json.dump(dict(scenes=sc,subs=subs,total=TOTAL),open(f'/downloads/v3/timeline{which}.json','w'),ensure_ascii=False)
json.dump(dict(whoosh=whoosh,impact=impact,V=V),open(f'/downloads/v3/audio{which}.json','w'))
for s in sc: print(s['fn'],round(s['start'],2),round(s['end'],2),file=sys.stderr)
