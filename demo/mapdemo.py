# Illustrated map of the made-up Casa Brisa resort, plus pin data in the app's MAP format.
W,H=3000,1920
PINS=[
 # code, label, x%, y%, tower?
 ('1','Brisa Tower 1',30,58,1),('2','Brisa Tower 2',46,55,1),('3','Brisa Tower 3',62,58,1),('V','Garden Villas',80,42,1),
 ('4','Café Brisa and Lobby Bar',33,49,0),('5','Dulce',38,49,0),('6','Fuego',46,47,0),('7','Sakura Bay',62,50,0),('8','Atardecer Sky Bar',66,57,0),
 ('9','Trattoria Luna',74,50,0),('10','Main pool and Pool Bar',46,69,0),('11','La Palapa Grill',38,71,0),('12','Marea at the Beach Club',55,80,0),
 ('13','Taquería El Muelle',17,72,0),('14','Spa Brisa',88,52,0),('15','Brisa Links Pro Shop',62,24,0),('16','Teatro del Mar',14,46,0),
 ('17','Kids Club',27,67,0),('18','Marina',9,79,0),('19','Shuttle stop',50,38,0),
]
VEN={'cafe-brisa':['4'],'lobby-bar':['4'],'dulce':['5'],'fuego':['6'],'sakura-bay':['7'],'atardecer':['8'],'trattoria-luna':['9'],'pool-bars':['10'],
 'la-palapa':['11'],'marea':['12'],'el-muelle':['13'],'spa-brisa':['14'],'brisa-links':['15'],'noche-de-fuego':['16']}
def data():
    return{"pins":[{"c":c,"n":c,"x":x,"y":y,"l":l,"s":s} for c,l,x,y,s in PINS],"venues":VEN}
def X(p):return p*W/100
def Y(p):return p*H/100
def svg():
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
    '<defs><pattern id="wv" width="120" height="40" patternUnits="userSpaceOnUse"><path d="M0 20q30-16 60 0t60 0" fill="none" stroke="#ffffff" stroke-opacity=".35" stroke-width="4"/></pattern>',
    '<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#000" flood-opacity=".22"/></filter></defs>',
    f'<rect width="{W}" height="{H}" fill="#cfe5b4"/>',
    # golf course (north)
    f'<path d="M0 0H{W}V{Y(33)}C{X(80)} {Y(36)} {X(60)} {Y(30)} {X(40)} {Y(34)}S{X(10)} {Y(31)} 0 {Y(35)}Z" fill="#a9d18a"/>']
    for (x1,y1,x2,y2) in [(8,8,30,14),(34,6,55,18),(58,10,80,8),(84,14,96,26),(20,22,44,26),(66,20,90,30)]:
        o.append(f'<path d="M{X(x1)} {Y(y1)}Q{X((x1+x2)/2)} {Y(min(y1,y2)-6)} {X(x2)} {Y(y2)}" stroke="#8cc46c" stroke-width="90" fill="none" stroke-linecap="round"/>')
    for (x,y) in [(30,14),(55,18),(80,8),(96,26),(44,26),(90,30)]:
        o.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="46" fill="#7bbf5a"/><path d="M{X(x)} {Y(y)}v-70" stroke="#333" stroke-width="5"/><path d="M{X(x)} {Y(y)-70}l34 12-34 12z" fill="#e5533d"/>')
    for (x,y,r) in [(24,12,40),(47,10,34),(72,13,44),(36,28,36)]:
        o.append(f'<ellipse cx="{X(x)}" cy="{Y(y)}" rx="{r*1.6}" ry="{r}" fill="#f3e3b6"/>')
    # lagoon (west) and river to the sea
    o.append(f'<path d="M{X(4)} {Y(34)}C{X(14)} {Y(30)} {X(24)} {Y(36)} {X(20)} {Y(44)}S{X(6)} {Y(50)} {X(10)} {Y(58)}S{X(22)} {Y(70)} {X(14)} {Y(84)}L{X(4)} {Y(84)}C{X(8)} {Y(70)} {X(0)} {Y(60)} 0 {Y(52)}V{Y(36)}Z" fill="#7cc6dc"/>')
    o.append(f'<path d="M{X(66)} {Y(8)}c80 30 40 90 140 110s120 70 60 120" stroke="#7cc6dc" stroke-width="40" fill="none" stroke-linecap="round"/>')
    # beach and ocean
    o.append(f'<path d="M0 {Y(82)}C{X(25)} {Y(78)} {X(60)} {Y(84)} {W} {Y(78)}V{H}H0Z" fill="#f2deaa"/>')
    o.append(f'<path d="M0 {Y(90)}C{X(30)} {Y(86)} {X(65)} {Y(92)} {W} {Y(86)}V{H}H0Z" fill="#4fa8cf"/><path d="M0 {Y(90)}C{X(30)} {Y(86)} {X(65)} {Y(92)} {W} {Y(86)}V{H}H0Z" fill="url(#wv)"/>')
    o.append(f'<text x="{X(78)}" y="{Y(97)}" font-family="Georgia,serif" font-style="italic" font-size="64" fill="#ffffff" fill-opacity=".85">Pacific Ocean</text>')
    o.append(f'<text x="{X(5)}" y="{Y(42)}" font-family="Georgia,serif" font-style="italic" font-size="46" fill="#2c6f86">Lagoon</text>')
    # paths
    o.append(f'<path d="M{X(12)} {Y(40)}C{X(30)} {Y(42)} {X(50)} {Y(38)} {X(90)} {Y(44)}M{X(20)} {Y(62)}C{X(40)} {Y(64)} {X(60)} {Y(62)} {X(92)} {Y(60)}M{X(50)} {Y(38)}V{Y(80)}M{X(62)} {Y(26)}L{X(52)} {Y(38)}M{X(16)} {Y(72)}C{X(26)} {Y(76)} {X(40)} {Y(80)} {X(60)} {Y(80)}" stroke="#efe6cf" stroke-width="26" fill="none" stroke-linecap="round"/>')
    # pools
    o.append(f'<path d="M{X(38)} {Y(64)}c120-40 300-30 420 0s200 80 40 120-380 20-460-30-60-70 0-90z" fill="#5fd0e8" stroke="#ffffff" stroke-width="12"/>')
    o.append(f'<circle cx="{X(27)}" cy="{Y(65)}" r="60" fill="#5fd0e8" stroke="#fff" stroke-width="10"/><rect x="{X(84)}" y="{Y(46)}" width="160" height="80" rx="30" fill="#5fd0e8" stroke="#fff" stroke-width="10"/>')
    # buildings
    def bld(x,y,w,h,f='#f7f3ea',r=22):o.append(f'<rect x="{X(x)-w/2}" y="{Y(y)-h/2}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="#d6cdb8" stroke-width="6" filter="url(#sh)"/>')
    bld(30,53,300,150);bld(46,51,300,150);bld(62,54,300,150)
    for (x,y) in [(76,38),(82,36),(78,46),(84,44),(88,40)]:bld(x,y,90,70,'#fbf7ee',14)
    bld(14,46,220,140,'#efe3ff');bld(88,52,150,110,'#e8f6ef');bld(62,24,150,90);bld(55,80,260,80,'#fff2d8');bld(38,71,150,80,'#fff2d8',40);bld(17,72,140,70,'#fff2d8');bld(27,67,110,70,'#fff6c8')
    o.append(f'<rect x="{X(6)}" y="{Y(77)}" width="160" height="14" fill="#a07b52"/><rect x="{X(9)}" y="{Y(77)}" width="14" height="110" fill="#a07b52"/>')
    # palms
    import random;R=random.Random(7)
    for _ in range(150):
        x=R.uniform(2,98);y=R.uniform(36,80)
        if any(abs(x-a)<5 and abs(y-b)<6 for _,_,a,b,_ in PINS):continue
        o.append(f'<circle cx="{X(x):.0f}" cy="{Y(y):.0f}" r="{R.uniform(14,24):.0f}" fill="#5f9e48" fill-opacity=".85"/>')
    # pins: numbers drawn on the map (the app puts tap targets on top)
    d=W*0.0175
    for c,l,x,y,s in PINS:
        fill,ink=('#0c0c0e','#b4ff39') if s else ('#ffffff','#0c0c0e')
        fs=d*.52 if len(c)<2 else d*.44
        o.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{d/2}" fill="{fill}" stroke="#0c0c0e" stroke-width="4"/><text x="{X(x)}" y="{Y(y)+fs*.36}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="{fs:.0f}" fill="{ink}">{c}</text>')
    o.append(f'<g transform="translate({X(3)} {Y(5)})"><rect width="560" height="150" rx="24" fill="#0c0c0e"/><text x="36" y="86" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="64" letter-spacing="8" fill="#ffffff">CASA BRISA</text><text x="38" y="124" font-family="Arial,Helvetica,sans-serif" font-size="28" letter-spacing="6" fill="#b4ff39">RESORT MAP · DEMO</text></g>')
    o.append('</svg>');return''.join(o)
