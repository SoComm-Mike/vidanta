import os
import re,collections,json
K={
"P":"Grand Luxxe Punta","1":"Grand Luxxe Tower 1","2":"Grand Luxxe Tower 2","3":"Grand Luxxe Tower 3","4":"Grand Luxxe Tower 4","5":"Grand Luxxe Tower 5","6":"Grand Luxxe Tower 6","R":"Grand Luxxe Residence","7":"The Grand Bliss","8":"The Grand Mayan | Copan","9":"The Grand Mayan | Tikal","10":"The Grand Mayan | Muyil","11":"Mayan Palace","12":"The Estates","13":"Empire Estates",
"20":"Grand Luxxe Punta pool","21":"Grand Luxxe pool","22":"Grand Luxxe 4 pool","23":"The Grand Bliss pool","24":"The Grand Mayan pool","25":"Wave Pool","26":"Lazy River","27":"Water Slide","28":"Aqua Park","29":"Grand Luxxe & The Estates Beach","30":"Mayan Palace Beach","31":"The Grand Mayan Beach","32":"The Grand Bliss Beach","33":"Adult Pool (Grand Luxxe only)","34":"Grand Luxxe 5 pool","35":"The Estates Private Pool","36":"The Estates Private Area","37":"Main Pool","38":"The Estates pool","39":"Cocoons",
"40":"La Plaza (shops)","41":"Jade","42":"Jewelry shops","43":"Dulce Méjico","44":"Mercado Mexicano","45":"Mexican Handcrafts",
"50":"Tres Aromas (Mexican)","51":"Tramonto","52":"Gong","53":"Chiringuito","54":"The Burger","55":"Sí Snack Punta (snack bar)","56":"Samba","57":"Ola Mulata","58":"Balance","59":"Café del Lago","60":"La Cantina","61":"Sweet Paris","62":"Bistro Bleu","63":"The Green Table","64":"Sky Garden","65":"Ameca Social House (19th hole)","66":"Tacos Break","67":"The Grand Bliss Snack","68":"Quinto","69":"Elegant Café","70":"Par Break (restaurant & bar)","71":"Brezza","72":"The Grill at The Estates",
"80":"Luxxe Bar","81":"The Grand Vista Bar","82":"Grand Lobby Bar","83":"Grand Luxxe 4 Bar","84":"Grand Luxxe Punta Pool Bar I","85":"Grand Luxxe Punta Pool Bar II","86":"The Grand Bliss Pool Bar","87":"The Grand Mayan Pool Bar I","88":"The Grand Mayan Pool Bar II","89":"Elegant Bar","90":"The Pool Bar at The Estates",
"91":"Brio Spa & Fitness Center","92":"Brio Fitness Center","93":"Brio Gym","94":"Spatium Fitness Center","95":"Spatium Spa & Beauty Salon","96":"The Estates Fitness Center","97":"The Spa at The Estates",
"100":"The Nayar Course (golf)","101":"Vidanta Golf Pro Shop","102":"The Lakes Course (golf)","103":"The Norman Signature Course (golf)","104":"Vidanta Golf Academy",
"110":"JOY Activities Center, Grand Luxxe Punta","111":"JOY Activities Center, Grand Luxxe Tower 4","112":"JOY Activities Center, Grand Luxxe Tower 1","113":"JOY Activities Center, The Grand Bliss","114":"JOY Activities Center, The Grand Mayan",
"115":"SkyDream station: Beachland","116":"SkyDream station: Santuario & Convention Center","117":"SkyDream station: Riverwalk","118":"SkyDream station: Parks I & II",
"120":"Salum beachside eateries & market","121":"Balché","122":"Puerto Manjar","123":"Beachland Shuttle","TGM":"Shuttle: The Grand Mayan","JB":"Shuttle: Jungle Bridge","BL":"Shuttle: Beachland","AP":"Shuttle: Main Pool","LP":"Shuttle: La Plaza",
"130":"Santuario (nightly entertainment)","131":"Show del Lago (lake show)"}
V={"grill-at-the-estates":["72"],"balance":["58"],"balche":["121"],"cafe-del-lago":["59"],"chiringuito":["53"],"la-cantina":["60"],"ola-mulata":["57"],"samba":["56"],"sweet-paris":["61"],"sky-garden":["64"],"tacos-break":["66"],"the-green-table":["63","83"],"bistro-bleu":["62"],"gong":["52"],"puerto-manjar":["122"],"quinto":["68"],"the-burger":["54"],"tramonto":["51"],"brezza":["71"],"pool-bars":["55","84","85","86","87","88","90"],"grand-vista-bar":["81"],"luxxe-bar":["80"],"grand-lobby-bar":["82"],"santuario":["130b"],"tres-aromas":["50"],"par-break":["70"],"salum":["120"],"brio":["91"],"spatium":["95"],"spa-at-the-estates":["97"],"vidanta-vallarta-course":["103","101"],"the-nayar-course":["100","101"],"the-lakes-course":["102","101"],"par-tee-zone":["70"]}
words=re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',open('/tmp/map.html').read())
W,H=1814,1160;pins=[];seen=collections.Counter()
for a,b,c,d,w in words:
    a,b,c,d=map(float,(a,b,c,d))
    if b<1160 and w in K:
        seen[w]+=1; code=w
        if w=="130" and a<1000: code="130b"
        pins.append({"c":code,"n":w,"x":round((a+c)/2/W*100,3),"y":round((b+d)/2/H*100,3),"l":K[w],"s":1 if len(w)<=2 and not w.isdigit() else 0})
json.dump({"pins":pins,"venues":V},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mapsrc','mapdata.json'),'w'),ensure_ascii=False)
print(len(pins),[k for k in K if k not in seen])
