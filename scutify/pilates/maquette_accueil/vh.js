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
(function(){var r=document.getElementById('v3rail');if(!r)return;var b=document.querySelectorAll('.v3-ar');
function st(){b.forEach(function(x){var d=+x.dataset.r;x.disabled=d<0?r.scrollLeft<4:r.scrollLeft+r.clientWidth>=r.scrollWidth-4})}
b.forEach(function(x){x.addEventListener('click',function(){var c=r.querySelector('.v3-rc');r.scrollBy({left:+x.dataset.r*(c.offsetWidth+16)*2,behavior:'smooth'})})});
r.addEventListener('scroll',st,{passive:true});st()})();
