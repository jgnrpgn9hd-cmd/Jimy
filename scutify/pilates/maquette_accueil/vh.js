(function(){var D=document;
/* ajout direct depuis le carrousel (pièces sans taille ni couleur) */
D.addEventListener('click',function(e){var b=e.target.closest('.vh-aj');if(!b||!window.vaureAjout)return;
 window.vaureAjout({k:b.dataset.h+'-',n:b.dataset.n,c:'',p:+b.dataset.p,i:b.dataset.i},1)});
/* parallaxe douce des grandes photos */
if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var im=[].slice.call(D.querySelectorAll('img[data-px]')),t=0;
function f(){t=0;var H=innerHeight;im.forEach(function(i){var r=i.parentNode.getBoundingClientRect();if(r.bottom<0||r.top>H)return;
 var c=(r.top+r.height/2-H/2)/H;i.style.translate='0 '+(c*-5).toFixed(2)+'%'})}
addEventListener('scroll',function(){if(!t){t=1;requestAnimationFrame(f)}},{passive:true});f()})();
