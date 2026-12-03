import os
import random,urllib.parse,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bgs import I
K={
 'breakfast':['egg','coffee','croissant','concha','sun','strawberry'],
 'lunch':['taco','burger','avocado','lime','chile','fries'],
 'dinner':['wine','steak','fish','pasta','olive','flame'],
 'dessert':['icecream','strawberry','whisk','crepe','sparkle','croissant'],
 'drinks':['margarita','martini','beer','lime','coconut','sun'],
 'spirits':['tumbler','agave','sparkle','champagne','lime','wine'],
 'kids':['icecream','pizza','burger','fries','sun','strawberry'],
 'sushi':['sushi','fish','bowl','dumpling','lantern','wave'],
 'coffee':['coffee','croissant','concha','whisk','icecream','sparkle'],
 'tacos':['taco','chile','lime','avocado','corn','agave'],
 'spa':['lotus','leaf','drop','stones','candle','flower'],
}
def tile(names,color,op,seed):
    r=random.Random(seed);W=H=220;out=[]
    pts=[(30,40),(130,25),(195,110),(80,120),(25,190),(150,180),(110,75),(60,160)]
    for k,(x,y) in enumerate(pts):
        n=names[k%len(names)];s=r.uniform(26,34);rot=r.uniform(-25,25);sc=s/48
        out.append(f'<g transform="translate({x} {y}) rotate({rot:.0f}) scale({sc:.2f}) translate(-24 -24)" fill="none" stroke="{color}" stroke-width="{2/sc:.1f}" stroke-linecap="round" stroke-linejoin="round">{I[n]}</g>')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><g opacity="{op}">{"".join(out)}</g></svg>'
    return "url(\"data:image/svg+xml,"+urllib.parse.quote(svg.replace('"',"'"),safe=" =/:;,.-()'")+"\")"
def css():
    L=[];D=[]
    for i,(k,v) in enumerate(K.items()):
        L.append(f'.mb-{k}{{background-image:{tile(v,"#0b5f68",.065,i)}}}')
        D.append(f'.mb-{k}{{background-image:{tile(v,"#9fd6cf",.06,i)}}}')
    return '\n'.join(L)+'\n@media (prefers-color-scheme:dark){'+'\n'.join(D)+'}'
if __name__=='__main__': print(len(css()))
