{
// The firm's WhatsApp number, with country code and no plus sign.
const WHATSAPP='918653157139';
const $=i=>document.getElementById(i),on=(i,e,f)=>$(i).addEventListener(e,f),all=q=>[...document.querySelectorAll(q)];
const root=document.documentElement,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* Navigation */
const menu=o=>{$('links').classList.toggle('open',o);$('burger').setAttribute('aria-expanded',o)};
on('burger','click',()=>menu(!$('links').classList.contains('open')));
on('links','click',()=>menu(false));
addEventListener('keydown',e=>{if(e.key==='Escape')menu(false)});
document.addEventListener('click',e=>{if(!e.target.closest('nav'))menu(false)});
let heroIn=true,helloIn=false;
const dock=()=>$('dock').classList.toggle('on',!heroIn&&!helloIn);
new IntersectionObserver(([e])=>{heroIn=e.isIntersecting;$('nav').classList.toggle('off',!heroIn);dock()},{rootMargin:'-80px 0px 0px'}).observe($('top'));
new IntersectionObserver(([e])=>{helloIn=e.isIntersecting||e.boundingClientRect.top<0;dock()}).observe($('hello'));

/* Hero: fit the headline, drag the line */
const hero=$('top'),rest=()=>parseFloat(getComputedStyle(hero).getPropertyValue('--rest'));
const S=[50,60,70,80,90,100,110,120,130,140,150];let em=[],size=0;
const small=()=>innerWidth<821,edge=()=>Math.max(innerWidth*.04,20,small()?0:(innerWidth-1360)/2),inset=()=>small()?innerWidth*.13+26:innerWidth*.344;
const place=v=>{const r=rest(),l=edge(),n=inset();return v<=r?l+(n-l)*v/r:n+(v-r)/100*innerWidth};
function shape(v){if(!size)return;const n=(innerWidth-place(v)-edge())/size,b=$('big').style;let i=0;while(i<9&&n>em[i+1])i++;
 b.fontStretch=Math.max(50,Math.min(150,S[i]+10*(n-em[i])/(em[i+1]-em[i])))+'%';b.transform=v>rest()?`translateX(${place(v)-inset()}px)`:''}
function fit(){if(root.classList.contains('bad'))return;const b=$('big').style;b.transform='';b.fontSize='100px';
 em=S.map(s=>{b.fontStretch=s+'%';return $('big').getBoundingClientRect().width/100});
 size=Math.min((innerWidth-inset()-edge())/em[small()?2:4],hero.clientHeight*(small()?.13:.215));b.fontSize=size+'px';shape(+$('sp').value)}
const setX=v=>{v=Math.max(0,Math.min(100,v));hero.style.setProperty('--x',v+'%');hero.style.setProperty('--s',Math.max(0,1-v/rest()));$('sp').value=v;shape(v);$('b0').setAttribute('aria-pressed',v>=50);$('b1').setAttribute('aria-pressed',v<50)};
let W=innerWidth;addEventListener('resize',()=>{if(innerWidth!==W){W=innerWidth;fit();if(!root.classList.contains('bad'))setX(rest())}});
let touched=false;on('sp','input',e=>{stop();setX(+e.target.value)});
on('bar','pointerdown',e=>{e.preventDefault();stop();const b=$('bar'),r=hero.getBoundingClientRect();b.setPointerCapture(e.pointerId);
 const mv=e=>setX((e.clientX-r.left)/r.width*100),up=()=>{b.removeEventListener('pointermove',mv);b.removeEventListener('pointerup',up);b.removeEventListener('pointercancel',up)};
 b.addEventListener('pointermove',mv);b.addEventListener('pointerup',up);b.addEventListener('pointercancel',up)});
setX(rest());fit();document.fonts.ready.then(fit);
let anim=0;const stop=()=>{touched=true;cancelAnimationFrame(anim)};
const glide=(to,ms,then)=>{cancelAnimationFrame(anim);if(calm){setX(to);return}const a=+$('sp').value,t0=performance.now();anim=requestAnimationFrame(function f(t){const k=Math.min(1,Math.max(0,(t-t0)/ms));setX(a+(to-a)*(k<.5?4*k**3:1-(2-2*k)**3/2));if(k<1)anim=requestAnimationFrame(f);else if(then)then()})};
on('b0','click',()=>{stop();glide(innerWidth<821?86:92,900)});on('b1','click',()=>{stop();glide(0,900)});
// Plays once: the old site comes out, then the new one takes over
if(!calm)setTimeout(()=>{if(!touched&&scrollY<200)glide(innerWidth<821?80:68,1300,()=>setTimeout(()=>{if(!touched)glide(rest(),1500)},450))},1200);

/* Ruin and repair */
function ruin(){stop();const go=()=>{const o=root.classList.toggle('bad');setX(o?100:rest());scrollTo({top:0,behavior:'instant'});if(!o)fit()};
 if(document.startViewTransition&&!calm)document.startViewTransition(go);else go()}
all('[data-ruin]').forEach(b=>b.addEventListener('click',ruin));

/* Hero name box: opens the live preview with the name filled in */
on('quick','submit',e=>{e.preventDefault();const v=$('h-name').value.trim();if(v){$('t-name').value=v;$('t-name').dispatchEvent(new Event('input',{bubbles:true}))}$('try').scrollIntoView();$('t-name').focus({preventScroll:true})});

/* Brand sampler: one set of variables dresses every item */
const looks={bold:['Bold','Anybody,"Arial Black",sans-serif',900,'115%','-.02em','none',1],classic:['Classic','"DM Serif Display",Georgia,serif',400,'100%','0','none',1.16],fresh:['Friendly','Fredoka,"Trebuchet MS",sans-serif',600,'100%','-.01em','none',1.14],premium:['Premium','"Tenor Sans",Optima,sans-serif',400,'100%','.1em','uppercase',.84]};
const hues=[['Tomato','#d23a1a','#fff','#fdeae4','#ffc24a','#ffc6da'],['Green','#17523f','#fff','#e6f1ea','#f0b944','#cde6d3'],['Blue','#1d49d6','#fff','#e4ecff','#ffd84d','#cbdaff'],['Plum','#6a1f5c','#fff','#f7e6f3','#ff9f7a','#eecbe6'],['Black','#1c1a1e','#f6efe4','#eeebe6','#d9b27c','#e2d8c9']];
let look='bold',hue=0;const scene=$('scene'),val=i=>$(i).value.trim(),shown=i=>val(i)||$(i).placeholder;
function dress(){const L=looks[look],H=hues[hue],n=shown('t-name'),d=shown('t-do'),t=shown('t-town'),draft=$('draft'),set=(k,v)=>{scene.style.setProperty(k,v);draft.style.setProperty(k,v)},long=x=>Math.max(...x.split(/\s+/).map(w=>w.length));
 scene.dataset.look=look;root.style.setProperty('--tint',H[5]);[['--f',L[1]],['--fw',L[2]],['--fs',L[3]],['--ls',L[4]],['--tt',L[5]],['--m',H[1]],['--on',H[2]],['--p',H[3]],['--a',H[4]]].forEach(x=>set(...x));
 set('--k',L[6]*Math.min(1,14/n.length,10/long(n)));set('--k2',L[6]*Math.min(1,7/long(d),17/d.length));
 const ini=n.split(/\s+/).filter(w=>/[\p{L}\d]/u.test(w)).slice(0,2).map(w=>[...w][0]).join('')||'B',url=(n.toLowerCase().replace(/&/g,'and').replace(/[^a-z0-9]/g,'')||'yourbusiness')+'.in',put=(a,x)=>scene.querySelectorAll(`[data-${a}]`).forEach(e=>e.textContent=x);
 put('i',ini);put('n',n);put('l',`${d}, ${t}`);put('d',d);put('t',`In ${t}. Open today.`);put('u',url);put('a',`${t}. Visit us at ${url}`);
 const say=(q,x)=>draft.querySelector(q).textContent=x;say('[data-nm]',n);say('[data-do]',d.toLowerCase());say('[data-tw]',t);say('[data-hd]',`${d} in ${t}, done right.`);$('du').textContent=url;
 for(const b of $('looks').children)b.setAttribute('aria-pressed',b.dataset.k===look);for(const b of $('dots').children)b.setAttribute('aria-pressed',+b.dataset.k===hue)}
$('looks').innerHTML=Object.entries(looks).map(([k,l])=>`<button type="button" data-k="${k}" style='font-family:${l[1]};font-weight:${l[2]}'>${l[0]}</button>`).join('');
$('dots').innerHTML=hues.map((h,i)=>`<button type="button" data-k="${i}" aria-label="${h[0]}" style="--d:${h[1]}"></button>`).join('');
on('looks','click',e=>{const b=e.target.closest('button');if(b){look=b.dataset.k;dress()}});
on('dots','click',e=>{const b=e.target.closest('button');if(b){hue=+b.dataset.k;dress()}});
on('mixup','click',()=>{const other=(a,x)=>{const o=a.filter(y=>y!==x);return o[Math.random()*o.length|0]};look=other(Object.keys(looks),look);hue=other([0,1,2,3,4],hue);dress()});
on('t-name','input',()=>{const x=$('t-name').value;$('r-biz').value=x||'Roy Electricals';$('q-biz').value=x;dress();climb();link()});
on('t-do','input',()=>{$('q-sell').value=$('t-do').value;dress();climb();link()});
on('t-town','input',()=>{$('q-town').value=$('t-town').value;dress();climb();link()});
all('[data-want]').forEach(a=>a.addEventListener('click',()=>{$('n1').checked=true;link()}));

/* Udaipur Tiles: swap two tiles at a time */
let order=[...Array(12).keys()],sel=-1;const laid=()=>order.every((n,i)=>n===i);
function tiles(){$('tl').classList.toggle('mix',!laid());$('mix').textContent=laid()?'Shuffle them':'Lay them for me';$('tl').innerHTML=order.map((n,i)=>`<button type="button" data-i="${i}" aria-label="Tile ${n+1}" style="--px:${n%4*100/3}%;--py:${(n/4|0)*50}%"></button>`).join('')}
on('mix','click',()=>{sel=-1;if(laid()){for(let i=11;i>0;i--){const j=Math.random()*i|0;[order[i],order[j]]=[order[j],order[i]]}$('tlo').textContent='Tap two tiles to swap them.'}else{order.sort((a,b)=>a-b);$('tlo').textContent='Done. We are quite good at this.'}tiles()});
on('tl','click',e=>{const b=e.target.closest('button');if(!b)return;if(laid()){$('tlo').textContent='Shuffle them first.';return}const i=+b.dataset.i;if(sel<0){sel=i;b.classList.add('sel');return}
 [order[i],order[sel]]=[order[sel],order[i]];sel=-1;tiles();$('tl').children[i].focus({preventScroll:true});if(laid())$('tlo').textContent='Perfectly laid. You could work at the showroom.'});

/* Bhagat Jee Steels: the name expands as it heats */
const stops=[[0,[190,196,206]],[.33,[190,66,44]],[.7,[255,122,26]],[1,[255,240,205]]];
function heat(){const c=+$('heat').value,t=(c-25)/1475;let i=0;while(i<2&&t>stops[i+1][0])i++;const [a,x]=stops[i],[b,y]=stops[i+1],k=(t-a)/(b-a),s=$('st').style;
 s.fontStretch=66+84*t+'%';s.color=`rgb(${x.map((v,j)=>Math.round(v+(y[j]-v)*k))})`;s.textShadow=c>500?`0 0 ${t*46}px rgba(255,106,19,${t*.8})`:'none';$('glow').style.opacity=t*.7;
 $('ho').textContent=c.toLocaleString('en-IN')+' °C. '+(c<525?'Cold. Drag to the right.':c<1000?'Glowing, and growing.':c<1300?'Hot enough to roll.':c<1450?'Careful now.':'About to melt. So is the headline.')}
on('heat','input',heat);

/* Elara: outfits for the name, opinions from the stylist */
on('wear','click',e=>{const b=e.target.closest('button');if(!b)return;$('el').className=b.dataset.w;for(const x of $('wear').children)x.setAttribute('aria-pressed',x===b)});
const lines=['Lovely choice. Where are you wearing it?','A wedding? Add the gold earrings.','Skip the belt. Trust me.','You already own shoes for this.','Size M. We both know it.','Shall I put it in your bag?'];let li=0;
on('shopb','click',e=>{const s=$('shop'),r=s.getBoundingClientRect(),key=!e.detail,x=key?r.width/2:e.clientX-r.left,y=key?r.height/2:e.clientY-r.top;s.querySelectorAll('.bub').forEach((b,i,a)=>{if(i<a.length-1)b.remove()});
 const b=document.createElement('div');b.className='bub';b.textContent=lines[li];b.style.left=Math.min(x,Math.max(8,r.width-262))+'px';b.style.bottom=Math.min(r.height-y,r.height-76)+'px';s.append(b);$('sho').textContent=`“${lines[li]}”`;li=(li+1)%lines.length});

/* 48 hours: the date is worked out from the visitor's own clock */
function due(){const d=new Date(Date.now()+48*36e5),t=d.toLocaleTimeString('en-IN',{hour:'numeric',minute:'2-digit',hour12:true}),x=d.toLocaleDateString('en-IN',{weekday:'long',day:'numeric',month:'long'})+', '+t;all('#due,.due2').forEach(e=>e.textContent=x)}
due();setInterval(due,20000);
const hours=[[0,'You message us','Tell us what you sell, and send your photos and contact details.'],[6,'We plan the page','We decide what a customer should see first, second and third.'],[18,'We write the words','Clear ones. Nobody gets called a “leading company”.'],[32,'We design it','Your colours, your photos, and buttons people can find.'],[48,'Your draft is ready','A link lands on your WhatsApp. Open it, share it and tell us what to change.']];
$('tk').innerHTML=hours.map(h=>`<button type="button" data-h="${h[0]}" style="--h:${h[0]/.48}%" aria-label="Hour ${h[0]}">${h[0]}</button>`).join('');
let clock=0,step=-1;
function hour(v){let s=0;while(s<4&&v>=hours[s+1][0])s++;$('hh').textContent=Math.round(v);$('hrs').value=v;$('draft').dataset.s=s;
 if(s!==step){step=s;$('ft').textContent=hours[s][1];$('fd').textContent=hours[s][2];[...$('tk').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===s))}}
function run(to,ms){cancelAnimationFrame(clock);if(calm)return hour(to);const a=+$('hrs').value,t0=performance.now();clock=requestAnimationFrame(function f(t){const k=Math.min(1,Math.max(0,(t-t0)/ms));hour(a+(to-a)*k);if(k<1)clock=requestAnimationFrame(f)})}
on('hrs','input',e=>{cancelAnimationFrame(clock);hour(+e.target.value)});on('tk','click',e=>{const b=e.target.closest('button');if(b)run(+b.dataset.h,600)});
// Plays through once when it comes into view
if(calm)hour(48);else{hour(0);const io=new IntersectionObserver(([e])=>{if(e.isIntersecting){io.disconnect();setTimeout(()=>{if(+$('hrs').value===0)run(48,6500)},900)}},{threshold:.5});io.observe($('draft'))}

/* Services: tap a poster to add it to the enquiry */
all('[data-pick]').forEach(b=>b.addEventListener('click',()=>{const c=$(b.dataset.pick);c.checked=!c.checked;link()}));

/* Search results */
const jobs=['Say what you sell and where in the title','Claim your Google Business Profile','Give each main product its own page','Make it fast and easy on a phone','Ask happy customers for reviews'],others=[['Business directory','Last updated in 2014'],['A shop two towns away','Open, but not close'],['Somebody’s old blog','“My weekend in 2011”'],['A marketplace page','Out of stock'],['A photo of a menu','Not even the right menu']];
$('jobs').innerHTML=jobs.map((j,i)=>`<label><input type="checkbox" id="j${i}"><span>${j}</span></label>`).join('');
$('rk').innerHTML=others.map(o=>`<div><b>${o[0]}</b><small>${o[1]}</small></div>`).join('')+'<div class="me"><b></b><small></small></div>';
const rows=[...$('rk').children],me=rows.pop();
function climb(){const n=jobs.filter((j,i)=>$('j'+i).checked).length,pos=5-n,name=val('r-biz')||'Your business',what=shown('t-do'),town=shown('t-town');
 $('rq').textContent=`${what} in ${town}`.toLowerCase();me.children[0].textContent=name;me.children[1].textContent=$('j0').checked?`${what} in ${town}`:'Home';
 me.style.transform=`translateY(${pos*64}px)`;rows.forEach((r,i)=>r.style.transform=`translateY(${(i<pos?i:i+1)*64}px)`);
 $('rko').textContent=n===0?`${name} is at the bottom. Switch on a job.`:n<5?`Up ${n} ${n===1?'place':'places'}. Keep going.`:`${name} is on top. That was five real jobs, no magic.`}
on('jobs','change',climb);on('r-biz','input',()=>{$('q-biz').value=$('r-biz').value;climb();link()});

/* Enquiry */
const needs=all('[name=need]');
function text(){const nd=needs.filter(x=>x.checked).map(x=>x.value),n=val('q-name'),b=val('q-biz'),s=val('q-sell'),t=val('q-town');
 return `Hello! I'm ${n}${b?' from '+b:''}.`+(s?` We sell ${s}${t?' in '+t:''}.`:t?` We are in ${t}.`:'')+(nd.length?` We need ${nd.length>1?nd.slice(0,-1).join(', ')+' and '+nd.at(-1):nd[0]}.`:'')}
function link(){const n=needs.filter(x=>x.checked).length;all('[data-pick]').forEach(b=>b.setAttribute('aria-pressed',$(b.dataset.pick).checked));$('pk').textContent=n?`${n} picked. We will price ${n>1?'them together':'it for you'}.`:'Nothing picked yet. Tap a card.';
 $('wa').href=`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(text())}`}
all('[data-need]').forEach(a=>a.addEventListener('click',()=>{$(a.dataset.need).checked=true;link()}));
const ok=()=>{if(val('q-name'))return true;$('msg').textContent='Add your name so we know who is writing.';$('q-name').focus();return false};
on('f','input',link);on('f','submit',e=>e.preventDefault());on('wa','click',e=>{if(!ok())e.preventDefault()});
on('cp','click',async()=>{if(!ok())return;try{await navigator.clipboard.writeText(text());$('msg').textContent='Message copied.'}catch{$('msg').textContent='Copying was blocked. Use Open in WhatsApp instead.'}});

/* The logo's eyes follow the pointer */
const eyes=all('.eyes');addEventListener('pointermove',e=>{for(const s of eyes){const r=s.getBoundingClientRect(),x=e.clientX-r.left-r.width/2,y=e.clientY-r.top-r.height*.65,d=Math.hypot(x,y)||1,k=Math.min(3.6,d/22);for(const p of s.querySelectorAll('.pu'))p.style.transform=`translate(${x/d*k-2}px,${y/d*k}px)`}},{passive:true});

/* Closing name stretches towards the pointer */
$('end').innerHTML=[...'PHATAPHAT'].map((c,i)=>`<span style="--n:${i}">${c}</span>`).join('');const letters=[...$('end').children];
on('end','pointermove',e=>{const mid=letters.map(l=>{const r=l.getBoundingClientRect();return r.left+r.width/2});letters.forEach((l,i)=>l.style.fontStretch=Math.max(50,120-Math.abs(e.clientX-mid[i])/innerWidth*260)+'%')});
on('end','pointerleave',()=>letters.forEach(l=>l.style.fontStretch=''));

dress();tiles();heat();climb();link();
}
