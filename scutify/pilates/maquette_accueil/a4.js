(function(){var D=document;var T=D.querySelector('[data-add="tapis"]');if(!T)return;
var A=(D.querySelector('.a4-t1')||{}).getAttribute?D.querySelector('.a4-t1').getAttribute('src').replace(/[^\/]*$/,''):'';
var st={c:'Beige',f:'beige'};
function maj(){D.querySelectorAll('.a4-sw').forEach(function(b){var on=b.dataset.c===st.c;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on?'true':'false')});
 D.querySelectorAll('.a4-cn').forEach(function(s){s.textContent=st.c});
 var im=D.querySelector('.a4-t1');if(im)im.src=A+'vaure-piece-tapis-'+st.f+'.webp'}
D.addEventListener('click',function(e){var b=e.target.closest('.a4-sw');if(b){st={c:b.dataset.c,f:b.dataset.f};maj();return}
 var a=e.target.closest('[data-add]');if(!a||!window.vaureAjout)return;
 var tp={k:'tapis-'+st.c,n:'Le tapis',c:st.c,p:+T.dataset.p,i:A+'vaure-piece-tapis-'+st.f+'.webp'};
 if(a.dataset.add==='tapis')window.vaureAjout(tp,1);
 else{window.vaureAjout(tp,1);(a.dataset.ess||'').split(';').forEach(function(x){var p=x.split('|');if(p.length>3)window.vaureAjout({k:p[0]+'-',n:p[1],c:'',p:+p[2],i:p[3]},1)})}
 var t=a.textContent;a.classList.add('ok');a.textContent='Ajouté au panier';setTimeout(function(){a.classList.remove('ok');a.textContent=t},1800)});
maj()})();
(function(){var t=document.querySelector('.a4-tl');if(!t)return;
if(matchMedia('(prefers-reduced-motion:reduce)').matches){t.style.setProperty('--tl',1);return}
var k=0;function f(){k=0;var r=t.getBoundingClientRect(),H=innerHeight,v=Math.max(0,Math.min(1,(H*.85-r.top)/(H*.5)));t.style.setProperty('--tl',v.toFixed(3))}
addEventListener('scroll',function(){if(!k){k=1;requestAnimationFrame(f)}},{passive:true});f()})();
(function(){var a=document.querySelector('.a4-an');if(!a)return;var K=+a.dataset.kit,P=30;
var st=a.querySelector('.b-st'),kt=a.querySelector('.b-kt'),v=a.querySelector('.v-st'),n=2,vu=false;
function fm(x){return x.toLocaleString('fr-FR').replace(/\s/g,' ')+' €'}
function maj(){var y=n*52*P,mx=Math.max(y,K);v.textContent=fm(y);var nb=a.querySelector('.a4-nb');if(nb)nb.textContent={1:'Une séance',2:'Deux séances',3:'Trois séances'}[n];if(vu){st.style.width=(y/mx*100)+'%';kt.style.width=(K/mx*100)+'%'}}
a.querySelectorAll('.a4-fr button').forEach(function(b){b.addEventListener('click',function(){n=+b.dataset.n;a.querySelectorAll('.a4-fr button').forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b?'true':'false')});maj()})});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){vu=true;maj();io.disconnect()}},{threshold:.3});io.observe(a)}else{vu=true}
maj()})();
