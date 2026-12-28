(function(){var R=document.querySelector('.cpz');if(!R)return;var A='__A__';
var P=[{h:'anneau',n:"L'anneau",d:'5 lb',p:73,col:1,k:function(c){return 'anneau-5 lb,'+c},i:function(c){return 'vaure-piece-anneau-5lb-'+c+'.webp'}},
{h:'poids',n:'Les poids',d:'1 kg, la paire',p:48,col:1,k:function(c){return 'poids-1 kg,'+c},i:function(c){return 'vaure-piece-poids-1kg-'+c+'.webp'}},
{h:'barre',n:'La barre ondulée',d:'15 kg',p:124,col:1,k:function(c){return 'barre-15 kg,'+c},i:function(c){return 'vaure-piece-barre-15kg-'+c+'.webp'}},
{h:'bracelets',n:'Les bracelets lestés',d:'Blanc, la paire',p:51,k:function(){return 'bracelets-Blanc'},i:function(){return 'vaure-piece-bracelets-blanc.webp'}},
{h:'tapisepais',n:'Le tapis épais',d:'6 mm, bleu brume',p:57,k:function(){return 'tapisepais-6 mm,Bleu brume'},i:function(){return 'vaure-piece-tapisepais-brume.webp'}},
{h:'rouleau',n:'Le rouleau',d:'Noir',p:42,k:function(){return 'rouleau-Noir'},i:function(){return 'vaure-piece-rouleau-noir.webp'}},
{h:'cercle',n:'Le cercle',d:'38 cm',p:43,k:function(){return 'cercle-'},i:function(){return 'vaure-photo-piece-cercle.webp'}},
{h:'bandes',n:'Les 3 bandes',d:'Trois résistances',p:38,k:function(){return 'bandes-'},i:function(){return 'vaure-photo-piece-bandes.webp'}},
{h:'brique',n:'La brique',d:'22,8 × 15,2 cm',p:35,k:function(){return 'brique-'},i:function(){return 'vaure-photo-piece-brique.webp'}},
{h:'ballon',n:'Le petit ballon',d:'25 cm',p:33,k:function(){return 'ballon-'},i:function(){return 'vaure-photo-piece-ballon.webp'}}];
var CN={beige:'Beige',grisvert:'Gris-vert',noir:'Noir'},col='beige',sel={};
var ls=R.querySelector('.cpz-ls'),tray=R.querySelector('.cpz-tray'),tot=R.querySelector('.cpz-t'),nb=R.querySelector('.cpz-n'),go=R.querySelector('.cpz-go');
P.forEach(function(x){var b=document.createElement('button');b.type='button';b.className='cpz-p';b.setAttribute('aria-pressed','false');b.dataset.h=x.h;
 b.innerHTML='<img alt="" loading="lazy"><span><b></b><small></small></span>';b.querySelector('b').textContent=x.n;b.querySelector('small').textContent=x.d+' · '+x.p+' €';x.b=b;ls.appendChild(b);
 b.addEventListener('click',function(){tog(x.h)})});
function src(x){return A+x.i(col)}
function draw(){P.forEach(function(x){x.b.querySelector('img').src=src(x);var t=x.b.querySelector('small');t.textContent=(x.col?x.d+', '+CN[col].toLowerCase():x.d)+' · '+x.p+' €'})}
function sync(){var s=0,n=0;P.forEach(function(x){if(sel[x.h]){s+=x.p;n++}});
 var cur=tot.textContent.replace(/\D/g,'')|0;anim(cur,s);nb.textContent=n?(n+(n>1?' pièces':' pièce')):'Aucune pièce';go.disabled=!n;tray.classList.toggle('has',n>0)}
function anim(a,b){var t0=null;function f(ts){if(!t0)t0=ts;var k=Math.min(1,(ts-t0)/450);tot.textContent=Math.round(a+(b-a)*(1-Math.pow(1-k,3)))+' €';if(k<1)requestAnimationFrame(f)}requestAnimationFrame(f)}
function tog(h,force){var x=P.filter(function(y){return y.h===h})[0],on=force!==undefined?force:!sel[h];if(!!sel[h]===on)return;sel[h]=on;x.b.setAttribute('aria-pressed',on);
 if(on){var im=document.createElement('img');im.src=src(x);im.alt=x.n;im.dataset.h=h;tray.appendChild(im)}else{var o=tray.querySelector('img[data-h="'+h+'"]');if(o){o.classList.add('out');setTimeout(function(){o.remove()},340)}}sync()}
R.querySelectorAll('.cpz-col button').forEach(function(b){b.addEventListener('click',function(){col=b.dataset.c;R.querySelectorAll('.cpz-col button').forEach(function(y){y.setAttribute('aria-pressed',y===b)});draw();
 P.forEach(function(x){if(x.col&&sel[x.h]){var o=tray.querySelector('img[data-h="'+x.h+'"]');if(o){o.style.animation='none';o.offsetWidth;o.style.animation='';o.src=src(x)}}})})});
R.querySelectorAll('.cpz-pre button').forEach(function(b){b.addEventListener('click',function(){var L=b.dataset.p.split(' ');var d=0;P.forEach(function(x){if(L.indexOf(x.h)<0)tog(x.h,false)});
 L.forEach(function(h){setTimeout(function(){tog(h,true)},d);d+=140})})});
go.addEventListener('click',function(){if(!window.vaureAjout)return;P.forEach(function(x){if(sel[x.h])window.vaureAjout({k:x.k(CN[col]),n:x.n,c:x.col?x.d+', '+CN[col]:x.d,p:x.p,i:src(x)},1)});
 var t=go.textContent;go.textContent='Ajouté au panier';setTimeout(function(){go.textContent=t},2000)});
draw();sync();
if('IntersectionObserver'in window){new IntersectionObserver(function(e,o){e.forEach(function(x){if(x.isIntersecting){o.disconnect();if(Object.keys(sel).some(function(k){return sel[k]}))return;var b=R.querySelector('.cpz-pre button');if(b)setTimeout(function(){b.click()},350)}})},{threshold:.35}).observe(R.querySelector('.cpz-tray'))}})();
