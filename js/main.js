{
// The firm's WhatsApp number, with country code and no plus sign.
const WHATSAPP='918653157139'; // also in js/service.js
const $=i=>document.getElementById(i),on=(i,e,f)=>$(i).addEventListener(e,f),all=q=>[...document.querySelectorAll(q)];
const root=document.documentElement,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* Navigation */
let heroIn=true,helloIn=false;
const dock=()=>$('dock').classList.toggle('on',!heroIn&&!helloIn);
const mv=()=>$('nav').classList.toggle('mv',scrollY>24);addEventListener('scroll',mv,{passive:true});mv();
new IntersectionObserver(([e])=>{heroIn=e.isIntersecting;if(roll&&!held)heroIn?roll.play():roll.pause();$('nav').classList.toggle('off',!heroIn);dock()},{rootMargin:'-80px 0px 0px'}).observe($('top'));
new IntersectionObserver(([e])=>{helloIn=e.isIntersecting||e.boundingClientRect.top<0;dock()}).observe($('hello'));

/* Hero: the shop opens once per visit, its window scrolls through our real work, and the sign takes the visitor's name */
const street=$('street');let seen=false;try{seen=sessionStorage.getItem('open')==='1'}catch{}
if(calm||seen||location.hash)street.classList.add('done');else{const go=()=>{if(street.classList.contains('on'))return;street.classList.add('on');setTimeout(()=>street.classList.add('done'),1700);try{sessionStorage.setItem('open','1')}catch{}};
 Promise.all([...street.querySelectorAll('img')].map(i=>i.decode().catch(()=>{}))).then(()=>setTimeout(go,350));setTimeout(go,3500)}
const sites=[['elara','joinelara.com'],['udaipur','udaipurtiles.in'],['bhagat','bhagatjeesteels.com']];
let site=0,roll=null,held=calm;const pg=$('pg'),tabs=[...$('tabs').querySelectorAll('button:not(.hold)')];
function play(){roll?.cancel();if(calm)return;const im=pg.firstElementChild,end=im.offsetHeight-pg.clientHeight;if(end<=0)return;
 roll=im.animate([{transform:'none',offset:0},{transform:'none',offset:.14},{transform:`translateY(${-end}px)`,offset:.94},{transform:`translateY(${-end}px)`,offset:1}],{duration:15000,delay:street.classList.contains('done')?0:2400,easing:'linear',fill:'both'});roll.onfinish=()=>open((site+1)%sites.length);if(held||!heroIn)roll.pause()}
function open(i){site=i;const [k,u]=sites[i],im=new Image;im.src=`img/${k}-long.webp`;im.width=1100;im.height=2573;im.alt='';
 im.decode().catch(()=>{}).then(()=>{if(site!==i)return;roll?.cancel();pg.replaceChildren(im);if(!calm)pg.animate([{opacity:.2},{opacity:1}],350);pg.href=`https://${u}/`;pg.setAttribute('aria-label',`Visit ${u}`);tabs.forEach((b,n)=>b.setAttribute('aria-pressed',n===i));play()})}
const hold=x=>{held=x;$('hold').classList.toggle('off',x);$('hold').setAttribute('aria-label',x?'Play':'Pause');if(roll)held||!heroIn?roll.pause():roll.play()};
if(calm)$('hold').remove();else{on('hold','click',()=>hold(!held));let w=innerWidth;addEventListener('resize',()=>{if(innerWidth!==w){w=innerWidth;play()}});const f=pg.firstElementChild;f.complete?play():f.onload=play}
tabs.forEach((b,i)=>b.addEventListener('click',()=>open(i)));
const board=()=>{const n=$('sn').value.trim().length;$('sn').style.setProperty('--k',Math.min(1,11/Math.max(n,1)))};
on('sn','input',()=>{$('t-name').value=$('sn').value;$('q-biz').value=$('sn').value;board();dress();link()});

/* Brand sampler: one set of variables dresses every item */
const looks={bold:['Bold','Anybody,"Arial Black",sans-serif',900,'115%','-.02em','none',1],classic:['Classic','"DM Serif Display",Georgia,serif',400,'100%','0','none',1.16],fresh:['Friendly','Fredoka,"Trebuchet MS",sans-serif',600,'100%','-.01em','none',1.14],premium:['Premium','"Tenor Sans",Optima,sans-serif',400,'100%','.1em','uppercase',.84]};
const hues=[['Tomato','#d23a1a','#fff','#fdeae4','#ffc24a','#ffe0d6'],['Green','#17523f','#fff','#e6f1ea','#f0b944','#cde6d3'],['Blue','#1d49d6','#fff','#e4ecff','#ffd84d','#cbdaff'],['Plum','#6a1f5c','#fff','#f7e6f3','#ff9f7a','#eecbe6'],['Black','#1c1a1e','#f6efe4','#eeebe6','#d9b27c','#e2d8c9']];
let look='bold',hue=0,chosen=false;const scene=$('scene'),val=i=>$(i).value.trim(),shown=i=>val(i)||$(i).placeholder;
function dress(){const L=looks[look],H=hues[hue],n=shown('t-name'),d=shown('t-do'),t=shown('t-town'),draft=$('draft'),set=(k,v)=>{scene.style.setProperty(k,v);draft.style.setProperty(k,v)},long=x=>Math.max(...x.split(/\s+/).map(w=>w.length));
 scene.dataset.look=look;root.style.setProperty('--tint',H[5]);[['--f',L[1]],['--fw',L[2]],['--fs',L[3]],['--ls',L[4]],['--tt',L[5]],['--m',H[1]],['--on',H[2]],['--p',H[3]],['--a',H[4]]].forEach(x=>set(...x));
 set('--k',L[6]*Math.min(1,14/n.length,10/long(n)));set('--k2',L[6]*Math.min(1,7/long(d),17/d.length));
 const ini=n.split(/\s+/).filter(w=>/[\p{L}\d]/u.test(w)).slice(0,2).map(w=>[...w][0]).join('')||'B',url=(n.toLowerCase().replace(/&/g,'and').replace(/[^a-z0-9]/g,'')||'yourbusiness')+'.in',put=(a,x)=>scene.querySelectorAll(`[data-${a}]`).forEach(e=>e.textContent=x);
 put('i',ini);put('n',n);put('l',`${d}, ${t}`);put('d',d);put('t',`In ${t}. Open today.`);put('u',url);put('a',`${t}. Visit us at ${url}`);
 const say=(q,x)=>draft.querySelector(q).textContent=x;say('[data-nm]',n);say('[data-do]',d.toLowerCase());say('[data-tw]',t);say('[data-hd]',`${d} in ${t}, done right.`);$('du').textContent=url;
 for(const b of $('looks').children)b.setAttribute('aria-pressed',b.dataset.k===look);for(const b of $('dots').children)b.setAttribute('aria-pressed',+b.dataset.k===hue)}
$('looks').innerHTML=Object.entries(looks).map(([k,l])=>`<button type="button" data-k="${k}" style='font-family:${l[1]};font-weight:${l[2]}'>${l[0]}</button>`).join('');
$('dots').innerHTML=hues.map((h,i)=>`<button type="button" data-k="${i}" aria-label="${h[0]}" style="--d:${h[1]}"></button>`).join('');
on('looks','click',e=>{const b=e.target.closest('button');if(b){look=b.dataset.k;chosen=true;dress();link()}});
on('dots','click',e=>{const b=e.target.closest('button');if(b){hue=+b.dataset.k;chosen=true;dress();link()}});
on('mixup','click',()=>{const other=(a,x)=>{const o=a.filter(y=>y!==x);return o[Math.random()*o.length|0]};look=other(Object.keys(looks),look);hue=other([0,1,2,3,4],hue);chosen=true;dress();link()});
on('t-name','input',()=>{const x=$('t-name').value;$('q-biz').value=x;$('sn').value=x;board();dress();link()});
on('t-do','input',()=>{$('q-sell').value=$('t-do').value;dress();link()});
on('t-town','input',()=>{$('q-town').value=$('t-town').value;dress();link()});
// A link that opens the site with this business already dressed up
const lookUrl=()=>{const u=new URL(location.pathname,location.origin),q=u.searchParams;q.set('shop',shown('t-name'));q.set('sell',shown('t-do'));q.set('town',shown('t-town'));q.set('look',look);q.set('colour',hues[hue][0].toLowerCase());u.hash='try';return u.href};
on('share','click',async()=>{const url=lookUrl(),say=t=>$('shmsg').textContent=t;
 if(navigator.share&&matchMedia('(pointer:coarse)').matches){try{await navigator.share({title:`${shown('t-name')}, dressed up by Phataphat`,url})}catch{}return}
 try{await navigator.clipboard.writeText(url);say('Link copied. Whoever opens it sees this exact look.')}catch{say(url)}});
all('[data-want]').forEach(a=>a.addEventListener('click',()=>{$('n1').checked=true;link()}));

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
if(calm)hour(48);else{hour(0);const io=new IntersectionObserver(([e])=>{if(e.isIntersecting){io.disconnect();setTimeout(()=>{if(+$('hrs').value===0)run(48,6500)},350)}},{threshold:.35});io.observe($('draft'))}

/* Services: tap a poster to add it to the enquiry */
all('[data-pick]').forEach(b=>b.addEventListener('click',()=>{const c=$(b.dataset.pick);c.checked=!c.checked;link()}));

/* Enquiry */
const needs=all('[name=need]');
function text(){const nd=needs.filter(x=>x.checked).map(x=>x.value),n=val('q-name'),b=val('q-biz'),s=val('q-sell'),t=val('q-town');
 return `Hello! I'm ${n}${b?' from '+b:''}.`+(s?` We sell ${s}${t?' in '+t:''}.`:t?` We are in ${t}.`:'')+(nd.length?` We need ${nd.length>1?nd.slice(0,-1).join(', ')+' and '+nd.at(-1):nd[0]}.`:'')+(chosen?` I liked the ${looks[look][0]} look in ${hues[hue][0].toLowerCase()}.`:'')}
function link(){const n=needs.filter(x=>x.checked).length;all('[data-pick]').forEach(b=>b.setAttribute('aria-pressed',$(b.dataset.pick).checked));$('pk').textContent=n?`${n} picked. We will price ${n>1?'them together':'it for you'}.`:'Nothing picked yet. Tap a plus to add a service.';
 $('wa').href=`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(text())}`}
all('[data-need]').forEach(a=>a.addEventListener('click',()=>{$(a.dataset.need).checked=true;link()}));
const ok=()=>{if(val('q-name'))return true;$('msg').textContent='Add your name so we know who is writing.';$('q-name').focus();return false};
on('f','input',link);on('f','submit',e=>e.preventDefault());on('wa','click',e=>{if(!ok())e.preventDefault()});
on('cp','click',async()=>{if(!ok())return;try{await navigator.clipboard.writeText(text());$('msg').textContent='Message copied.'}catch{$('msg').textContent='Copying was blocked. Use Open in WhatsApp instead.'}});

// Shared looks arrive as ?shop=...&sell=...&town=...&look=...&colour=...
const ask=new URLSearchParams(location.search);
for(const [k,t,q] of [['shop','t-name','q-biz'],['sell','t-do','q-sell'],['town','t-town','q-town']]){const x=(ask.get(k)||'').slice(0,$(t).maxLength).trim();if(x){$(t).value=x;$(q).value=x;if(k==='shop')$('sn').value=x}}
if(Object.hasOwn(looks,ask.get('look')||'')){look=ask.get('look');chosen=true}
const col=hues.findIndex(h=>h[0].toLowerCase()===ask.get('colour'));if(col>=0){hue=col;chosen=true}
board();dress();link();
// Links from the service pages arrive with a service already picked, such as ?need=n2#hello
const asked=ask.get('need');if(needs.some(x=>x.id===asked)){$(asked).checked=true;link()}
}
