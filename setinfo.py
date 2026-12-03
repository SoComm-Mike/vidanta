import json,sys
f,lines=sys.argv[1],sys.argv[2]
d=json.load(open(f))
old=d.get("info","")
keep=[x for x in old.split("\n") if x and ("served here" in x or x in ("A taste of Asia","Latin American seafood","Charcoal cuisine","Italian restaurant","Mediterranean cuisine","Snacks and drinks","Bar & lounge"))]
# split combined "X. Pool Bar..." lines
fixed=[]
for x in keep:
  if ". " in x and "served here" in x and not x.startswith(("Pool","Happy")):
    a,b=x.split(". ",1); fixed+= [a,b]
  else: fixed.append(x)
d["info"]="\n".join([l for l in lines.split("|") if l]+fixed)
json.dump(d,open(f,"w"),ensure_ascii=False,indent=1)
print(d["info"])
