import os
import json
def S(name,rows,note=None):
    it=[]
    for r in rows:
        n,mins,p=r[0],r[1],r[2]; d=r[3] if len(r)>3 else None
        x={"name":n,"price":p}
        if mins: x["size"]=f"{mins} min"
        if d: x["desc"]=d
        it.append(x)
    s={"name":name,"items":it}
    if note:s["note"]=note
    return s
POL="Prices include 16% tax. Tip not included. Cancel 6+ hours ahead or pay 50%."
brio={"name":"Brio Spa","short":"Brio","category":"spa",
"info":"The Grand Mayan (Muyil tower)\nOpen to all guests, ages 18+\nDaily 9am to 7pm\nLast appointment 5pm. Vidanta's website shows longer hours (until 9pm), so confirm when booking.\nBook 24 hours ahead: ext. 127\nArrive 30 min early for the hydrotherapy area. Swimsuit required.\nTemazcal sweat lodge ritual available (book 24 to 48 hours ahead).",
"dress":"Swimsuit for wet areas","reserve":"Book ahead: ext. 127","currency":"MXN","menus":[
{"meal":"Packages","sections":[S("Packages",[
["Spa Romance",None,8500,"Couples massage, bottle of sparkling wine, fruit skewers with chocolate."],
["Summer Delights",None,4500,"Body wrap and refreshing facial."],
["México Lindo",None,4500,"Tequila massage and temazcal ritual."],
["Renewal Experience",None,3700,"Temazcal ritual and relaxing massage."],
["Experience Beauty",None,5000,"Relaxing massage, refreshing facial, manicure and pedicure."],
["Experience for Men",None,6000,"Relaxing massage, coconut body scrub, refreshing facial."],
["100 Minutes Just for You",100,4500,"Relaxing massage and hydrating facial."],
["Feel Good!",None,3999,"Relaxing massage and reflexology."]],POL)]},
{"meal":"Signature","sections":[S("Signature Treatments",[
["Temazcal",60,2500,"Traditional Mesoamerican steam lodge ceremony. Book 24 to 48 hours ahead."],
["Pacific Ocean Experience",80,4999,"Hot stone massage followed by a revitalizing facial."],
["Tequila Massage",50,4999,"Tequila-infused salt exfoliation and massage."],
["Tequila Massage",80,5550,"Tequila-infused salt exfoliation and massage."],
["Brio Romance (couples)",80,8500,"Couples massage with wine and chocolate-dipped fruit."]],POL)]},
{"meal":"Massages","sections":[S("Massages",[
["Therapeutic Massage",80,5300,"Firm pressure and stretching for muscle recovery."],
["Balancing Hot Stones",80,5300,"Oil and warm stones to ease muscle tension."],
["Lomi Lomi Nui",50,3999,"Rhythmic Hawaiian-style massage."],["Lomi Lomi Nui",80,4999],
["Deep Tissue",50,5000,"Deep-pressure muscle release."],["Deep Tissue",80,5800],
["Neck and Back",25,2999,"Targeted deep-pressure relief."],["Neck and Back",50,3999],
["Four Hands",50,4999,"Two therapists working together."],["Four Hands",80,5999],
["Swedish",50,4800,"Gentle full-body circulation massage."],["Swedish",80,5300],
["Prenatal",50,3999,"Gentle massage for pregnancy comfort."],["Prenatal",80,4999],
["Sacral Cranial",50,3999,"Acupressure from skull to sacrum for posture and headaches."],["Sacral Cranial",80,4999],
["Reflexology",25,2999,"Foot pressure-point work."],["Reflexology",50,3999],
["Essential Aromatherapy",80,4999,"Essential oil massage for relaxation."],
["Sports Massage",50,5000,"For soft-tissue strain from exercise."],["Sports Massage",80,5800]])]},
{"meal":"Beach Massages","sections":[S("Beach Massages",[
["Sacral Cranial",50,3999],["Sacral Cranial",80,4999],
["Lymphatic Drainage",50,3999,"Lymph-movement massage to reduce swelling."],["Lymphatic Drainage",80,4999],
["Swedish",50,4800],["Swedish",80,5300],["Deep Tissue",50,5000],["Deep Tissue",80,5800],
["Reflexology",25,2999],["Reflexology",50,3999],["Neck and Back",25,2999],["Neck and Back",50,3999],
["Foot Recovery",25,2999,"Foot exfoliation and firm massage for tired legs."],["Foot Recovery",50,3999],
["Therapeutic",80,5300],["Couples Tequila Massage",80,6500,"Tequila massage for two."],
["Cocoa Bliss",90,4999,"Cocoa-themed massage."]],"11am to 4pm, winter season only.")]},
{"meal":"Facials and Body","sections":[S("Facials",[
["Anti-Aging SRNS",80,6499,"Epigenetics-based anti-aging facial."],
["Timexpert Lift",80,6499,"Lifting and firming facial."],
["Hydraluronic",80,5999,"Deep hydration facial."],
["Vita C Excellence",80,5999,"Vitamin C brightening facial."],
["European Facial",80,5999,"Classic deep-cleansing facial."],
["Purexpert",80,5999,"For oily, normal or combination skin."],
["Facial for Men",50,3999,"Revitalizing facial for men."],
["So Delicate",50,3999,"Calming facial for sensitive skin."]]),
S("Body Treatments",[
["Flor de Sal (Salt Flower)",80,4999,"Salt exfoliation, mist and hot stone massage."],
["Caricia de Seda (Silky Skin)",80,4999,"Silk body wrap for hydration."],
["Chocolate Delight",80,4999,"Cocoa body wrap."],
["After-Sun",50,4999,"Aloe and mint wrap for sunburned skin."],
["Coconut Exfoliation",25,1999,"Coconut, honey and nut scrub."]])]},
{"meal":"Salon","sections":[S("Hands and Feet",[
["Manicure",50,800],["Pedicure",50,1000],["Manicure and Pedicure",80,1600],
["Nail Polish Change",30,399],["Gel Polish",30,500],["Gel Polish Removal",30,300],
["Gel Removal and New Gel Polish",50,800],["Acrylic Nails",90,1000],["Acrylic Nail Refill",50,1000],
["Acrylic Nail Repair",30,220],["Acrylic Nail Removal",30,750]],
"Hair, makeup and waxing are also offered. Call ext. 127 for those prices.")]}]}

spat={"name":"Spatium","short":"Spatium","category":"spa",
"info":"Next to Grand Luxxe Residence, in the jungle\nGrand Luxxe guests only, ages 18+\nDaily 9am to 7pm\nLast appointment 6pm. Vidanta's website shows longer hours (8am until 9pm), so confirm when booking.\nBook 24 hours ahead: ext. 127 or callcenterspa.nv@vidanta.com\nHydrotherapy Annex: jacuzzi, cold plunge, steam, sauna. Arrive 30 min early.\nPackages are from Vidanta's 2026 menu. Other prices are from their 2022 menu and may have gone up.",
"dress":"Swimsuit for wet areas","reserve":"Book ahead: ext. 127","currency":"MXN","menus":[
{"meal":"Packages","sections":[S("Packages (2026)",[
["Mediterranean Light Experience",None,7000,"Massage plus an oxygen or citrus facial."],
["Spatium Romance (couples)",90,9000,"Couples massage, sparkling wine, fruit skewers, chocolates."],
["Summer Delights",None,5900,"Body wrap and refreshing facial."]],POL)]},
{"meal":"Journeys","sections":[
S("Journey Through Mexico",[
["True Score Massage",80,5800,"Signature massage."],["Cacao Body Wrap",50,4200],["Avocado Facial",50,4500],
["Therapeutic Reductive Massage",80,5700],["Hot Stones Massage",80,5100],
["New Fire Ritual",80,5900,"Warming, fire-themed ritual."],["Spatium Retreat",100,6200,"Extended signature experience."],
["Aromatherapy",80,4900]],"2022 prices."),
S("Mediterranean Experience",[
["Mediterranean Light",50,4300],["Mediterranean Light",80,4900],["Diamond Rose Massage",80,5300],
["Diamond Facial",90,6700],["European Olea Experience",80,4800,"Olive-based body treatment."],
["Lavender Ritual",50,4500],["Citrus Facial",80,5300],["Citrus Body Wrap",80,5500],
["Oxygen Facial",80,5300],["Oxygen Body Wrap",80,5500],
["Ayuna Well-Aging Facial",80,6100],["Ayuna Body Treatment",80,5300]],"2022 prices."),
S("Discovering India",[
["Abhyanga Massage",50,4100,"Ayurvedic oil massage."],["Abhyanga Massage",80,4800],
["Shirodhara",50,4100,"Warm oil poured over the forehead."],["Shirodhara",80,4800],
["Green Tea Body Wrap",50,4100],["Lemongrass Therapy",50,4500],
["Raksha Facial",50,4500],["Naash Facial",50,4500],["Poshan Facial",50,4500]],"2022 prices."),
S("Around the World",[
["Reiki Energy Healing",80,4900],["Thai Holistic Ritual",50,4100],["Thai Holistic Ritual",80,4800],
["Shiatsu",50,4300,"Japanese pressure-point massage."],["Shiatsu",80,5700],["After Sun",50,4500],
["The Essential Shock",80,5500,"Anti-aging treatment."],["Inhibit Facelift",80,5500],
["European Facial",80,5300],["Refreshing Facial",30,3100]],"2022 prices.")]},
{"meal":"Massages","sections":[S("Signature Massages",[
["Deep Relaxing",80,5900],["Therapeutic",80,5700],["Craniosacral",80,4900],
["Lymphatic Drainage",50,4200],["Lymphatic Drainage",80,4900],["Prenatal",50,4200],["Prenatal",80,4900],
["Swedish",50,4200],["Swedish",80,4900],["Deep Tissue",50,4300],["Deep Tissue",80,5100],
["Activate Sports",50,4300],["Activate Sports",80,5100],["Reflexology",25,3200],["Reflexology",50,4100],
["Back and Neck",25,3200],["Back and Neck",50,4100],["Foot Recovery",50,4100],["Custom Massage",80,5900]],"2022 prices."),
S("Sir Spatium (for men)",[
["True Score Massage",80,5800],["Deep Tissue",50,4300],["Executive Facial",50,4900],["Executive Facial",80,5100],
["Tune-Up Massage",50,4300],["Tune-Up Massage",80,5100],["Back Treatment",50,4100],
["Foot Recovery",50,4100],["Barber Time",60,1700]],"2022 prices.")]},
{"meal":"Salon","sections":[
S("Hands and Feet",[["Manicure",50,1700],["Pedicure",50,1980],["Manicure and Pedicure",90,3100],
["Nail Polish Change",15,800],["Gel Polish",30,1300],["Gel Polish Removal",30,800],["Paraffin Treatment",30,1100],
["Acrylic Nails",90,2000],["Acrylic Nail Refill",50,1900],["Acrylic Nail Fix",30,800],["Acrylic Nail Removal",30,1200]],"2022 prices."),
S("Hair",[["Men's Cut",30,980],["Child's Cut",30,610],["Women's Cut, Short Hair",60,1800],["Women's Cut, Long Hair",60,2500],
["Wash and Blow Dry, Short",50,1300],["Wash and Blow Dry, Long",60,1900],["Updo, Short",60,2100],["Updo, Medium or Long",90,3000],
["Color, Short",90,2100],["Color, Medium",90,2700],["Color, Long",90,3000],
["Highlights, Short",120,3200],["Highlights, Medium",120,3500],["Highlights, Long",120,4300],
["Scalp Massage",25,1600],["Kerastase Treatment, Wash and Blow Dry",60,2900]],"2022 prices."),
S("Makeup and Waxing",[["Makeup, Casual",60,1600],["Makeup, Special Event",60,2100],["Perfect Eyes",30,1100],
["Brow, Lip or Chin Wax",30,610],["Underarm Wax",30,1000],["Half Leg Wax",30,1600],["Full Leg Wax",50,1800],
["Bikini Wax",30,1600],["Back Wax",50,1900],["Chest Wax",30,1400]],"2022 prices.")]}]}

est={"name":"The Spa at The Estates","short":"Estates Spa","category":"spa",
"info":"The Estates\nEstates guests only\nHydrotherapy circuit in a garden setting, plus fitness rooms\nHours and prices aren't posted online. Ask the concierge.",
"reserve":"Ask the concierge","menus":[]}
for k,v in [("brio",brio),("spatium",spat),("spa-at-the-estates",est)]:
    json.dump(v,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","vidanta",f"{k}.json"),"w"),ensure_ascii=False,indent=1)
print("ok")
