# Writes vidanta/cirque-du-soleil-ludo.json. Sources (checked Dec 3 2026):
# vidanta.com/web/nuevo-nayarit/cirque-du-soleil-ludo, cirquedusoleil.com/ludo,
# ticketspv.com/e/vidanta-ludo (prices, times, access), Vidanta magazine.
import json,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"vidanta")
TICKETS="https://tickets.cirquedusoleil.com/shop/#/7c8d1b13-e5bb-4171-b858-aa737b15c804/shop/select?locale=en-CA&skin=ludo_v2"
v=dict(name="Cirque du Soleil LUDÕ",short="LUDÕ",category="show",
 sub="Water-themed dinner show at BON Luxury Theme Park",
 info="Cirque du Soleil's water show, built only for VidantaWorld: acrobatics in and above a pool, in a theater with a nearly 360-degree aquarium view\nDinner is part of the show. Each course is a chapter of the story\n85 minutes, no intermission\nIn the custom-built theater inside BON Luxury Theme Park",
 facts=[["Days","Tuesday to Saturday"],["Show times","7pm, or 5pm and 8:45pm on busy days"],["Length","85 minutes"],["Ages","3 and up need a ticket"]],
 experiences=[["VIP","Three-course dinner, unlimited champagne, best seats, early access, gondola ride, welcome cocktail and a gift",6900],
  ["Show & Dinner","Three-course dinner and half a bottle of champagne per adult",5780],
  ["Premium Seats","Seven canapés and champagne, close seats",3800],
  ["Premium Balcony","Seven canapés and champagne, balcony seats",3800],
  ["Balcony Show","Show only, balcony seat. Drinks and snacks for sale",2280],
  ["Show Only","Show only. Drinks and snacks for sale",2280]],
 pnote="Starting prices per adult, plus a ticket fee of about MX$70 to 100. Children 3 to 12 pay about 15% less. Dec 25 to 31 costs more, about MX$2,600 to 7,800.",
 access=[["7:00pm","6:00pm","6:30pm","7:10pm"],["5:00pm","4:00pm","4:30pm","5:10pm"],["8:45pm","7:50pm","8:20pm","9:00pm"]],
 notes=[["Get there early","Arrive at BON Luxury Theme Park at least an hour before your theater access time. Latecomers are seated when the ushers can, and dinner picks up at the current course."],
  ["Kids","Not for children under 3: the music is loud and there are flashing lights. Ages 3 to 12 get child pricing."],
  ["Food needs","Dinner has gluten-free, vegan, vegetarian and kids' menus. Tell your server about allergies."],
  ["Accessibility","Ramps, elevators, adapted restrooms and reduced-mobility seats are available."],
  ["Busy dates","It sells out, especially on weekends and over the holidays. Book before you go if you can."]],
 links=[["Buy tickets",TICKETS],["Show page on Vidanta","https://vidanta.com/web/nuevo-nayarit/cirque-du-soleil-ludo"]],
 menus=[])
json.dump(v,open(os.path.join(D,"cirque-du-soleil-ludo.json"),"w"),ensure_ascii=False,indent=1)
print("ok")
