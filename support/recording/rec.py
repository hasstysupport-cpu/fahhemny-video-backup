import subprocess,json,time,base64,io,math,os,sys,urllib.request,threading
import websocket
from PIL import Image,ImageDraw
W,H=1280,720
chrome=subprocess.Popen(['google-chrome','--headless=new','--no-sandbox','--disable-gpu',f'--window-size={W},{H}','--remote-debugging-port=9333','--hide-scrollbars','--user-data-dir=/tmp/rec/prof','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for _ in range(50):
    try: tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9333/json'));break
    except Exception: time.sleep(0.2)
ws=websocket.create_connection([t for t in tabs if t['type']=='page'][0]['webSocketDebuggerUrl'],max_size=None)
mid=0
def call(m,**p):
    global mid;mid+=1;ws.send(json.dumps(dict(id=mid,method=m,params=p)))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==mid:return r.get('result',{})
call('Emulation.setDeviceMetricsOverride',width=W,height=H,deviceScaleFactor=1,mobile=False)
call('Page.enable');call('Page.navigate',url=sys.argv[1]);time.sleep(3)
def rect(sel):
    r=call('Runtime.evaluate',expression=f"(()=>{{const e=document.querySelector('{sel}');const b=e.getBoundingClientRect();return JSON.stringify([b.x+b.width/2,b.y+b.height/2])}})()",returnByValue=True)
    return json.loads(r['result']['value'])
frames=[];log=[]  # log of (t,x,y,event)
t0=time.time();cur=[W*0.8,H*0.9]
def snap():
    r=call('Page.captureScreenshot',format='jpeg',quality=80)
    frames.append((time.time()-t0,base64.b64decode(r['data'])))
def mouse(type_,x,y,**k):
    call('Input.dispatchMouseEvent',type=type_,x=x,y=y,**k)
def idle(sec):
    e=time.time()+sec
    while time.time()<e: snap()
def move(tx,ty,dur):
    sx,sy=cur;s=time.time()
    while True:
        u=min(1,(time.time()-s)/dur);k=u*u*(3-2*u)
        x=sx+(tx-sx)*k;y=sy+(ty-sy)*k;mouse('mouseMoved',x,y);log.append((time.time()-t0,x,y,None));snap()
        if u>=1:break
    cur[0],cur[1]=tx,ty
def click(x,y):
    log.append((time.time()-t0,x,y,'click'))
    mouse('mousePressed',x,y,button='left',clickCount=1);snap();mouse('mouseReleased',x,y,button='left',clickCount=1)
def typ(text,gap=0.22):
    for ch in text:
        call('Input.insertText',text=ch);log.append((time.time()-t0,cur[0],cur[1],'key'));idle(gap)
idle(1.0)
x,y=rect('input[name=custname]');move(x,y,1.8);idle(0.7);click(x,y);idle(0.5)
typ('Ahmed');idle(0.8)
bx,by=rect('button');move(bx,by,1.5);idle(0.9);click(bx,by);idle(3.0)
call('Page.stopLoading') if False else None
T=time.time()-t0
json.dump(dict(log=log,T=T,n=len(frames),ts=[f[0] for f in frames]),open('log.json','w'))
os.makedirs('fr',exist_ok=True)
for i,(t,b) in enumerate(frames): open(f'fr/{i:05d}.jpg','wb').write(b)
print('frames',len(frames),'T',round(T,1),'fps',round(len(frames)/T,1))
chrome.terminate()
