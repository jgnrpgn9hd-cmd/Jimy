(function(){
var R=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var D=document,hd=D.querySelector('.hd'),home=D.body.classList.contains('home'),hero=D.querySelector('.hero');
/* pastilles de verre sur les cartes produits */
var GT={cercle:'38 cm',bandes:'3 niveaux',brique:'180 g',ballon:'25 cm',anneau:'5 ou 8 lb',poids:'La paire',bracelets:'450 g'};
D.querySelectorAll('.pc').forEach(function(c){var h=c.getAttribute('href')||'',m=h.match(/produit-([a-z]+)/);if(!m||!GT[m[1]])return;var im=c.querySelector('.im');if(!im||im.querySelector('.gt'))return;var t=D.createElement('span');t.className='gt';t.textContent=GT[m[1]];im.appendChild(t)});
/* barre de lecture */
var pg=D.createElement('div');pg.className='prg';pg.setAttribute('aria-hidden','true');D.body.appendChild(pg);
/* titres découpés en mots */
function decoupe(el){var i=0;(function w(n){Array.prototype.slice.call(n.childNodes).forEach(function(c){
 if(c.nodeType===3){var f=D.createDocumentFragment();c.textContent.split(/([ \t\n\r]+)/).forEach(function(t){if(!t)return;
  if(/^[ \t\n\r]+$/.test(t)){f.appendChild(D.createTextNode(t));return}
  var o=D.createElement('span');o.className='wm';var s=D.createElement('span');s.style.setProperty('--i',i++);s.textContent=t;o.appendChild(s);f.appendChild(o)});
  n.replaceChild(f,c)}else if(c.nodeType===1&&c.tagName!=='BR')w(c)})})(el);el.classList.add('spl')}
var tit=R?[]:Array.prototype.slice.call(D.querySelectorAll('h1, main h2, section h2, .tx h2, .tx3 h1')).filter(function(h){return !h.closest('.pa,.mm,details,.ft')&&!h.classList.contains('vh')});
tit.forEach(decoupe);
/* bandeau défilant */
var bd=D.querySelector('.bd .w');
if(bd&&!R){var sp=bd.innerHTML;bd.parentNode.classList.add('mq');bd.innerHTML='<div class="tk">'+sp+sp+sp+sp+'</div>';
 bd.querySelectorAll('.tk span').forEach(function(s,i){if(i>=4)s.setAttribute('aria-hidden','true')})}
/* apparitions */
var vus=tit.concat(Array.prototype.slice.call(D.querySelectorAll('.rpx,.ch .n')));
function montre(e){if(e.classList.contains('spl'))e.classList.add('vu');else e.classList.add('on');if(e.matches('.ch .n'))compte(e)}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){montre(e.target);io.unobserve(e.target)}})},{threshold:.2,rootMargin:'0px 0px -6% 0px'});
 vus.forEach(function(e){if(!(hero&&hero.contains(e)))io.observe(e)})}else vus.forEach(montre);
/* compteur */
function compte(e){if(R||e.dataset.ok)return;e.dataset.ok=1;var m=e.textContent.match(/^(\d+)(.*)$/);if(!m)return;var n=+m[1],t0=null;
 function f(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/1400),v=1-Math.pow(1-k,3);e.textContent=Math.round(n*v)+m[2];if(k<1)requestAnimationFrame(f)}requestAnimationFrame(f)}
/* arrivée de l'accueil */
if(hero){var go=function(){hero.classList.add('go');hero.querySelectorAll('.spl').forEach(function(h){h.classList.add('vu')})};
 if(R)go();else requestAnimationFrame(function(){requestAnimationFrame(go)})}
/* défilement : en-tête, barre, parallaxe */
var phs=R?[]:Array.prototype.slice.call(D.querySelectorAll('.ph.rv img')),y0=0,tk=false;
function maj(){tk=false;var y=scrollY,H=D.documentElement.scrollHeight-innerHeight;
 pg.style.transform='scaleX('+(H>0?y/H:0)+')';
 if(hd){var lim=home?(hero?hero.offsetHeight*.85:300):140;
  if(home)hd.classList.toggle('fx',y>lim);else hd.classList.toggle('sc',y>8);
  var ouvert=D.querySelector('.mm.on,.pa.on');
  if(!R&&!ouvert&&y>lim+120&&y>y0+4)hd.classList.add('hid');else if(y<y0-4||y<=lim||ouvert)hd.classList.remove('hid')}
 y0=y;
 tit.forEach(function(h){if(!h.classList.contains('vu')&&h.getBoundingClientRect().top<innerHeight*.95)h.classList.add('vu')});
 phs.forEach(function(im){var r=im.parentNode.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;
  var c=Math.max(-.8,Math.min(.8,(r.top+r.height/2-innerHeight/2)/innerHeight));im.style.setProperty('--py',(c*-4).toFixed(2)+'%')})}
addEventListener('scroll',function(){if(!tk){tk=true;requestAnimationFrame(maj)}},{passive:true});addEventListener('resize',maj);maj();
})();
