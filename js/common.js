{
// Shared by every page: menu, logo eyes and the closing name
const $=i=>document.getElementById(i),on=(i,e,f)=>$(i).addEventListener(e,f),all=q=>[...document.querySelectorAll(q)];
const menu=o=>{$('links').classList.toggle('open',o);$('burger').setAttribute('aria-expanded',o)};
on('burger','click',()=>menu(!$('links').classList.contains('open')));
on('links','click',()=>menu(false));
addEventListener('keydown',e=>{if(e.key==='Escape')menu(false)});
document.addEventListener('click',e=>{if(!e.target.closest('nav'))menu(false)});

/* The logo's eyes follow the pointer */
const eyes=all('.eyes');addEventListener('pointermove',e=>{for(const s of eyes){const r=s.getBoundingClientRect(),x=e.clientX-r.left-r.width/2,y=e.clientY-r.top-r.height*.65,d=Math.hypot(x,y)||1,k=Math.min(3.6,d/22);for(const p of s.querySelectorAll('.pu'))p.style.transform=`translate(${x/d*k-2}px,${y/d*k}px)`}},{passive:true});

/* Closing name stretches towards the pointer */
$('end').innerHTML=[...'PHATAPHAT'].map((c,i)=>`<span style="--n:${i}">${c}</span>`).join('');const letters=[...$('end').children];
on('end','pointermove',e=>{const mid=letters.map(l=>{const r=l.getBoundingClientRect();return r.left+r.width/2});letters.forEach((l,i)=>l.style.fontStretch=Math.max(50,120-Math.abs(e.clientX-mid[i])/innerWidth*260)+'%')});
on('end','pointerleave',()=>letters.forEach(l=>l.style.fontStretch=''));
}
