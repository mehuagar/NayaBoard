{
// The firm's WhatsApp number, with country code and no plus sign.
const WHATSAPP='918653157139'; // also in js/service.js
const $=i=>document.getElementById(i),on=(i,e,f)=>$(i).addEventListener(e,f),all=q=>[...document.querySelectorAll(q)];
const root=document.documentElement,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* Navigation */
let heroIn=true,helloIn=false;
const dock=()=>$('dock').classList.toggle('on',!heroIn&&!helloIn);
new IntersectionObserver(([e])=>{heroIn=e.isIntersecting;$('nav').classList.toggle('off',!heroIn);dock()},{rootMargin:'-80px 0px 0px'}).observe($('top'));
new IntersectionObserver(([e])=>{helloIn=e.isIntersecting||e.boundingClientRect.top<0;dock()}).observe($('hello'));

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
on('t-name','input',()=>{const x=$('t-name').value;$('q-biz').value=x;dress();link()});
on('t-do','input',()=>{$('q-sell').value=$('t-do').value;dress();link()});
on('t-town','input',()=>{$('q-town').value=$('t-town').value;dress();link()});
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
if(calm)hour(48);else{hour(0);const io=new IntersectionObserver(([e])=>{if(e.isIntersecting){io.disconnect();setTimeout(()=>{if(+$('hrs').value===0)run(48,6500)},900)}},{threshold:.5});io.observe($('draft'))}

/* Services: tap a poster to add it to the enquiry */
all('[data-pick]').forEach(b=>b.addEventListener('click',()=>{const c=$(b.dataset.pick);c.checked=!c.checked;link()}));

/* Enquiry */
const needs=all('[name=need]');
function text(){const nd=needs.filter(x=>x.checked).map(x=>x.value),n=val('q-name'),b=val('q-biz'),s=val('q-sell'),t=val('q-town');
 return `Hello! I'm ${n}${b?' from '+b:''}.`+(s?` We sell ${s}${t?' in '+t:''}.`:t?` We are in ${t}.`:'')+(nd.length?` We need ${nd.length>1?nd.slice(0,-1).join(', ')+' and '+nd.at(-1):nd[0]}.`:'')}
function link(){const n=needs.filter(x=>x.checked).length;all('[data-pick]').forEach(b=>b.setAttribute('aria-pressed',$(b.dataset.pick).checked));$('pk').textContent=n?`${n} picked. We will price ${n>1?'them together':'it for you'}.`:'Nothing picked yet. Tap a plus to add a service.';
 $('wa').href=`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(text())}`}
all('[data-need]').forEach(a=>a.addEventListener('click',()=>{$(a.dataset.need).checked=true;link()}));
const ok=()=>{if(val('q-name'))return true;$('msg').textContent='Add your name so we know who is writing.';$('q-name').focus();return false};
on('f','input',link);on('f','submit',e=>e.preventDefault());on('wa','click',e=>{if(!ok())e.preventDefault()});
on('cp','click',async()=>{if(!ok())return;try{await navigator.clipboard.writeText(text());$('msg').textContent='Message copied.'}catch{$('msg').textContent='Copying was blocked. Use Open in WhatsApp instead.'}});

dress();link();
// Links from the service pages arrive with a service already picked, such as ?need=n2#hello
const asked=new URLSearchParams(location.search).get('need');if(needs.some(x=>x.id===asked)){$(asked).checked=true;link()}
}
