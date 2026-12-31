{
// The firm's WhatsApp number, with country code and no plus sign. Also in js/main.js.
const WHATSAPP='918653157139';
const $=i=>document.getElementById(i),all=q=>[...document.querySelectorAll(q)],val=i=>$(i).value.trim()||$(i).placeholder;
const on=(i,e,f)=>$(i).addEventListener(e,f);
all('[data-wa]').forEach(a=>a.href=`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(a.dataset.wa)}`);
new IntersectionObserver(([e])=>{$('nav').classList.toggle('off',!e.isIntersecting);$('dock').classList.toggle('on',!e.isIntersecting)},{rootMargin:'-80px 0px 0px'}).observe($('top'));
// One button pressed at a time inside a group
function seg(id,f){const b=[...$(id).children];b.forEach(x=>x.addEventListener('click',()=>{b.forEach(y=>y.setAttribute('aria-pressed',x===y));f(x.dataset.v)}))}
const live=(ids,f)=>{ids.forEach(i=>on(i,'input',f));f()};
const slug=n=>(n.toLowerCase().replace(/&/g,'and').replace(/[^a-z0-9]/g,'')||'yourbusiness')+'.in';

const demos={
websites(){const put=(q,x)=>$('draft').querySelector(q).textContent=x;live(['w-name','w-do'],()=>{put('[data-nm]',val('w-name'));put('[data-hd]',`${val('w-do')}, done right.`)});seg('w-seg',v=>$('dev').classList.toggle('mob',v==='phone'))},
branding(){const F={b:['Anybody,"Arial Black",sans-serif',900,'112%','-.02em','none',1],c:['"DM Serif Display",Georgia,serif',400,'100%','0','none',1.15],f:['Fredoka,sans-serif',600,'100%','0','none',1.12],p:['"Tenor Sans",Optima,sans-serif',400,'100%','.1em','uppercase',.8]},
 T=[['bold','b','#d23a1a','#fff','#ffc24a','#d23a1a'],['classic','c','#e6f1ea','#17523f','#17523f','#e6f1ea'],['fresh','f','#1d49d6','#fff','#ffd84d','#1d49d6'],['premium','p','#1c1a1e','#f1dcc0','#d9b27c','#1c1a1e'],['fresh','c','#ffc6da','#6a1f5c','#6a1f5c','#ffc6da'],['classic','p','#fff3d6','#8a2f12','#8a2f12','#fff3d6']];
 live(['b-name'],()=>{const n=val('b-name'),ini=n.split(/\s+/).filter(w=>/[\p{L}\d]/u.test(w)).slice(0,2).map(w=>[...w][0]).join('')||'B',lg=Math.max(...n.split(/\s+/).map(w=>w.length));
 $('logos').replaceChildren(...T.map(([look,f,bg,fg,mb,mc])=>{const [ff,w,s,ls,tt,k]=F[f],d=document.createElement('div');d.dataset.look=look;d.style.cssText=`--lb:${bg};--lc:${fg};--mb:${mb};--mc:${mc};--mg:${bg};--f:${ff};--fw:${w};--fs:${s};--ls:${ls};--tt:${tt};--k:${k*Math.min(1,9/lg)}`;
 const m=document.createElement('span'),i=document.createElement('i'),b=document.createElement('b');m.className='mk';b.className='nm';i.textContent=ini;b.textContent=n;m.append(i);d.append(m,b);return d}))})},
print(){live(['c-biz','c-you'],()=>{all('[data-biz]').forEach(e=>e.textContent=val('c-biz'));$('c-n').textContent=val('c-you');$('c-u').textContent=slug(val('c-biz'))});on('flip','click',()=>$('flip').classList.toggle('back'));seg('c-seg',v=>{$('flip').classList.remove('gloss','kraft');if(v!=='matt')$('flip').classList.add(v)});on('c-bl','click',()=>$('c-bl').setAttribute('aria-pressed',$('flip').classList.toggle('bleed')))},
uiux(){const c=all('.fixes input'),T=['A real form we have all met. Can you tell what it wants?','Better. Keep going.','Halfway to a finished order.','One more and people stop calling to ask.','Same form. Now anyone can finish it.'];
 const run=()=>{const n=c.filter(x=>x.checked).length;c.forEach((x,i)=>$('scrn').classList.toggle('x'+(i+1),x.checked));$('u-n').textContent=T[n];const a=x=>c[x].checked;$('u-t').textContent=a(0)?'Where should we deliver?':'Form_Submit_v2';$('u-e').textContent=a(3)?'Add a 10-digit phone number so our driver can call.':'ERR 0x57: invalid param';$('u-b').textContent=a(2)?'Place my order':'OK'};c.forEach(x=>x.addEventListener('change',run));run()},
seo(){const jobs=['Say what you sell and where in the title','Claim your Google Business Profile','Give each main product its own page','Make it fast and easy on a phone','Ask happy customers for reviews'],others=[['Business directory','Last updated in 2014'],['A shop two towns away','Open, but not close'],['An old blog post','From 2011'],['A marketplace page','Out of stock'],['A photo of a menu','No address']];
 $('jobs').innerHTML=jobs.map((j,i)=>`<label><input type="checkbox" id="j${i}"><span>${j}</span></label>`).join('');$('rk').innerHTML=others.map(o=>`<div><b>${o[0]}</b><small>${o[1]}</small></div>`).join('')+'<div class="me"><b></b><small></small></div>';
 const rows=[...$('rk').children],me=rows.pop();
 const climb=()=>{const n=jobs.filter((j,i)=>$('j'+i).checked).length,pos=5-n,name=val('s-name'),what=val('s-do'),town=val('s-town');$('rq').textContent=`${what} in ${town}`.toLowerCase();me.children[0].textContent=name;me.children[1].textContent=$('j0').checked?`${what} in ${town}`:'Home';me.style.transform=`translateY(${pos*64}px)`;rows.forEach((r,i)=>r.style.transform=`translateY(${(i<pos?i:i+1)*64}px)`);
 $('rko').textContent=n===0?`${name} is at the bottom. Switch on a job.`:n<5?`Up ${n} ${n===1?'place':'places'}. Keep going.`:`${name} is at the top, after five real jobs.`};on('jobs','change',climb);
 live(['s-name','s-do','s-town'],()=>{climb();const n=val('s-name'),d=val('s-do'),t=val('s-town'),x=`${d} in ${t} | ${n}`,l=x.length;$('s-u').textContent=slug(n);$('s-t').textContent=x;$('s-p').textContent=`Looking for ${d[0].toLowerCase()+d.slice(1)} in ${t}? See the range at ${n}, ask for a price on WhatsApp or get directions.`;$('s-i').style.width=Math.min(100,l/.7)+'%';$('s-bar').classList.toggle('over',l>60);$('s-l').textContent=`${l} characters. `+(l>60?'Over about 60, the end may be cut off.':'Under about 60, it usually shows in full.')})},
slides(){let i=0,g=false;const S=$('deckd').children,show=()=>{[...S].forEach((s,j)=>{s.hidden=i!==j;s.classList.toggle('aft',g)});$('p-c').textContent=`Slide ${i+1} of ${S.length}`};seg('p-seg',v=>{g=v==='after';show()});on('p-prev','click',()=>{i=(i+S.length-1)%S.length;show()});on('p-next','click',()=>{i=(i+1)%S.length;show()});show()},
care(){const D={oct:[310,18,7,['Added the Diwali lights page','Replaced six product photos','Asked nine customers for reviews']],nov:[365,24,9,['Wrote a guide on choosing fans','Fixed two slow pages','Updated the holiday hours']],dec:[420,31,12,['Added LED panel lights','New photos of the shopfront','Renewed the domain']]},B=[450,45,20];
 const run=v=>{const d=D[v];['k1','k2','k3'].forEach((k,i)=>$(k).textContent=d[i]);['h1','h2','h3'].forEach((k,i)=>$(k).style.width=d[i]/B[i]*100+'%');$('did').replaceChildren(...d[3].map(t=>{const l=document.createElement('li');l.textContent=t;return l}))};seg('k-seg',run);run('dec')}
};
demos[document.body.dataset.demo]?.();

/* What to have ready: ticks become a WhatsApp message */
const T=$('ticks');if(T){const box=[...T.querySelectorAll('input')],low=x=>x[0].toLowerCase()+x.slice(1),run=()=>{const a=box.filter(x=>x.checked).map(x=>low(x.value)),b=box.filter(x=>!x.checked).map(x=>low(x.value));
 $('tn').textContent=b.length?`${a.length} of ${box.length} ready`:'All ready. Send it over.';
 $('ts').href=`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(T.dataset.wa+(a.length?'\n\nI have ready:\n- '+a.join('\n- '):'')+(a.length&&b.length?'\n\nStill to find:\n- '+b.join('\n- '):''))}`};T.addEventListener('change',run);run()}
}
