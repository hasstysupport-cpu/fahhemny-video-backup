import subprocess,json,time,urllib.request,websocket,sys
ch=subprocess.Popen(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--window-size=1280,720','--remote-debugging-port=9334','--user-data-dir=/tmp/rec/prof2','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for _ in range(50):
    try: tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9334/json'));break
    except Exception: time.sleep(.2)
ws=websocket.create_connection([t for t in tabs if t['type']=='page'][0]['webSocketDebuggerUrl'],max_size=None);i=0
def call(m,**p):
    global i;i+=1;ws.send(json.dumps(dict(id=i,method=m,params=p)))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==i:return r.get('result',{})
def ev(e):return call('Runtime.evaluate',expression=e,returnByValue=True)['result'].get('value')
call('Emulation.setDeviceMetricsOverride',width=1280,height=720,deviceScaleFactor=1,mobile=False)
call('Page.navigate',url='https://fahmni-mcv-ai.vercel.app/');time.sleep(3)
print(ev("JSON.stringify([...document.querySelectorAll('a,button')].map(e=>[e.tagName,e.innerText.trim().slice(0,30),e.getAttribute('href')]).slice(0,25))"))
call('Page.navigate',url='https://fahmni-mcv-ai.vercel.app/login');time.sleep(3)
print(ev("location.href"))
print(ev("JSON.stringify([...document.querySelectorAll('input,button,a')].map(e=>[e.tagName,e.type,e.name,e.innerText.trim().slice(0,30),e.getAttribute('href')]))"))
r=call('Page.captureScreenshot',format='png');open('login.png','wb').write(__import__('base64').b64decode(r['data']))
ch.terminate()
