
// ===== Dish explainer =====
const GLOSS={
"chilaquiles":"Fried tortilla chips simmered in red or green salsa, topped with cream, cheese and onion. A classic Mexican breakfast.",
"huitlacoche":"Corn smut: an earthy, mushroom-like fungus that grows on corn. A prized Mexican delicacy.",
"chapulines":"Toasted grasshoppers seasoned with lime, chili and salt. Crunchy and a little tangy, a specialty of Oaxaca.",
"tetela":"A triangle-shaped corn masa pocket filled with beans or cheese, cooked on a griddle. From Oaxaca and Puebla.",
"pipián":"A thick sauce made from ground pumpkin seeds, often green from herbs and chilies.",
"mole":"A rich, complex sauce of chilies, spices, nuts and often chocolate. Black, red, yellow and coloradito are regional styles.",
"huaxmole":"A tangy Oaxacan-style mole made with guaje seeds and chilies.",
"raicilla":"An agave spirit from Jalisco, near Puerto Vallarta. A wild, often fruitier cousin of mezcal.",
"mezcal":"An agave spirit, usually from Oaxaca. The agave is roasted in pits, which gives it a smoky flavor.",
"espadín":"The most common agave used to make mezcal. Smooth and approachable.",
"tobalá":"A small wild agave that makes rare, floral, pricier mezcal.",
"aguachile":"Raw shrimp 'cooked' in lime juice with chili, cucumber and onion. Spicier and fresher than ceviche.",
"tiradito":"Peruvian-style thin slices of raw fish in a citrus and chili sauce. Like sashimi meets ceviche.",
"ceviche":"Raw fish or seafood cured in lime juice with onion, tomato, cilantro and chili.",
"tostada":"A flat, crispy fried tortilla topped with seafood, beans or meat.",
"quesadilla":"A tortilla folded over melted cheese (and often a filling), cooked on a griddle.",
"gringa":"A flour tortilla quesadilla filled with al pastor pork and cheese.",
"alambre":"Grilled meat chopped with peppers, onion and bacon, topped with melted cheese and eaten with tortillas.",
"al pastor":"Pork marinated in chilies and achiote, cooked on a vertical spit like shawarma, served with pineapple.",
"pastor":"Pork marinated in chilies and achiote, cooked on a vertical spit like shawarma, served with pineapple.",
"campechano":"A mixed taco combining two or more meats, often beef and chorizo with crispy pork.",
"costra":"A crispy shell of griddled cheese wrapped around the filling instead of (or with) a tortilla.",
"elote":"Mexican street corn on the cob, usually slathered with mayo, cheese, lime and chili.",
"esquites":"Corn kernels served in a cup with mayo, lime, cheese and chili. Street corn you eat with a spoon.",
"birria":"Meat (usually beef or goat) slow-stewed in a spiced chili broth. A Jalisco specialty.",
"cochinita pibil":"Yucatán-style pork slow-roasted in achiote and sour orange, wrapped in banana leaves.",
"barbacoa":"Meat slow-cooked until very tender, traditionally in an underground pit.",
"pozole":"A hearty hominy soup with pork and a red chili broth, topped with cabbage, radish and oregano.",
"enjococada":"A tortilla dish bathed in jocoque, a tangy Middle Eastern-style cultured cream used in Mexico.",
"jocoque":"A tangy fermented cream or soft cheese, similar to labneh.",
"quelites":"Wild edible Mexican greens with a fresh, herbal flavor.",
"hoja santa":"A large heart-shaped Mexican herb leaf with an anise and black pepper flavor.",
"epazote":"A pungent Mexican herb, often cooked with beans and corn.",
"chamoy":"A sweet, sour and spicy sauce made from pickled fruit and chili. Mexico's favorite candy flavor.",
"tajín":"A popular chili-lime salt seasoning.",
"michelada":"Beer mixed with lime, hot sauce, Worcestershire and Maggi seasoning, served in a salt- or chili-rimmed glass.",
"chelada":"Beer with fresh lime juice and a salted rim.",
"cielo rojo":"A michelada with tomato or clamato juice added. Similar to a beer Bloody Mary.",
"cantarito":"A tequila cocktail with citrus juices and grapefruit soda, served in a clay cup.",
"cantaritos":"Tequila cocktails with citrus juices and grapefruit soda, served in clay cups.",
"jamaica":"Hibiscus flower, brewed into a tart, cranberry-like drink.",
"hibiscus":"Jamaica in Spanish. Brewed into a tart, cranberry-like drink.",
"piloncillo":"Unrefined Mexican cane sugar with a deep molasses flavor.",
"cajeta":"Mexican caramel made from goat's milk. Like dulce de leche.",
"dulce de leche":"Slow-cooked sweetened milk caramel.",
"concha":"A Mexican sweet bread roll with a crunchy sugar topping scored like a seashell.",
"tres leches":"A sponge cake soaked in three kinds of milk. Very moist and sweet.",
"churros":"Fried dough sticks rolled in cinnamon sugar, sometimes filled.",
"churro":"Fried dough stick rolled in cinnamon sugar, sometimes filled.",
"flautas":"Tortillas rolled tight around a filling and fried crisp. Means 'flutes'.",
"panuchos":"Yucatán-style fried tortillas stuffed with beans and topped with meat and pickled onion.",
"gorditas":"Thick, stuffed corn masa pockets. Means 'little fat ones'.",
"chicharrón":"Fried pork skin. Crispy, or soft when stewed in salsa.",
"chorizo":"Spicy seasoned pork sausage. Mexican chorizo is fresh and crumbly, Spanish is cured.",
"machaca":"Dried, shredded beef, often scrambled with eggs. A northern Mexico specialty.",
"rancheros":"Fried eggs on tortillas with a tomato and chili ranchero sauce.",
"enchiladas":"Tortillas rolled around a filling and covered in chili sauce and cheese.",
"enchilada":"A tortilla rolled around a filling and covered in chili sauce and cheese.",
"tamal":"Corn masa dough with a filling, steamed in a corn husk or banana leaf.",
"oaxaca cheese":"A mild, stringy Mexican melting cheese, similar to mozzarella.",
"cotija":"A salty, crumbly aged Mexican cheese, like a mild feta.",
"panela":"A fresh, mild Mexican cheese that holds its shape when grilled.",
"requesón":"A soft, fresh Mexican ricotta-style cheese.",
"maggi":"A dark, savory liquid seasoning, a common michelada ingredient.",
"clamato":"Tomato juice mixed with clam broth.",
"zarandeado":"Fish butterflied, rubbed with chili and grilled over wood or charcoal. A Nayarit classic.",
"a la talla":"Grilled whole or butterflied with a red chili rub, coastal Guerrero style.",
"gobernador":"Tacos filled with shrimp and melted cheese, from Sinaloa.",
"molcajete":"A volcanic stone mortar. Also a sizzling dish served in one.",
"arriera":"A spicy, rustic chili sauce, from the cattle-driver tradition.",
"guajillo":"A mild, fruity dried red chili.",
"chipotle":"A smoked, dried jalapeño. Smoky and medium hot.",
"poblano":"A large, mild green chili, often roasted and stuffed or cut into strips.",
"rajas":"Strips of roasted poblano chili, often with cream and onion.",
"habanero":"A very hot, fruity chili from the Yucatán.",
"serrano":"A small, bright, hot green chili.",
"ancho":"A dried poblano chili. Mild, sweet and raisin-like.",
"morita":"A smoked, dried red jalapeño. Smoky and fairly hot.",
"pasilla":"A dried chilaca chili with a dark, raisiny, mild heat.",
"piquín":"A tiny, very hot wild chili, often ground into powder.",
"nopales":"Cactus paddles, cleaned and grilled or sliced. Tender with a green-bean-like flavor.",
"cactus paddle":"Nopal: a cactus pad, grilled or sliced. Tender with a green-bean-like flavor.",
"jicama":"A crunchy, juicy, mildly sweet root vegetable, often eaten raw with lime and chili.",
"jícama":"A crunchy, juicy, mildly sweet root vegetable, often eaten raw with lime and chili.",
"tamarind":"A sweet-sour pod fruit used in drinks, candies and sauces.",
"soursop":"Guanábana: a tropical fruit tasting like strawberry, pineapple and banana together.",
"chayote":"A mild, crisp squash.",
"achiote":"Annatto seed paste. Earthy and peppery, gives food a red-orange color.",
"chochoyotes":"Small corn masa dumplings cooked in mole or soup.",
"plantain":"A starchy cooking banana, fried or mashed.",
"ayocote":"A large Mexican runner bean.",
"agua fresca":"A light drink of fruit, water and a little sugar.",
"horchata":"A sweet, cinnamon rice drink.",
"carajillo":"Espresso shaken with Licor 43 over ice.",
"cortado":"Espresso cut with a little warm milk.",
"affogato":"A scoop of ice cream drowned in hot espresso.",
"gazpacho":"A cold Andalusian tomato and vegetable soup.",
"fideuá":"Like paella, but made with short toasted noodles instead of rice.",
"gambas":"Shrimp, in Spain.",
"crema catalana":"Spain's version of crème brûlée, flavored with citrus and cinnamon.",
"leche frita":"'Fried milk': a firm custard, breaded and fried, dusted with cinnamon sugar.",
"bravas":"Fried potatoes with a spicy tomato sauce and aioli. A Spanish tapa.",
"croquettes":"Creamy fried croquettes, here usually with serrano ham.",
"tortilla":"In Spanish dishes, a thick potato and egg omelette. In Mexico, a flatbread of corn or flour.",
"hamachi":"Japanese yellowtail. Rich and buttery raw.",
"maguro":"Tuna, in Japanese.",
"sake":"In sushi, salmon (sha-keh). Also Japanese rice wine.",
"ebi":"Shrimp, in Japanese.",
"unagi":"Grilled freshwater eel with a sweet soy glaze.",
"tataki":"Briefly seared on the outside, raw inside, sliced thin.",
"yakimeshi":"Japanese-style fried rice.",
"shabu shabu":"Thin slices of meat you cook yourself in a hot pot of broth at the table.",
"teppanyaki":"Cooked on an iron griddle in front of you.",
"karaage":"Japanese fried chicken, marinated and lightly battered.",
"gyoza":"Pan-fried Japanese dumplings.",
"siu mai":"Open-topped steamed dumplings, usually pork and shrimp.",
"har gow":"Translucent steamed shrimp dumplings.",
"temaki":"A hand-rolled cone of seaweed filled with rice and fish.",
"nigiri":"A slice of fish on a small mound of rice.",
"edamame":"Steamed young soybeans in the pod, salted.",
"ponzu":"A tangy citrus soy sauce.",
"carpaccio":"Very thin raw slices, dressed with oil and lemon.",
"ossobuco":"Braised veal or lamb shank with the marrow bone.",
"burrata":"Fresh mozzarella with a creamy center.",
"gnocchi":"Soft little potato dumplings.",
"crudo":"Raw fish, dressed simply with oil, citrus and salt.",
"kunefe":"A Turkish dessert of shredded pastry and melted cheese, soaked in syrup.",
"baklava":"Layers of filo pastry, nuts and honey syrup.",
"gravlax":"Fish cured with salt, sugar and dill.",
"bouillabaisse":"A Provençal fish and seafood stew with saffron.",
"blanquette":"A French stew of veal in a creamy white sauce.",
"tartare":"Raw chopped beef or fish, seasoned.",
"escargots":"Snails in garlic and parsley butter.",
"anticucho":"Peruvian-style skewers marinated in chili and grilled.",
"aguadito":"A Peruvian cilantro soup with rice.",
"empalme":"A Nuevo León stack of tortillas with refried beans and toppings.",
"yecapixtla":"A town in Morelos famous for its cecina, salted dried beef.",
"cecina":"Thin, salted, dried beef.",
"chimichurri":"An herby Argentine sauce of parsley, garlic, oil and vinegar.",
"elotes":"Mexican street corn on the cob, slathered with mayo, cheese, lime and chili.",
"micheladas":"Beer mixed with lime, hot sauce, Worcestershire and Maggi, served in a salt- or chili-rimmed glass.",
"paloma":"Tequila with grapefruit soda and lime. Mexico's most popular tequila cocktail.",
"sincronizada":"A ham and cheese sandwich made with two flour tortillas.",
"bao":"A soft, fluffy steamed bun.",
"keppe":"Kibbeh: a Middle Eastern beef and bulgur croquette, popular in the Yucatán.",
"vuelve a la vida":"'Come back to life': a mixed seafood cocktail, famed as a hangover cure.",
"tlalpeño":"A smoky chicken and vegetable soup with chipotle.",
"fideo seco":"Thin toasted noodles cooked in a chili-tomato sauce until dry.",
"tampiqueña":"A grilled steak plate with enchiladas, beans, rajas and guacamole.",
"chamorro":"Braised pork shank.",
"chocoflan":"A two-layer cake: chocolate cake on the bottom and flan on top.",
"atole":"A warm, thick corn-based drink.",
"pulpo":"Octopus.",
"camarón":"Shrimp.",
"tostadas raspadas":"Thin, scraped tostadas that are extra crispy.",
"gaonera":"A thin, tender beef cut seared quickly. A Mexican steakhouse classic.",
"arrachera":"Marinated flank or skirt steak, grilled."
};
const GLKEYS=Object.keys(GLOSS).sort((a,b)=>b.length-a.length);
const GLRE=new RegExp('(?<![\\p{L}])('+GLKEYS.map(k=>k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')(?![\\p{L}])','giu');
const glk=s=>{const l=s.toLowerCase();return GLOSS[l]?l:GLKEYS.find(k=>k.localeCompare(l,undefined,{sensitivity:'base'})===0)};
function gl(text){return esc(text).replace(GLRE,m=>{const k=glk(m);return k?`<button type="button" class="gl" data-gl="${esc(k)}">${m}</button>`:m})}
function showGl(k,el){let p=$('#glpop');if(!p){p=document.createElement('div');p.id='glpop';p.setAttribute('role','dialog');document.body.appendChild(p)}
 p.innerHTML=`<button class="x" id="glx" aria-label="Close">×</button><b>${esc(k[0].toUpperCase()+k.slice(1))}</b><p>${esc(GLOSS[k])}</p>`;p.hidden=false;p.className='show'}

// ===== Running tab =====
const TAB=store.get('tab',{items:[],tip:15,ppl:1});
const FID=new Map();
function tabSave(){store.set('tab',TAB)}
function tabFind(id,opt){return TAB.items.find(t=>t.id==id&&(t.o||'')==(opt||''))}
function tabAdd(fi,oi){const x=FL[fi];const o=oi!=null?x.i.options[oi]:null;const ex=tabFind(x.id,o&&o.name);if(ex)ex.q++;else TAB.items.push({id:x.id,o:o?o.name:'',p:o?o.price:x.i.price,n:x.i.name,v:DATA[x.k].name,q:1});tabSave();tabBar();toast(`Added ${x.i.name}${o?' ('+o.name+')':''}`)}
function tabSub(){return TAB.items.reduce((a,t)=>a+t.p*t.q,0)}
function tabCount(){return TAB.items.reduce((a,t)=>a+t.q,0)}
function both(n){return `${fmt(n)} MXN <small>≈ $${(n/st.rate).toFixed(n/st.rate<100?2:0)} USD</small>`}
function tabBar(){let b=$('#tabbar');const c=tabCount();if(!b){b=document.createElement('button');b.id='tabbar';b.dataset.tabv='1';document.body.appendChild(b)}
 b.hidden=!c||st.tabv;document.body.classList.toggle('hastab',!!c&&!st.tabv);if(c)b.innerHTML=`<span class="tc">${c}</span><span>Tab <b>${fmt(tabSub())}</b> <small>≈ $${(tabSub()/st.rate).toFixed(0)} USD</small></span><span class="tv">View ›</span>`}
function toast(msg){let t=$('#toast');if(!t){t=document.createElement('div');t.id='toast';t.setAttribute('role','status');document.body.appendChild(t)}t.textContent=msg;t.className='on';clearTimeout(t._h);t._h=setTimeout(()=>t.className='',1600)}
function renderTab(){const sub=tabSub(),tip=Math.round(sub*TAB.tip/100),tot=sub+tip;
 let h=`<div class="venue"><h2>My tab</h2><p class="meta">Saved on this phone. Menu prices already include 16% tax. Tip isn't included, and it's your call.</p></div>`;
 if(!TAB.items.length){$('#main').innerHTML=h+`<p class="empty">Nothing on your tab yet. Tap the + next to any dish or drink to add it.</p>`;return}
 const vs=[...new Set(TAB.items.map(t=>t.v))];
 h+=vs.map(v=>`<section class="sec"><h3>${esc(v)}</h3><div class="tabl">${TAB.items.map((t,ix)=>t.v!=v?'':`<div class="trow"><div class="tn">${esc(t.n)}${t.o?`<small>${esc(t.o)}</small>`:''}<small>${fmt(t.p)} each</small></div><div class="qty"><button data-tq="${ix}" data-d="-1" aria-label="One less ${esc(t.n)}">−</button><span>${t.q}</span><button data-tq="${ix}" data-d="1" aria-label="One more ${esc(t.n)}">+</button></div><div class="tp">${fmt(t.p*t.q)}</div></div>`).join('')}</div></section>`).join('');
 h+=`<section class="sec totals"><div class="tl"><span>Subtotal (tax included)</span><span>${both(sub)}</span></div>
 <div class="tl"><span>Tip</span><span class="tipb" role="group" aria-label="Tip">${[0,10,15,20].map(p=>`<button data-tip="${p}" aria-pressed="${TAB.tip==p}">${p}%</button>`).join('')}</span></div>
 <div class="tl"><span>Tip amount</span><span>${both(tip)}</span></div>
 <div class="tl big"><span>Total</span><span>${both(tot)}</span></div>
 <div class="tl"><span>Split between</span><span class="qty"><button data-ppl="-1" aria-label="Fewer people">−</button><span>${TAB.ppl} ${TAB.ppl==1?'person':'people'}</span><button data-ppl="1" aria-label="More people">+</button></span></div>
 ${TAB.ppl>1?`<div class="tl big"><span>Each person</span><span>${both(tot/TAB.ppl)}</span></div>`:''}
 <p class="note">Dollar amounts use ${st.rate} pesos per dollar.</p>
 <button class="clr" id="tabclr">${st.clr?'Tap again to clear':'Clear tab'}</button></section>`;
 $('#main').innerHTML=h}

// ===== Surprise me =====
function surprise(){const n=now();const pool=DATA.map((r,k)=>({r,k,s:stat(r),d:distOf(r)})).filter(x=>x.s&&x.s.open&&inP(x.r.hours,n)>45&&x.r.menus.length);
 if(!pool.length)return null;const w=pool.map(x=>(FAV.s.includes(x.r.key)?3:1)*(x.d==null?1:x.d<150?3:x.d<350?2.2:x.d<650?1.3:.6));
 let t=Math.random()*w.reduce((a,b)=>a+b,0);for(let i=0;i<pool.length;i++){t-=w[i];if(t<=0)return pool[i]}return pool[pool.length-1]}
