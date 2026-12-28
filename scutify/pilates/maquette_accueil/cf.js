(function(){var s=document.querySelector('.cf');if(!s)return;var f=s.querySelector('.cf-f');
var L=[].slice.call(s.querySelectorAll('.cf-l li'));L.forEach(function(l,i){l.style.transitionDelay=(i*70)+'ms';l.addEventListener('transitionend',function(){l.style.transitionDelay='0ms'},{once:true})});
var H=[].slice.call(s.querySelectorAll('.cf-h'));H.forEach(function(h,i){h.style.transitionDelay=(500+i*120)+'ms'});
function on(k){H.concat(L).forEach(function(e){e.classList.toggle('on',!!k&&e.getAttribute('data-k')===k)})}
H.concat(L.filter(function(l){return l.hasAttribute('data-k')})).forEach(function(e){var k=e.getAttribute('data-k');
e.addEventListener('mouseenter',function(){on(k)});e.addEventListener('mouseleave',function(){on(null)});
e.addEventListener('focus',function(){on(k)});e.addEventListener('blur',function(){on(null)});
e.addEventListener('click',function(){on(e.classList.contains('on')&&e.tagName!=='BUTTON'?null:k)})});
var t,auto=['an','ba','ch','bd','sa'],ai=0,user=false;s.addEventListener('pointerenter',function(){user=true;clearInterval(t)});
if('IntersectionObserver'in window){new IntersectionObserver(function(e,o){e.forEach(function(x){if(x.isIntersecting){s.classList.add('v');o.disconnect();
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setTimeout(function(){if(user)return;t=setInterval(function(){if(user){clearInterval(t);return}if(ai>=auto.length){on(null);clearInterval(t);return}on(auto[ai++])},1100)},1300)}})},{threshold:.3}).observe(s)}else s.classList.add('v');
function u(){var r=s.getBoundingClientRect(),h=innerHeight;var k=Math.min(1,Math.max(0,(h-r.top)/(h+r.height*.5)));f.style.setProperty('--s',k.toFixed(3))}
addEventListener('scroll',u,{passive:true});u()})();
