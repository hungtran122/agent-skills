/* Swiss runtime: motion order, counters, deck navigation or page reveal, text editor. */
const CFG=JSON.parse(document.getElementById('cfg').textContent);
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const ROOT=document.getElementById('root'),PARTS=()=>$$(CFG.format==='deck'?'.slide':'section',ROOT);
const CHROME='.guides,.foot[data-auto]';
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const clean=n=>{const c=n.cloneNode(true);
  $$(CHROME,c).forEach(x=>x.remove());
  [c,...$$('*',c)].forEach(x=>{x.removeAttribute('contenteditable');x.classList.remove('live');if(x.matches('[data-in]')&&!x.hasAttribute('data-d'))x.style.removeProperty('--d');if(x.getAttribute('style')==='')x.removeAttribute('style');if(x.getAttribute('class')==='')x.removeAttribute('class');});
  $$('.count',c).forEach(x=>{x.textContent=fmt(+x.dataset.to,x);});
  return c;};
/* numbers follow the document language: 60012.33 -> 60.012,33 in vi. data-plain skips grouping (years). */
function fmt(v,el){const d=(el.dataset.to.split('.')[1]||'').length;
  return v.toLocaleString(document.documentElement.lang||'en',{minimumFractionDigits:d,maximumFractionDigits:d,useGrouping:!('plain'in el.dataset)});}

try{const h=localStorage.getItem(CFG.key);if(h)ROOT.innerHTML=h;}catch(e){}

/* stagger by document order; data-d="0.8" overrides */
PARTS().forEach(p=>{const k=$$('[data-in]',p),step=Math.min(.1,1/Math.max(1,k.length));
  k.forEach((el,i)=>el.style.setProperty('--d',(el.dataset.d||(.1+i*step).toFixed(2))+'s'));});
$$('.wire,.arc').forEach(w=>w.setAttribute('pathLength','1'));

function count(part){$$('.count',part).forEach(el=>{
  cancelAnimationFrame(el._r);clearTimeout(el._t);
  const to=+el.dataset.to,from=+(el.dataset.from||0),dur=+(el.dataset.dur||1300),end=()=>{el.textContent=fmt(to,el);el._busy=false;};
  if(still)return end();
  el._busy=true;el.textContent=fmt(from,el);const t0=performance.now()+300;
  const f=t=>{const p=Math.min(1,Math.max(0,(t-t0)/dur));el.textContent=fmt(from+(to-from)*(1-(1-p)**3),el);if(p<1)el._r=requestAnimationFrame(f);};
  el._r=requestAnimationFrame(f);el._t=setTimeout(end,dur+500);});}
addEventListener('beforeprint',()=>$$('.count').forEach(el=>{cancelAnimationFrame(el._r);clearTimeout(el._t);el.textContent=fmt(+el.dataset.to,el);el._busy=false;}));

/* ---------- deck ---------- */
const deck=CFG.format==='deck'?{
  i:0,s:PARTS(),
  show(n){this.i=Math.max(0,Math.min(n,this.s.length-1));this.s.forEach((x,k)=>x.classList.toggle('live',k===this.i));
    try{history.replaceState(null,'','#'+(this.i+1));}catch(e){}count(this.s[this.i]);}
}:null;
if(deck){
  const mark=document.getElementById('mark').innerHTML;
  deck.s.forEach((s,i)=>{
    if(CFG.guides)s.insertAdjacentHTML('afterbegin','<div class="guides">'+'<i></i>'.repeat(12)+'</div>');
    if(s.dataset.chrome==='none')return;
    s.insertAdjacentHTML('beforeend','<footer class="foot" data-auto>'+mark+'<span class="ttl"></span><span class="sec"></span><span class="pg"><b>'+String(i+1).padStart(2,'0')+'</b> / '+deck.s.length+'</span></footer>');
    s.querySelector('.foot .ttl').textContent=CFG.footer;s.querySelector('.foot .sec').textContent=s.dataset.sec||'';
  });
  const fit=()=>{const f=Math.min(innerWidth/1920,innerHeight/1080);ROOT.style.transform=`translate(${(innerWidth-1920*f)/2}px,${(innerHeight-1080*f)/2}px) scale(${f})`;};
  fit();addEventListener('resize',fit);
  addEventListener('keydown',e=>{if(e.target.isContentEditable||e.ctrlKey||e.metaKey||e.altKey)return;
    const d={ArrowRight:1,ArrowDown:1,' ':1,PageDown:1,ArrowLeft:-1,ArrowUp:-1,PageUp:-1}[e.key];
    if(d){e.preventDefault();deck.show(deck.i+d);}else if(e.key==='Home')deck.show(0);else if(e.key==='End')deck.show(deck.s.length-1);});
  let lock=0,x0=null,y0=0;
  addEventListener('wheel',e=>{const n=Date.now();if(n-lock<500||Math.abs(e.deltaY)<12)return;lock=n;deck.show(deck.i+(e.deltaY>0?1:-1));},{passive:true});
  addEventListener('touchstart',e=>{x0=e.touches[0].clientX;y0=e.touches[0].clientY;},{passive:true});
  addEventListener('touchend',e=>{if(x0===null)return;const t=e.changedTouches[0],dx=t.clientX-x0;if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(t.clientY-y0))deck.show(deck.i+(dx<0?1:-1));x0=null;},{passive:true});
  deck.show((parseInt(location.hash.slice(1),10)||1)-1);
}else{
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('live');count(e.target);io.unobserve(e.target);}}),{rootMargin:'0px 0px -12% 0px'});
  PARTS().forEach(s=>io.observe(s));
}

/* ---------- editor: hover the top-left corner or press E ---------- */
const editor={on:false,
  toggle(){this.on=!this.on;document.body.classList.toggle('editing',this.on);
    $$('h1,h2,h3,h4,p,li,span,b,small,em,td,th,figcaption,div',ROOT).forEach(el=>{
      if(el.closest(CHROME)||el.closest('svg')||![...el.childNodes].some(n=>n.nodeType===3&&n.data.trim()))return;
      this.on?el.setAttribute('contenteditable','true'):el.removeAttribute('contenteditable');});
    if(!this.on){document.activeElement&&document.activeElement.blur();this.save();}},
  save(){ /* a counter the user retyped becomes plain text */
    $$('.live .count',ROOT).forEach(el=>{if(!el._busy&&el.textContent!==fmt(+el.dataset.to,el))el.classList.remove('count');});
    try{localStorage.setItem(CFG.key,clean(ROOT).innerHTML);}catch(e){}},
  download(){this.save();const d=document.documentElement.cloneNode(true);
    d.querySelector('#root').innerHTML=clean(ROOT).innerHTML;d.querySelector('#root').removeAttribute('style');d.querySelector('body').classList.remove('editing');
    d.querySelector('#cfg').textContent=JSON.stringify({...CFG,key:CFG.key+'-'+Date.now()}).replace(/</g,'\\u003c');
    const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['<!DOCTYPE html>\n'+d.outerHTML],{type:'text/html'}));
    a.download=decodeURIComponent(location.pathname.split('/').pop()||'swiss').replace(/\.html?$/,'')+'_edited.html';a.click();URL.revokeObjectURL(a.href);}};
document.querySelector('.edit-btn').addEventListener('click',e=>{e.currentTarget.blur();editor.toggle();});
addEventListener('keydown',e=>{const m=e.ctrlKey||e.metaKey;
  if(e.key==='Escape'&&editor.on)editor.toggle();
  else if(/^e$/i.test(e.key)&&!m&&!e.target.isContentEditable&&!/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName))editor.toggle();
  else if(m&&e.key==='s'&&editor.on){e.preventDefault();editor.download();}});
let saveT;document.addEventListener('input',()=>{if(editor.on){clearTimeout(saveT);saveT=setTimeout(()=>editor.save(),600);}});
