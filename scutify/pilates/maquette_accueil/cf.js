(function(){var s=document.querySelector('.cf');if(!s)return;var f=s.querySelector('.cf-f');
var L=[].slice.call(s.querySelectorAll('.cf-l li'));L.forEach(function(l,i){l.style.transitionDelay=(i*70)+'ms'});
if('IntersectionObserver'in window){new IntersectionObserver(function(e,o){e.forEach(function(x){if(x.isIntersecting){s.classList.add('v');o.disconnect()}})},{threshold:.25}).observe(s)}else s.classList.add('v');
function u(){var r=s.getBoundingClientRect(),h=innerHeight;var k=Math.min(1,Math.max(0,(h-r.top)/(h+r.height*.5)));f.style.setProperty('--s',k.toFixed(3))}
addEventListener('scroll',u,{passive:true});u()})();
