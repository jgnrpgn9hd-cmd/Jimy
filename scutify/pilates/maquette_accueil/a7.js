(function(){var D=document;if(!D.querySelector('.a7-h'))return;
var RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
D.querySelectorAll('.a7-seg.on10 i').forEach(function(e,i){e.style.setProperty('--k',(.6+i*.08).toFixed(2))});
var rd=D.querySelector('.a7-rond');if(rd)rd.style.setProperty('--p',(+rd.dataset.n/24).toFixed(3));
function compte(el){var fin=+el.dataset.cpt,t0=null;if(RM){el.textContent=fin;return}
 function st(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1400),e=1-Math.pow(1-p,3);el.textContent=Math.round(fin*e);if(p<1)requestAnimationFrame(st)}requestAnimationFrame(st)}
var tg=[].slice.call(D.querySelectorAll('[data-cpt]'));if(rd)tg.push(rd);
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(!x.isIntersecting)return;io.unobserve(x.target);
 if(x.target===rd){rd.classList.add('in');var b=rd.querySelector('b');b.dataset.cpt=rd.dataset.n;compte(b)}else compte(x.target)})},{threshold:.4});tg.forEach(function(e){io.observe(e)})}
else if(rd)rd.classList.add('in');
/* la vitre et la photo bougent un peu avec la souris */
var h=D.querySelector('.a7-h'),f=D.querySelector('.a7-hf');
if(f&&!RM&&matchMedia('(hover:hover)').matches){h.addEventListener('mousemove',function(e){var x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;f.style.transform='translate('+(x*-14).toFixed(1)+'px,'+(y*-10).toFixed(1)+'px)';f.querySelector('.a7-vitre').style.transform='translate('+(x*26).toFixed(1)+'px,'+(y*16).toFixed(1)+'px)'})}
})();
(function(){var g=document.querySelector('.home .ft .geant');if(!g||g.dataset.r)return;g.dataset.r=1;var s=g.querySelector('svg');if(!s)return;
var a=s.cloneNode(true),b=s.cloneNode(true);a.classList.add('f');b.classList.add('f');g.insertBefore(a,s);g.appendChild(b)})();
