import json,sys,glob,os,base64
d=sys.argv[1]
order=["grill-at-the-estates","pool-bar","balance","balche","cafe-del-lago","chiringuito","la-cantina","ola-mulata","samba","sweet-paris","sky-garden","tacos-break","the-green-table","par-break","salum","bistro-bleu","gong","puerto-manjar","quinto","the-burger","tramonto","brezza","tres-aromas","pool-bars","grand-vista-bar","library-bar","blue-nautique-bar","luxxe-bar","grand-lobby-bar","santuario","brio","spatium","spa-at-the-estates","vidanta-vallarta-course","the-nayar-course","the-lakes-course","par-tee-zone","cirque-du-soleil-ludo"]
key=lambda f:os.path.basename(f)[:-5]
files=sorted(glob.glob(os.path.join(d,"*.json")),key=lambda f:(order.index(key(f)) if key(f) in order else 99,f))
import re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from bgs import all_bgs
BG=all_bgs()
DAYS=['sunday','monday','tuesday','wednesday','thursday','friday','saturday']
def tm(x):
    x=x.replace('(noon)','').strip(); m=re.match(r'(\d+)(?::(\d+))?\s*(am|pm)',x)
    h=int(m[1])%12+(12 if m[3]=='pm' else 0); return h*60+int(m[2] or 0)
def hours(info):
    out=[];hh=[]
    for l in info.split('\n'):
        L=l.lower()
        m=re.search(r'(\d[\d:]*\s*[ap]m(?: \(noon\))?) to (\d[\d:]*\s*[ap]m(?: \(noon\))?)',L)
        if not m: continue
        o,c=tm(m[1]),tm(m[2]); c=c if c>o else c+1440
        dm=re.match(r'(\w+day) to (\w+day)',L)
        days=list(range(7)) if not dm else [i%7 for i in range(DAYS.index(dm[1]),DAYS.index(dm[2])+(7 if DAYS.index(dm[2])<DAYS.index(dm[1]) else 0)+1)]
        if L.startswith('happy hour'):
            hh.append([days,o,c]); m2=re.findall(r'(\d[\d:]*\s*[ap]m) to (\d[\d:]*\s*[ap]m)',L)
            hh=[[days,tm(a),tm(b)] for a,b in m2]
        else: out.append([days,o,c])
    return out,hh
data=[]
for f in files:
    r=json.load(open(f)); lg=os.path.join(d,"logos",key(f)+".svg")
    if os.path.exists(lg): r["logo"]="data:image/svg+xml;base64,"+base64.b64encode(open(lg,"rb").read()).decode()
    r['key']=key(f)
    if key(f) in BG: r['bg']=BG[key(f)]
    r['hours'],r['hh']=hours(r.get('info',''))
    if not r['hours']: print('NO HOURS',key(f))
    data.append(r)
data.sort(key=lambda r:{"fine":1,"bar":2,"spa":3,"golf":4,"show":5}.get(r.get("category"),0))
PB=[r for r in data if r["key"]=="pool-bars"]
for r in data:
    if PB and "Happy Hour menus served here" in r.get("info","") and not r.get("hh"): r["hh"]=PB[0]["hh"]
t=open(os.path.join(d,"template.html")).read()
js=json.dumps(data,ensure_ascii=False).replace("</","<\\/")
md=json.dumps(json.load(open(os.environ.get("MAPDATA") or os.path.join(os.path.dirname(os.path.abspath(__file__)),"mapsrc","mapdata.json"))),ensure_ascii=False)
open(os.path.join(d,"index.html"),"w").write(t.replace("/*DATA*/[]",js).replace("/*MAP*/{}",md).replace("/*MENUBG*/",__import__("menubg").css()))
print(len(data),"venues",sum(len(s["items"]) for r in data for m in r["menus"] for s in m["sections"]),"items")
