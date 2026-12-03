import json,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"vidanta")
GOLF=[{"label":"Vidanta Golf (toll free from US and Canada)","tel":"+18662314423","show":"1-866-231-4423"},
      {"label":"Resort main line","tel":"+523222264000","show":"+52 322 226 4000"},
      {"label":"Golf email","email":"golfnv@vidantagolf.com"}]
V={
"vidanta-vallarta-course":dict(name="Vidanta Vallarta Course",short="Norman Course",category="golf",
 sub="The Norman Signature Course",dress="Collared shirt, no denim",reserve="Tee time needed",slabel="Pro Shop",
 info="Greg Norman design. Home of the PGA TOUR Mexico Open, and named Renovation of the Year (Golf Inc., 2022)\nPaspalum greens and fairways along the Ameca River, with Sierra Madre views\nYou cross the Ameca Bridge, a 560-foot golf cart suspension bridge, to get there\nCheck in at the Vidanta Golf Pro Shop\nPro Shop daily 6:30am to 9pm\nFirst tee time 7:30am",
 facts=[["Holes","18"],["Par","73"],["Length","7,287 yards (back tees)"],["Bunkers","55"],["Lakes","6"],["Walking","Not allowed, carts only"]],
 tees=[["Black","7,287 yd","75.1 / 143"],["Blue","6,793 yd","72.1 / 133"],["White","6,221 yd","70.5 / 125"],["Gold","5,748 yd","67.5 / 116"],["Red","5,256 yd","69.8 / 121"]],
 price="Vidanta doesn't post green fees. One prepaid GolfNow tee time here was $236 per golfer (Aug 2026), so expect something in that range."),
"the-nayar-course":dict(name="The Nayar Course",short="Nayar Course",category="golf",
 sub="Formerly the Nicklaus Design Course",dress="Collared shirt, no denim",reserve="Tee time needed",slabel="Pro Shop",
 info="Jack Nicklaus design, the original course at Vidanta Nuevo Vallarta\nVidanta calls it forgiving for beginners, with lakes and bunkers that still test good players\nBermuda greens and fairways, with canyon carries on some holes\nCheck in at the Vidanta Golf Pro Shop\nPro Shop daily 6:30am to 9pm",
 facts=[["Holes","18"],["Par","70"],["Length","6,304 yards (back tees)"],["Bunkers","49"],["Lakes","7"]],
 tees=[["Black","6,304 yd","71.7 / 133"],["Blue","5,852 yd","69.8 / 126"],["White","5,429 yd","68.1 / 120"],["Gold","5,108 yd","66.3 / 114 men|70.8 / 123 women"],["Red","4,343 yd","69.3 / 119 women"]],
 price="Vidanta doesn't post green fees. Ask when you book."),
"the-lakes-course":dict(name="The Lakes Course",short="Lakes Course",category="golf",
 sub="10-hole par 3, lit for night golf",dress="Collared shirt, no denim",reserve="Tee time needed",slabel="Pro Shop",
 info="The only lit course in the area, with play until 10pm\nShort executive course, all par 3s, and walkable\nPaspalum greens and fairways. Good for a quick evening round\nCheck in at the Vidanta Golf Pro Shop\nPro Shop daily 6:30am to 9pm",
 facts=[["Holes","10"],["Par","30"],["Length","886 yards"],["Night play","Lit, until 10pm"],["Walking","Yes"]],
 price="Vidanta doesn't post rates. Ask when you book."),
"par-tee-zone":dict(name="Par Tee Zone",short="Par Tee Zone",category="golf",
 sub="High-tech driving range and golf games",slabel="",
 info="At Par Break, next to the driving range\nDaily 7am to 10pm\nInRange radar tracks every shot, with stats on an iPad or the InRange app\nThree indoor bays plus the outdoor range\nGames like Twenty-One, Shrinking Target and Bullseye, plus virtual rounds on famous courses\nNo experience needed, all ages welcome. Snacks and drinks served",
 facts=[["Indoor bays","3"],["Ages","All"],["Experience","None needed"]],
 price="No prices posted anywhere (checked). Ask at the Pro Shop or call golf.",
 hnote="Hours are from Vidanta's 2023 announcement. Call to confirm."),
}
for k,v in V.items():
    v["contact"]=GOLF;v["menus"]=[]
    json.dump(v,open(os.path.join(D,k+".json"),"w"),ensure_ascii=False,indent=1)
print("ok")
