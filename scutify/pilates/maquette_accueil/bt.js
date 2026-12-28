(function(){var s=document.querySelector('.bt');if(!s)return;var T=[].slice.call(s.querySelectorAll('.bt-t'));
T.forEach(function(t,i){t.style.transitionDelay=(i*110)+'ms'});
function count(el){var to=+el.getAttribute('data-to'),t0=null,d=1400;function f(ts){if(!t0)t0=ts;var k=Math.min(1,(ts-t0)/d),e=1-Math.pow(1-k,3);el.textContent=Math.round(to*e)+' €';if(k<1)requestAnimationFrame(f)}requestAnimationFrame(f)}
var rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
function go(){s.classList.add('v');setTimeout(function(){T.forEach(function(t){t.style.transitionDelay='0ms'})},1600);
 [].forEach.call(s.querySelectorAll('[data-to]'),function(el){if(rm)el.textContent=el.getAttribute('data-to')+' €';else count(el)});
 var c=s.querySelector('.bt-c');if(c&&!matchMedia('(hover:hover)').matches){setTimeout(function(){c.classList.add('on')},1200)}}
if('IntersectionObserver'in window&&!rm){new IntersectionObserver(function(e,o){e.forEach(function(x){if(x.isIntersecting){go();o.disconnect()}})},{threshold:.2}).observe(s)}else go();
if(!rm&&matchMedia('(hover:hover) and (pointer:fine)').matches)T.forEach(function(t){
 t.addEventListener('pointermove',function(e){var r=t.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;t.classList.add('tl');t.style.setProperty('--ry',(x*5).toFixed(2)+'deg');t.style.setProperty('--rx',(-y*5).toFixed(2)+'deg')});
 t.addEventListener('pointerleave',function(){t.style.setProperty('--ry','0deg');t.style.setProperty('--rx','0deg')})})})();
