# Build the Casa Brisa demo from the live Vidanta template, then copy it into the demo repo.
# Usage: python3 demo/build_demo.py /home/claude/demo/docs
import os,sys,json,re,shutil,subprocess,tempfile,base64,hashlib,urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);sys.path.insert(0,HERE);sys.path.insert(0,ROOT)
import venues,mapdemo,art
from bgs import V as BGV,make
OUT=sys.argv[1]
t=open(os.path.join(ROOT,'vidanta','template.html')).read()
def R(a,b,n=1):
    global t
    c=t.count(a);assert c==n,(c,a[:90]);t=t.replace(a,b)
def png(svg,w,path):
    f=tempfile.NamedTemporaryFile('w',suffix='.svg',delete=False);f.write(svg);f.close()
    subprocess.run(['rsvg-convert','-w',str(w),f.name,'-o',path],check=True)

# --- head, storage and theme ---
R('<title>Vidanta Resort Guide</title>','<title>Casa Brisa Resort Guide (demo)</title>')
R('<meta name="theme-color" content="#0b5f68">','<meta name="theme-color" content="#0c0c0e">')
R('content="Vidanta">','content="Casa Brisa">')
t=t.replace("'vid.","'brisa.")
R('--sea:#0b5f68;--sea2:light-dark(#0b5f68,#0f3e44);--sand:light-dark(#f5ecdb,#16302f);--line:light-dark(#e6ddcb,#24413f);',
  '--sea:light-dark(#0c0c0e,#b4ff39);--onsea:light-dark(#ffffff,#0c0c0e);--sea2:light-dark(#0c0c0e,#1c1c20);--sand:light-dark(#f2f2ec,#17171a);--line:light-dark(#e2e2da,#2a2a2e);')
R("--bg:light-dark(#ffffff,#0b1d20);--ink:light-dark(#122a2c,#e8efe9);--mute:light-dark(#5b6f70,#9db3b1);",
  "--bg:light-dark(#ffffff,#0c0c0e);--ink:light-dark(#0c0c0e,#f2f2ee);--mute:light-dark(#5c5c62,#a6a6ab);")
R("--coral:light-dark(#e2492d,#ff7a5c);--chip:light-dark(#ffffff,#122b2d)}",
  "--coral:light-dark(#3d6e00,#b4ff39);--oncoral:light-dark(#ffffff,#0c0c0e);--chip:light-dark(#ffffff,#17171a)}")
# text on --sea / --coral fills follows the fill (lime fills get dark text in dark mode)
def fix(m):
    r=m.group(0)
    if 'background:var(--sea)' in r: r=r.replace('color:#fff','color:var(--onsea)')
    if 'background:var(--coral)' in r: r=r.replace('color:#fff','color:var(--oncoral)')
    return r
t=re.sub(r'[^{}<>]*\{[^{}]*background:var\(--(?:sea|coral)\)[^{}]*\}',fix,t)
R('#tabbar .tc{min-width:26px;height:26px;border-radius:13px;background:#fff;color:var(--sea);','#tabbar .tc{min-width:26px;height:26px;border-radius:13px;background:var(--onsea);color:var(--sea);')
t=t.replace('light-dark(var(--sea),#7fd3cf)','var(--sea)')
R('.hnext .pv{color:#fff;font-size:19px;text-decoration-color:rgba(255,255,255,.4)}','.hnext .pv{color:inherit;font-size:19px;text-decoration-color:currentColor}')
R('.hnext .hwarn{margin-top:4px;font-weight:600;color:#ffd36a}','.hnext .hwarn{margin-top:4px;font-weight:600;color:light-dark(#ffd36a,#6b3a00)}')
# header picture: SoComm sunset instead of the resort photo
m=re.search(r'url\("data:image/jpeg;base64,[^"]*"\) center 55%/cover no-repeat',t);assert m
hp=os.path.join(tempfile.gettempdir(),'brisa-hero.jpg');png(art.hero(),1600,hp.replace('.jpg','.png'))
from PIL import Image
Image.open(hp.replace('.jpg','.png')).convert('RGB').save(hp,quality=82)
t=t[:m.start()]+'url("data:image/jpeg;base64,'+base64.b64encode(open(hp,'rb').read()).decode()+'") center 60%/cover no-repeat'+t[m.end():]
R('.hero{position:relative;color:#fff;overflow:hidden;background:#0b5f68 ','.hero{position:relative;color:#fff;overflow:hidden;background:#0c0c0e ')
R('background:linear-gradient(180deg,rgba(4,40,48,.25),rgba(4,40,48,.55))','background:linear-gradient(180deg,rgba(0,0,0,.15),rgba(0,0,0,.5))')
R('<span class="w1">Vidanta</span><span class="w2">Nuevo Vallarta</span>','<span class="w1">Casa Brisa</span><span class="w2">Resort &amp; Spa</span>')
R(".hero .w1{font:600 clamp(40px,9vw,68px)/1 Fraunces,Georgia,serif;letter-spacing:.14em;",".hero .w1{font:400 clamp(44px,11vw,76px)/1 'Bebas Neue',Inter,sans-serif;letter-spacing:.1em;")
R('<p class="kicker"><span>Resort Guide</span></p>','<p class="kicker"><span>Resort Guide</span></p><p class="demotag">Demo · sample data</p>')
R('</style>','.demotag{margin:10px 0 0;padding:4px 12px;border-radius:999px;background:#b4ff39;color:#0c0c0e;font:700 11px/1.4 Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase}\n.hdemo{margin:0 0 6px;font:700 11px/1.4 Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}\n.drdemo{margin:0 0 14px;padding:12px 14px;border-radius:12px;background:var(--sand);font-size:14px}\n.drdemo button{margin-top:8px}\n</style>')

# --- resort specifics ---
t=re.sub(r"const TOWERS=\[\['P','Grand Luxxe Punta'\].*?\]\];\n","",t,count=1,flags=re.S);assert "Grand Luxxe Punta" not in t
R("function towerName(){","const TOWERS=[['1','Brisa Tower 1'],['2','Brisa Tower 2'],['3','Brisa Tower 3'],['V','Garden Villas']];\nfunction towerName(){")
R("tower:store.get('tower','')","tower:store.get('tower','2')")
R('alt="Illustrated map of Vidanta Nuevo Vallarta"','alt="Illustrated map of the Casa Brisa demo resort"')
R("function xmasOn(){","function xmasOn(){return false;")
R("function nightSVG(){","function nightSVG(){return'';")  # the night lights sit on the Vidanta photo's palms; the demo header has none
R("Tickets are sold by Cirque du Soleil. Prices and times change, so check the ticket page for your dates.","Prices and times change, so check before you go.")

# --- demo mode: nothing syncs, group items live on this phone ---
R("const DATA = /*DATA*/[];","const DEMO=true;\nconst DATA = /*DATA*/[];")
R("const DBURL='https://vidanta-guide-default-rtdb.firebaseio.com';","const DBURL='';")
R("const CHECK_RATE=18.30;","const CHECK_RATE=null;")
R("const AUTO_GROUP='r95-bq7';","const AUTO_GROUP='';")
R("function GH(){return!!(DBURL&&GR&&GR.code)}","function GH(){return DEMO||!!(DBURL&&GR&&GR.code)}\nif(DEMO)GR={code:'demo'};")
R("function grOp(u){GOUT.push(","function grOp(u){if(DEMO){Object.entries(u).forEach(([p,x])=>setPath(GSV,p,x));store.set('grsv',GSV);planRefresh();return}GOUT.push(")
R("function grStart(){if(!GH())return;","function grStart(){if(!GH()||DEMO)return;")
R("if(!store.get('welcomed',false)&&!store.get('towerAsked',false)","if(!DEMO&&!store.get('welcomed',false)&&!store.get('towerAsked',false)")
R('let h=`<p class="hkick">${esc(dayLbl(d))}','let h=`<p class="hdemo">Casa Brisa demo · sample data</p><p class="hkick">${esc(dayLbl(d))}')
R('<button class="x" id="drx" aria-label="Close menu">×</button></div>',
  '<button class="x" id="drx" aria-label="Close menu">×</button></div><div class="drdemo"><b>This is a demo.</b> Casa Brisa is a made-up resort and everything here is sample data. In the real app, tabs and group plans sync between phones. Here they stay on this phone.<br><button class="golink" onclick="demoReset()">Reset the sample data</button></div>')

# sample tab, trip spending and calendar, dated from today
FL={}
for k,r in venues.V.items():
    for mm in r['menus']:
        for s in mm['sections']:
            for i in s['items']:FL[(k,i['name'])]='|'.join([k,mm['meal'],s['name'],i['name'],i.get('size','')]),i['price'],r['name']
def ti(k,n,q=1):
    id_,p,v=FL[(k,n)];return{"id":id_,"o":"","p":p,"n":n,"v":v,"q":q}
TABS=[ti('pool-bars','Piña Colada',2),ti('la-palapa','Guacamole and Chips'),ti('la-palapa','Fish Tacos')]
def lg(dd,tm,items):
    sub=sum(x['p']*x['q'] for x in items);v=', '.join(dict.fromkeys(x['v'] for x in items))
    return{"_d":dd,"t":tm,"v":v,"n":sum(x['q'] for x in items),"sub":sub,"tip":0,"tot":sub,"it":[{k:x[k] for k in('n','o','q','p','v')} for x in items]}
LOGS=[lg(-1,'9:10am',[ti('cafe-brisa','Chilaquiles Verdes'),ti('cafe-brisa','Café de Olla',2)]),lg(-1,'8:40pm',[ti('el-muelle','Al Pastor',4),ti('el-muelle','Gobernador',2),ti('el-muelle','Michelada',2)])]
def pl(dd,v,slot,time,who='',n='',note='',res=False):return{"_d":dd,"v":v,"slot":slot,"time":time,"who":who,"n":n,"note":note,"res":res,"fid":""}
GROUP=[dict(pl(0,'atardecer','x','17:30','Ana','6','Sunset drinks'),votes={'d-ana':'Ana','d-sam':'Sam'}),dict(pl(0,'marea','d','19:30','Diego','8',"Ana's birthday dinner",True),votes={'d-diego':'Diego','d-ana':'Ana','d-sam':'Sam','d-luis':'Luis'}),pl(1,'brisa-links','o','08:10','Sam','4','Meet at the Pro Shop',True),
 pl(1,'noche-de-fuego','o','20:30','Ana','6','',True),pl(2,'fuego','d','19:00','Diego','10'),pl(3,'la-palapa','l','13:00','Sam','','Pool day')]
MINE=[pl(0,'cafe-brisa','b','08:30'),pl(1,'spa-brisa','o','15:00','','2','Couples massage',True),pl(2,'el-muelle','l','13:30')]
seed=json.dumps({"tab":TABS,"log":LOGS,"group":GROUP,"mine":MINE},ensure_ascii=False)
DS='''
function demoDay(n){const t=Date.parse(resortDate());return new Date(t+n*864e5).toISOString().slice(0,10)}
function demoReset(){try{Object.keys(localStorage).filter(k=>k.startsWith('brisa.')).forEach(k=>localStorage.removeItem(k))}catch(e){}location.reload()}
function demoSeed(){if(store.get('seeded',0)==3)return;const S=__SEED__;
 TAB.items=S.tab.map(x=>Object.assign({},x));tabSave();
 S.log.forEach(e=>{const c=Object.assign({},e);c.d=demoDay(e._d);delete c._d;LOG.push(c)});logSave();
 const mk=(x,i,did)=>{const c=Object.assign({},x,{day:demoDay(x._d),did,ts:Date.now()-i*6e5});delete c._d;return c};
 const gp={};S.group.forEach((x,i)=>gp['demo-g'+i]=mk(x,i,'demo-'+x.who));GSV={plan:gp};store.set('grsv',GSV);
 const mp={};S.mine.forEach((x,i)=>mp['demo-m'+i]=mk(x,i,DID));store.set('planl',mp);
 store.set('credit',{a:400,c:'USD'});store.set('welcomed',true);store.set('towerAsked',true);store.set('seeded',3)}
'''.replace('__SEED__',seed)
R("if(SH())syStart();if(GH())grStart();render();",DS+"demoSeed();if(SH())syStart();if(GH())grStart();render();")
R("const TRIP=['2026-12-06','2026-12-13'];","const TRIP=(()=>{const t=Date.parse(resortDate());const f=x=>new Date(t+x*864e5).toISOString().slice(0,10);return[f(-1),f(5)]})();")

# any remaining resort name in text
for a,b in [('Vidanta Resort Guide','Casa Brisa Resort Guide'),('Vidanta Nuevo Vallarta','Casa Brisa'),('Vidanta Vallarta','Casa Brisa'),('Vidanta Golf Academy','Golf Academy'),('Vidanta','Casa Brisa')]:t=t.replace(a,b)
t=t.replace('VIDANTA','the name');left=re.findall(r'.{30}(?:vidanta|Grand Luxxe|Mayan Palace|The Estates|LUDÕ|Cirque)',t,re.I);assert not left,left

# --- data, map and build ---
W=tempfile.mkdtemp();os.makedirs(os.path.join(W,'logos'))
STY={'cafe-brisa':'cafe-del-lago','la-palapa':'balche','el-muelle':'tacos-break','marea':'puerto-manjar','fuego':'quinto','sakura-bay':'gong','trattoria-luna':'tramonto','dulce':'sweet-paris',
 'pool-bars':'pool-bars','atardecer':'grand-vista-bar','lobby-bar':'luxxe-bar','spa-brisa':'spatium','brisa-links':'vidanta-vallarta-course','noche-de-fuego':'santuario'}
keys=list(BGV)
for k,r in venues.V.items():
    r=dict(r);svg=make(k,seed=keys.index(STY[k])*7+3,**BGV[STY[k]]);r['bg']="data:image/svg+xml,"+urllib.parse.quote(svg.replace('"',"'"),safe=" =/:;,.-()'")
    json.dump(r,open(os.path.join(W,k+'.json'),'w'),ensure_ascii=False)
open(os.path.join(W,'template.html'),'w').write(t)
MJ=os.path.join(tempfile.mkdtemp(),'map.json');json.dump(mapdemo.data(),open(MJ,'w'))
subprocess.run([sys.executable,os.path.join(ROOT,'build.py'),W],check=True,env=dict(os.environ,MAPDATA=MJ))
page=open(os.path.join(W,'index.html')).read()
B=hashlib.sha256(page.encode()).hexdigest()[:12];page=page.replace("const BUILD='__BUILD__'",f"const BUILD='{B}'")
os.makedirs(os.path.join(OUT,'icons'),exist_ok=True)
open(os.path.join(OUT,'index.html'),'w').write(page)
open(os.path.join(OUT,'version.json'),'w').write(json.dumps({"v":B})+'\n')
png(mapdemo.svg(),3000,os.path.join(W,'map.png'));Image.open(os.path.join(W,'map.png')).convert('RGB').save(os.path.join(OUT,'map.jpg'),quality=84)
for n,w in [('icon-180',180),('icon-192',192),('icon-512',512),('favicon-32',32)]:png(art.icon(),w,os.path.join(OUT,'icons',n+'.png'))
sw=open(os.path.join(ROOT,'vidanta','web','sw.js')).read()
sw=sw.replace("const V='vidanta-v3'","const V='brisa-v1'").replace("startsWith('vidanta-')","startsWith('brisa-')")
assert "brisa-v1" in sw and "startsWith('brisa-')" in sw
open(os.path.join(OUT,'sw.js'),'w').write(sw)
json.dump({"name":"Casa Brisa Resort Guide (demo)","short_name":"Casa Brisa","description":"A demo of a resort guest app by SoComm, with a made-up resort and sample data.","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#0c0c0e","theme_color":"#0c0c0e",
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(os.path.join(OUT,'manifest.webmanifest'),'w'),indent=1)
print('built',B,len(page))
