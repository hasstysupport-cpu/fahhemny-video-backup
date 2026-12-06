import subprocess,json,time,base64,os,sys,urllib.request,shutil
import websocket
W,H=1280,720;URL='https://fahmni-mcv-ai.vercel.app'
EM=os.environ['EM'];PW=os.environ['PW']
shutil.rmtree('/tmp/rec/prof3',ignore_errors=True)
chrome=subprocess.Popen(['google-chrome','--headless=new','--no-sandbox','--disable-gpu',f'--window-size={W},{H}','--remote-debugging-port=9335','--hide-scrollbars','--user-data-dir=/tmp/rec/prof3','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for _ in range(50):
    try: tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9335/json'));break
    except Exception: time.sleep(.2)
ws=websocket.create_connection([t for t in tabs if t['type']=='page'][0]['webSocketDebuggerUrl'],max_size=None);mid=0
def call(m,**p):
    global mid;mid+=1;ws.send(json.dumps(dict(id=mid,method=m,params=p)))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==mid:return r.get('result',{})
def ev(e):return call('Runtime.evaluate',expression=e,returnByValue=True)['result'].get('value')
call('Emulation.setDeviceMetricsOverride',width=W,height=H,deviceScaleFactor=1,mobile=False);call('Page.enable')
call('Page.navigate',url=URL);time.sleep(3.5)
frames=[];log=[];t0=time.time();cur=[W*0.5,H*0.8]
def snap():
    r=call('Page.captureScreenshot',format='jpeg',quality=82);frames.append((time.time()-t0,base64.b64decode(r['data'])))
def mouse(t,x,y,**k):call('Input.dispatchMouseEvent',type=t,x=x,y=y,**k)
def idle(s):
    e=time.time()+s
    while time.time()<e:snap()
def pos(js):
    return json.loads(ev("(()=>{const e="+js+";e.scrollIntoView({block:'center'});const b=e.getBoundingClientRect();return JSON.stringify([b.x+b.width/2,b.y+b.height/2])})()"))
def move(tx,ty,dur):
    sx,sy=cur;s=time.time()
    while True:
        u=min(1,(time.time()-s)/dur);k=u*u*(3-2*u);x=sx+(tx-sx)*k;y=sy+(ty-sy)*k
        mouse('mouseMoved',x,y);log.append((time.time()-t0,x,y,None));snap()
        if u>=1:break
    cur[0],cur[1]=tx,ty
def click():
    x,y=cur;log.append((time.time()-t0,x,y,'click'));mouse('mousePressed',x,y,button='left',clickCount=1);snap();mouse('mouseReleased',x,y,button='left',clickCount=1)
def typ(t,gap=0.16):
    for ch in t:
        call('Input.insertText',text=ch);log.append((time.time()-t0,cur[0],cur[1],'key'));idle(gap)
def goto(js,dur=1.6,pause=0.8):
    x,y=pos(js);idle(0.2);move(x,y,dur);idle(pause)

# unrecorded login
call('Page.navigate',url=URL+'/login');time.sleep(3)
ev("document.querySelector('input[type=email]').focus()");call('Input.insertText',text=EM)
ev("document.querySelector('input[type=password]').focus()");call('Input.insertText',text=PW)
ev("document.querySelector('button[type=submit]').click()")
for _ in range(80):
    time.sleep(0.25)
    if ev("location.pathname")=='/dashboard' and ev("!!document.querySelector('a[href=\"/dashboard/lessons\"]')"):break
time.sleep(2.5)
frames.clear();log.clear();t0=time.time();cur[0],cur[1]=W*0.5,H*0.9
def wheel(dy,steps=10,gap=0.07):
    for _ in range(steps):
        call('Input.dispatchMouseEvent',type='mouseWheel',x=cur[0],y=cur[1],deltaX=0,deltaY=dy);log.append((time.time()-t0,cur[0],cur[1],None));idle(gap)
def link(sub,exact=False):
    return "[...document.querySelectorAll('a')].find(a=>"+("a.getAttribute('href')=='%s'"%sub if exact else "(a.getAttribute('href')||'').includes('%s')"%sub)+" && a.offsetParent!==null)"
def go(sub,exact=False,dur=1.5):
    goto(link(sub,exact),dur,0.7);p0=ev("location.pathname");click();idle(0.3)
    for _ in range(60):
        snap()
        if ev("location.pathname")!=p0:break
    idle(1.8)
idle(1.5)
go('/dashboard/lessons/0')
wheel(60,10);idle(0.8);wheel(-60,10);idle(0.6)
go('/dashboard/flashcards',True)
wheel(70,8);idle(0.8);wheel(-70,8);idle(0.5)
go('/dashboard/quizzes',True)
idle(0.8)
go('/result/')
wheel(80,10);idle(0.8);wheel(-80,10);idle(0.5)
go('/dashboard/ai',True)
idle(2.0)
print('end path',ev("location.pathname"))
T=time.time()-t0
os.makedirs('fr4',exist_ok=True)
for f in os.listdir('fr4'):os.remove('fr4/'+f)
for i,(t,b) in enumerate(frames):open(f'fr4/{i:05d}.jpg','wb').write(b)
json.dump(dict(log=log,T=T,ts=[f[0] for f in frames]),open('log4.json','w'))
print('frames',len(frames),round(T,1))
chrome.terminate();time.sleep(1);shutil.rmtree('/tmp/rec/prof3',ignore_errors=True)
