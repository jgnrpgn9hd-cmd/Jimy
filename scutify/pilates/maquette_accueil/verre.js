(function(){var c=document.querySelector('.vr');if(!c)return;
var R=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var L=[['Le cercle',38,'cm','Deux poignées','produit-cercle.html'],['Les 3 bandes',3,'niveaux','Légère, moyenne, forte','produit-bandes.html'],['La brique',180,'g','22,8 × 15,2 × 7,2 cm','produit-brique.html'],['Le petit ballon',25,'cm','Tube de gonflage inclus','produit-ballon.html']];
var od=c.querySelector('[data-od]'),N=3,col=[];
for(var j=0;j<N;j++){var d=document.createElement('span');d.className='dg';var i=document.createElement('i');for(var k=0;k<10;k++){var s=document.createElement('span');s.textContent=k;i.appendChild(s)}d.appendChild(i);od.appendChild(d);col.push(d)}
function chiffres(n){var t=String(n);while(t.length<N)t=' '+t;t.split('').forEach(function(ch,j){var d=col[j];if(ch===' '){d.classList.add('off');d.firstChild.style.transform='translateY(0)'}else{d.classList.remove('off');d.firstChild.style.transform='translateY(-'+(+ch*10)+'%)'}})}
var et=c.querySelectorAll('.et span'),br=c.querySelector('.br b'),x=0;
function va(n,prem){var p=L[n];chiffres(p[1]);c.classList.add('chg');
 setTimeout(function(){c.querySelector('[data-nm]').textContent=p[0];c.querySelector('[data-un]').textContent=p[2];c.querySelector('[data-dt]').textContent=p[3];c.querySelector('[data-a]').href=p[4];
  c.querySelector('[data-a]').setAttribute('aria-label','Voir la fiche : '+p[0]);c.querySelector('[data-lu]').textContent=p[0]+' : '+p[1]+' '+p[2]+', '+p[3]+'.';c.classList.remove('chg')},prem?0:350);
 et.forEach(function(e,i){e.classList.toggle('on',i<=n)});br.style.width=((n+1)*25)+'%'}
va(0,true);if(R)return;
var t=setInterval(function(){x=(x+1)%L.length;va(x)},3600);
c.addEventListener('mouseenter',function(){clearInterval(t)});c.addEventListener('mouseleave',function(){t=setInterval(function(){x=(x+1)%L.length;va(x)},3600)});
c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect();c.style.setProperty('--mx',(e.clientX-r.left)+'px');c.style.setProperty('--my',(e.clientY-r.top)+'px')});
c.addEventListener('pointerleave',function(){c.style.removeProperty('--mx');c.style.removeProperty('--my')});
})();
