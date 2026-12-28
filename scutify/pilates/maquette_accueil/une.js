(function(){var h=document.querySelector('.hero .une');if(!h||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var im=h.querySelector('.ph img'),t=0;function f(){t=0;var y=Math.min(scrollY,innerHeight);im.style.translate='0 '+(y*.1).toFixed(1)+'px'}
addEventListener('scroll',function(){if(!t){t=1;requestAnimationFrame(f)}},{passive:true})})();
