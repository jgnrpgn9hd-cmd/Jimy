(function(){var D=document,W=window,h=D.querySelector('.a5-h');if(!h)return;
var RM=matchMedia('(prefers-reduced-motion:reduce)').matches,MOB=matchMedia('(max-width:900px)');
/* indicateur de défilement */
var sc=D.createElement('span');sc.className='a5-sc';sc.setAttribute('aria-hidden','true');h.appendChild(sc);
/* phrase : mot par mot */
var mp=D.querySelector('.a5-mot p'),ws=[];
if(mp&&!RM){var t=mp.textContent.trim().split(/\s+/);mp.setAttribute('aria-label',mp.textContent.trim());mp.innerHTML=t.map(function(w){return '<span class="w5" aria-hidden="true">'+w+'</span>'}).join(' ');ws=[].slice.call(mp.querySelectorAll('.w5'))}
/* rail */
var rl=D.querySelector('.a5-rail'),tr=rl&&rl.querySelector('.a5-track'),bar=null;
if(rl){bar=D.createElement('div');bar.className='a5-bar5';bar.innerHTML='<i></i>';rl.querySelector('.a5-rs-in').appendChild(bar)}
var span=0;
function mesure(){if(!rl)return;if(MOB.matches||RM){rl.style.removeProperty('--rh');span=0;return}
 var pr=parseFloat(getComputedStyle(tr).paddingLeft)||0;span=Math.max(0,tr.scrollWidth+pr-innerWidth);rl.style.setProperty('--rh',(Math.min(innerHeight,1000)+span)+'px')}
function f(){k=0;var H=innerHeight,y=scrollY;
 if(!RM){var hp=Math.max(0,Math.min(1,y/(h.offsetHeight*.9)));h.style.setProperty('--hp',hp.toFixed(3));h.classList.toggle('vu',y>4)}
 if(ws.length){var r=mp.getBoundingClientRect(),p=(H*.85-r.top)/(r.height+H*.45),n=ws.length;
  ws.forEach(function(w,i){var o=Math.max(0,Math.min(1,p*n-i));w.style.setProperty('--o',(.16+o*.84).toFixed(2))})}
 if(rl){var rr=rl.getBoundingClientRect();
  if(span){var q=Math.max(0,Math.min(1,-rr.top/(rr.height-Math.min(H,1000))));rl.style.setProperty('--rx',(q*span).toFixed(1));bar.style.setProperty('--rp',q.toFixed(3))}
  else{var m=tr.scrollWidth-tr.clientWidth;bar.style.setProperty('--rp',m>0?(tr.scrollLeft/m).toFixed(3):1)}}}
var k=0;function on(){if(!k){k=1;requestAnimationFrame(f)}}
addEventListener('scroll',on,{passive:true});addEventListener('resize',function(){mesure();on()});
if(tr)tr.addEventListener('scroll',on,{passive:true});
addEventListener('load',function(){mesure();f()});mesure();f();
/* tapis : teinte du fond selon la couleur, l'objet suit la souris */
var tp=D.querySelector('.a5-tpi'),im=tp&&tp.querySelector('img'),TI={'Beige':'#F1EBE2','Blanc':'#EEF0F1','Bleu menthe':'#E1EEF0'};
D.addEventListener('click',function(e){var b=e.target.closest('.a4-sw');if(!b||!tp)return;tp.style.setProperty('--tint',TI[b.dataset.c]||'#EEF3F4')},true);
if(tp&&!RM&&matchMedia('(hover:hover)').matches){tp.addEventListener('mousemove',function(e){var r=tp.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
 tp.style.setProperty('--mx',(x*28).toFixed(1)+'px');tp.style.setProperty('--my',(y*22).toFixed(1)+'px');tp.style.setProperty('--mr',(x*-3).toFixed(2)+'deg')});
 tp.addEventListener('mouseleave',function(){['--mx','--my','--mr'].forEach(function(v){tp.style.removeProperty(v)})})}
/* photo : se découvre en entrant */
var pq=D.querySelector('.a5-pqi');
/* chiffres : comptent jusqu'à leur valeur */
var nums=[].slice.call(D.querySelectorAll('.a4-eq b'));
function compte(el){var m=el.textContent.match(/^(\d[\d\s  ]*)/);if(!m)return;var fin=+m[1].replace(/\D/g,''),reste=el.textContent.slice(m[1].length),t0=null;
 function st(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1400),e=1-Math.pow(1-p,3);el.textContent=Math.round(fin*e).toLocaleString('fr-FR').replace(/\s/g,' ')+(reste.charAt(0)===' '||reste.charAt(0)===' '?'':'')+reste;if(p<1)requestAnimationFrame(st)}
 requestAnimationFrame(st)}
if('IntersectionObserver' in W){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(!x.isIntersecting)return;io.unobserve(x.target);
  if(x.target===pq)pq.classList.add('in');else if(!RM)compte(x.target)})},{threshold:.35});
 if(pq)io.observe(pq);nums.forEach(function(n){io.observe(n)})}
else if(pq)pq.classList.add('in');
})();
