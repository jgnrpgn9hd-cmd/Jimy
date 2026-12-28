/* un produit à la fois : flèches, clavier, glisser */
(function(){var c=document.querySelector('.ac-car');if(!c)return;var S=c.querySelectorAll('.ac-sl'),n=S.length,k=0,g=c.querySelector('.ac-pg i');
function go(j){k=(j+n)%n;S.forEach(function(s,i){var on=i===k;s.classList.toggle('on',on);s.setAttribute('aria-hidden',on?'false':'true');s.querySelectorAll('a').forEach(function(a){a.tabIndex=on?0:-1})});
 if(g){g.style.width=(100/n)+'%';g.style.transform='translateX('+(k*100)+'%)'}}
c.querySelector('.ac-pv').onclick=function(){go(k-1)};c.querySelector('.ac-nx').onclick=function(){go(k+1)};
c.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')go(k-1);if(e.key==='ArrowRight')go(k+1)});
var x0=null;c.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
c.addEventListener('touchend',function(e){if(x0===null)return;var d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>40)go(k+(d<0?1:-1));x0=null});
go(0)})();
