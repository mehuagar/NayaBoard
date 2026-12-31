{
// Shared by every page: menu and the closing name
const $=i=>document.getElementById(i),on=(i,e,f)=>$(i).addEventListener(e,f),all=q=>[...document.querySelectorAll(q)];
const menu=o=>{$('links').classList.toggle('open',o);$('burger').setAttribute('aria-expanded',o)};
on('burger','click',()=>menu(!$('links').classList.contains('open')));
on('links','click',()=>menu(false));
addEventListener('keydown',e=>{if(e.key==='Escape')menu(false)});
document.addEventListener('click',e=>{if(!e.target.closest('nav'))menu(false)});

/* The closing name lands letter by letter the first time it is seen */
const end=$('end');if(!matchMedia('(prefers-reduced-motion:reduce)').matches){end.classList.add('wait');new IntersectionObserver(([e],o)=>{if(e.isIntersecting){o.disconnect();end.classList.replace('wait','go')}},{threshold:.4}).observe(end)}
/* The floating buttons on phones step aside for the footer */
new IntersectionObserver(([e])=>document.body.classList.toggle('foot',e.isIntersecting)).observe(document.querySelector('footer'));
}
