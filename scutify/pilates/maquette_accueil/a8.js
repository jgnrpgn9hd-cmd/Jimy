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
/* gouttes de transpiration sur les fonds bleus : jamais sur un texte, une photo ou un produit */
(function(){var D=document,s=11;function r(){s=(s*9301+49297)%233280;return s/233280}
function pose(f,n,evite){if(!f||f.querySelector(':scope>.a9-gts'))return;var R=f.getBoundingClientRect();if(!R.width)return;
 var zs=[].slice.call(f.querySelectorAll(evite)).map(function(e){var b=e.getBoundingClientRect();return [b.left-R.left-14,b.top-R.top-14,b.right-R.left+14,b.bottom-R.top+14]});
 var w=D.createElement('div');w.className='a9-gts';w.setAttribute('aria-hidden','true');var h='',k=0,t=0;
 while(k<n&&t<n*40){t++;var x=r()*R.width,y=r()*R.height,z=r(),d=z<.7?2+r()*4:z<.93?6+r()*5:11+r()*6,cl=d>9&&r()<.5,L=cl?y+200:y+d;
  if(zs.some(function(q){return x+d>q[0]&&x<q[2]&&L>q[1]&&y<q[3]}))continue;k++;
  h+='<i class="a9-gt'+(cl?' c':'')+'" style="left:'+(x/R.width*100).toFixed(2)+'%;top:'+(y/R.height*100).toFixed(2)+'%;width:'+d.toFixed(1)+'px;height:'+(d*1.12).toFixed(1)+'px'+(cl?';--t:'+(7+r()*7).toFixed(1)+'s;--dl:'+(r()*6).toFixed(1)+'s;--d:'+(60+r()*120).toFixed(0)+'px':'')+'"></i>'}
 w.innerHTML=h;f.insertBefore(w,f.firstChild)}
function go(){var m=innerWidth<900?.55:1;
 pose(D.querySelector('.a7-cm'),Math.round(34*m),'img,.a7-ct,.a7-chif');pose(D.querySelector('.a7-cb'),Math.round(22*m),'img,.a7-ct');
 pose(D.querySelector('.a8-xp'),Math.round(60*m),'figure,h2,dl,.a7-btn');pose(D.querySelector('.a7-nuit'),Math.round(80*m),'h2,.a7-av,.a7-fq>div,.a7-btn')}
if(D.readyState==='complete')go();else addEventListener('load',go)})();
