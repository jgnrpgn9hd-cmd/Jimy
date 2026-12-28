(function(){var s=document.querySelector('.ag-sc');if(!s)return;
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;if(rm){s.style.setProperty('--p',1);s.classList.add('fin');return}
var t=0;function f(){t=0;var r=s.getBoundingClientRect(),h=s.offsetHeight-innerHeight,p=h>0?Math.min(1,Math.max(0,-r.top/h)):1;
s.style.setProperty('--p',p.toFixed(3));s.classList.toggle('fin',p>.86)}
addEventListener('scroll',function(){if(!t){t=1;requestAnimationFrame(f)}},{passive:true});addEventListener('resize',f);f()})();
