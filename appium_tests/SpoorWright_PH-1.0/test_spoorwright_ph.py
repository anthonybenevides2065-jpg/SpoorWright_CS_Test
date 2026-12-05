import sys, json, threading, http.server
sys.path.insert(0, '.')
import spoorwright_ph as ph

def screen(extra=''):
    return '''<?xml version="1.0" encoding="UTF-8"?><hierarchy index="0" class="hierarchy" rotation="0">
<android.widget.FrameLayout index="0" package="com.shop" class="android.widget.FrameLayout" text="" resource-id="" clickable="false" enabled="true" displayed="true" bounds="[0,0][1080,2400]">
<android.widget.EditText index="0" package="com.shop" class="android.widget.EditText" text="secret-typed" hint="User name" resource-id="com.shop:id/user" clickable="true" enabled="true" displayed="true" bounds="[10,10][500,100]"/>
<android.widget.EditText index="1" package="com.shop" class="android.widget.EditText" text="pw123" password="true" resource-id="com.shop:id/pw" clickable="true" enabled="true" displayed="true" bounds="[10,110][500,200]"/>
<android.widget.Button index="2" package="com.shop" class="android.widget.Button" text="Login" content-desc="login_button" resource-id="com.shop:id/login" clickable="true" enabled="true" displayed="true" bounds="[10,210][500,300]"/>
<android.widget.Button index="3" class="android.widget.Button" text="OK" clickable="true" enabled="true" displayed="true" bounds="[0,0][1,1]"/>
<android.widget.Button index="4" class="android.widget.Button" text="OK" clickable="true" enabled="true" displayed="true" bounds="[0,0][1,1]"/>
<android.widget.ImageView index="5" class="android.widget.ImageView" clickable="true" enabled="true" displayed="true" bounds="[0,0][2,2]"/>
<android.widget.TextView index="6" class="android.widget.TextView" text="Welcome" clickable="false" enabled="true" displayed="true"/>
<android.widget.TextView index="7" class="android.widget.TextView" text="Forgot" resource-id="com.shop:id/forgot" clickable="true" enabled="true" displayed="true"/>
<android.widget.TextView index="8" class="android.widget.TextView" text="Forgot" resource-id="com.shop:id/forgot" clickable="true" enabled="true" displayed="true"/>
''' + extra + '</android.widget.FrameLayout></hierarchy>'

MENU='<android.widget.Button class="android.widget.Button" text="Menu item" resource-id="com.shop:id/mi" clickable="true" enabled="true" displayed="true"/>'
TOAST='<android.widget.TextView class="android.widget.TextView" text="Saved!" content-desc="toast" clickable="true" enabled="true" displayed="true"/>'
LATE='<android.widget.Button class="android.widget.Button" text="Late" resource-id="com.shop:id/late" clickable="true" enabled="true" displayed="true"/>'

# parse + locators
nodes=ph.parse_source(screen())
w=ph.Watch(); w.feed(0,nodes); w.lock(0)
r=ph.build_report(w,'', 'test')
print(r)
assert 'secret-typed' not in r and 'pw123' not in r

# verify every XPATH locator finds that very element (ElementTree handles these simple forms)
import re, xml.etree.ElementTree as ET
root=ET.fromstring(screen()); els=[e for e in root.iter() if e.tag!='hierarchy']
bad=0
for n in nodes:
    if not n.is_interactive(): continue
    loc=ph.best_locator(n,nodes)
    if loc['by']!='XPATH': continue
    m=re.match(r'^\((.*)\)\[(\d+)\]$',loc['value'])
    path='.'+m.group(1); found=ET.fromstring(screen()).findall(path); idx=int(m.group(2))-1
    ok = found[idx] is not None and found[idx].attrib==n.attrs
    bad+= (not ok)
print('xpath locators resolving to the right element:', 'all' if not bad else bad)

# live capture through a fake Appium server over real HTTP, fake clock
script=[]   # (screen xml) per reading index
calls={'n':0,'deleted':False,'created':False}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def _send(self,obj):
        b=json.dumps(obj).encode(); self.send_response(200); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        self.rfile.read(int(self.headers.get('Content-Length',0))); calls['created']=True; self._send({'value':{'sessionId':'abc','capabilities':{}}})
    def do_GET(self):
        i=min(calls['n'],len(script)-1); calls['n']+=1; self._send({'value':script[i]})
    def do_DELETE(self): calls['deleted']=True; self._send({'value':None})
srv=http.server.HTTPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
url='http://127.0.0.1:%d'%srv.server_port

# readings every 1 s: t0 start. menu appears at t=5 (after marker at t=4.5), toast t=8..9, late button t=12 on, ends steady
for t in range(0,40):
    extra=''
    if t>=5 and t<30: extra+=MENU
    if t in (8,9): extra+=TOAST
    if t>=12: extra+=LATE
    script.append(screen(extra))
clock={'t':0.0}
def sleep(s): clock['t']+=s
w=ph.Watch()
c=ph.Client(url,{'platformName':'Android'})
w.add_marker(4.5,'tapped Menu')
note=ph.run_capture(c,w,capture=15,steady=10,cap=60,poll=1,clock=lambda:clock['t'],sleep=sleep,log=lambda *a:None)
c.close()
print('session created/deleted:',calls['created'],calls['deleted'])
print('note:',note)
rep=ph.build_report(w,note,url,15)
for line in rep.split('\n'):
    if line.startswith(('Watched','Listed')) or line.startswith('  [') : print(line)
kinds={ph.trim(r['node'].name(),20):w.behavior(r) for r in w.records.values()}
print(kinds)
assert kinds['Menu item']=='triggered' and kinds['Saved!' if 'Saved!' in kinds else 'toast']=='comes' and kinds['Late']=='steady'
print('PASS')
