(function(){var D=document,R=D.querySelector('.a8-pcs');if(!R)return;
var RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* flèches du rail produits */
var nb=D.querySelectorAll('[data-a8n]');
function etat(){var m=R.scrollWidth-R.clientWidth-4;nb[0].disabled=R.scrollLeft<4;nb[1].disabled=R.scrollLeft>m}
nb.forEach(function(b){b.addEventListener('click',function(){var c=R.querySelector('.a8-pc');R.scrollBy({left:(+b.dataset.a8n)*(c.offsetWidth+16)*2,behavior:RM?'auto':'smooth'})})});
R.addEventListener('scroll',etat,{passive:true});etat();
/* ajout direct des pièces sans option */
D.addEventListener('click',function(e){var a=e.target.closest('[data-a8]');if(!a||!window.vaureAjout)return;
 window.vaureAjout({k:a.dataset.a8+'-',n:a.dataset.n,c:'',p:+a.dataset.p,i:a.dataset.i},1);
 var t=a.textContent;a.classList.add('ok');a.textContent='Ajouté';setTimeout(function(){a.classList.remove('ok');a.textContent=t},1800)});
/* photo de l'expérience : léger mouvement au défilement ; couleurs : rail horizontal piloté par le scroll */
var px=D.querySelector('[data-a8px]'),co=D.querySelector('.a8-co'),cr=co&&co.querySelector('.a8-cr'),big=matchMedia('(min-width:901px)');
function mesure(){if(!co)return;if(!big.matches||RM){co.style.removeProperty('--a8l');return}
 var l=Math.max(0,cr.scrollWidth-innerWidth+40);co.style.setProperty('--a8l',l+'px')}
function tic(){if(px&&!RM){var r=px.parentNode.getBoundingClientRect(),p=(r.top+r.height/2-innerHeight/2)/innerHeight;px.style.setProperty('--y',(-8+p*-8).toFixed(2)+'%')}
 if(co&&big.matches&&!RM){var r2=co.getBoundingClientRect(),tot=co.offsetHeight-innerHeight,p2=Math.min(1,Math.max(0,-r2.top/tot));cr.style.setProperty('--x',(-p2*(cr.scrollWidth-innerWidth+40)).toFixed(1)+'px')}}
var pys=[].slice.call(D.querySelectorAll('[data-a8py]'));
function tic2(){if(RM)return;pys.forEach(function(im){var r=im.parentNode.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;var p=(r.top+r.height/2-innerHeight/2)/innerHeight;im.style.setProperty('--y',(-7+p*-(+im.dataset.a8py)*60).toFixed(2)+'%')})}
var _t=tic;tic=function(){_t();tic2()};
var f=0;addEventListener('scroll',function(){if(!f){f=1;requestAnimationFrame(function(){f=0;tic()})}},{passive:true});
addEventListener('resize',function(){mesure();tic()});addEventListener('load',function(){mesure();tic()});mesure();tic();
/* FAQ : ouverture et fermeture en douceur */
if(!RM)D.querySelectorAll('.a7-fl details').forEach(function(d){var s=d.querySelector('summary'),p=d.querySelector('p');
 s.addEventListener('click',function(e){e.preventDefault();if(d.dataset.an)return;d.dataset.an=1;
  if(d.open){var h=p.offsetHeight;p.animate([{height:h+'px',opacity:1},{height:'0px',opacity:0}],{duration:380,easing:'cubic-bezier(.4,0,.2,1)'}).onfinish=function(){d.open=false;delete d.dataset.an}}
  else{d.open=true;var h2=p.offsetHeight;p.animate([{height:'0px',opacity:0},{height:h2+'px',opacity:1}],{duration:460,easing:'cubic-bezier(.16,1,.3,1)'}).onfinish=function(){delete d.dataset.an}}})});
})();
(function(){var h=document.querySelector('.a9-h'),im=h&&h.querySelector('.a9-hp img');if(!im||matchMedia('(prefers-reduced-motion:reduce)').matches||!matchMedia('(hover:hover)').matches)return;
im.addEventListener('animationend',function(){im.style.animation='none';im.style.transition='transform 1.2s cubic-bezier(.16,1,.3,1)'});
h.addEventListener('mousemove',function(e){var x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;im.style.setProperty('--mx',(x*-18).toFixed(1)+'px');im.style.setProperty('--my',(y*-12).toFixed(1)+'px')})})();
/* reflet humide : un voile de lumière qui passe lentement sur les fonds bleus (remplace les gouttes) */
(function(){var D=document;['.a7-cm','.a7-cb','.a8-xp','.a7-nuit'].forEach(function(q){var f=D.querySelector(q);if(!f||f.querySelector(':scope>.a9-hu'))return;
 var e=D.createElement('span');e.className='a9-hu';e.setAttribute('aria-hidden','true');f.insertBefore(e,f.firstChild)})})();
/* a9.8 : bénéfices, la ligne au centre de l'écran s'allume et la vitrine montre sa pièce */
(function(){var rs=document.querySelectorAll('.a9-bi'),vs=document.querySelectorAll('.a9-bvi');if(!rs.length||!('IntersectionObserver' in window))return;
function set(k){rs.forEach(function(r){r.classList.toggle('on',r.dataset.k==k)});vs.forEach(function(v){v.classList.toggle('on',v.dataset.k==k)})}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)set(e.target.dataset.k)})},{rootMargin:'-45% 0px -45% 0px'});
rs.forEach(function(r){io.observe(r);r.addEventListener('mouseenter',function(){set(r.dataset.k)})})})();
