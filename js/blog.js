{
// Copy buttons and tick lists inside articles
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{const p=b.parentElement.querySelector('p');let ok=true;
 try{await navigator.clipboard.writeText(p.textContent)}catch{const r=document.createRange();r.selectNodeContents(p);const s=getSelection();s.removeAllRanges();s.addRange(r);ok=document.execCommand('copy')}
 b.textContent=ok?'Copied':'Press and hold the text to copy';clearTimeout(b.t);b.t=setTimeout(()=>b.textContent='Copy this message',2400)}));
document.querySelectorAll('.tally').forEach(t=>{const x=[...t.querySelectorAll('input')],o=t.querySelector('.tot'),d=t.dataset;
 t.addEventListener('change',()=>{const n=x.filter(i=>i.checked).length;o.textContent=n===0?d.none:n===x.length?d.all:`${n} ${d.some}`})});
}
