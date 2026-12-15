(function(){var R=document.getElementById('rw');if(!R)return;var S=R.closest('.lst'),D=JSON.parse(R.dataset.items),A=R.dataset.a,i=0,c=0;
var its=R.querySelectorAll('.rw-it'),bt=S.querySelectorAll('.rw-r button'),big=R.querySelectorAll('.rw-big'),pn=R.querySelector('.rw-pn'),pv=S.querySelector('.rw-nav [data-c="-1"]'),nx=S.querySelector('.rw-nav [data-c="1"]'),bar=S.querySelector('.rw-r i');
function eur(n){return n+' €'}
function sw(){var d=D[i];pn.querySelector('.rw-sw').innerHTML=d.col.map(function(x,k){return '<button type="button" class="'+(k===c?'on':'')+'" style="background:'+x[1]+'" aria-label="'+x[0]+'" data-k="'+k+'"></button>'}).join('');
pn.querySelector('.cn').textContent=d.col[c][0];its[i].querySelector('img').src=A+d.img.replace('{c}',d.col[c][2])}
function go(n){i=Math.max(0,Math.min(D.length-1,n));c=0;var d=D[i];
its.forEach(function(e,k){e.className='rw-it'+(k===i?' on':k===i-1?' av':k===i+1?' ap':'')});
bt.forEach(function(b,k){b.classList.toggle('on',k===i);b.setAttribute('aria-pressed',k===i)});
bar.style.setProperty('--p',(i/(D.length-1)*100)+'%');big.forEach(function(b){b.innerHTML='<span>'+d.big+'</span>';b.classList.remove('ch');void b.offsetWidth;b.classList.add('ch')});pn.classList.remove('ch');void pn.offsetWidth;pn.classList.add('ch');
pn.querySelector('.kg').textContent=d.kg;pn.querySelector('h3').textContent=d.n;pn.querySelector('p').textContent=d.d;
pn.querySelector('.px').textContent=d.pl;pn.querySelector('.lien').href=d.u;pv.disabled=i===0;nx.disabled=i===D.length-1;sw()}
bt.forEach(function(b,k){b.onclick=function(){go(k)}});pv.onclick=function(){go(i-1)};nx.onclick=function(){go(i+1)};
pn.querySelector('.rw-sw').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;c=+b.dataset.k;sw()});
pn.querySelector('.btn').onclick=function(e){e.preventDefault();var d=D[i],cc=[d.col[c][0],d.t].filter(Boolean).join(', ');
if(window.vaureAjout)window.vaureAjout({k:d.h+'-'+cc,n:d.n,c:cc,p:d.p,i:A+d.th.replace('{c}',d.col[c][2])},1)};
var x0=null;R.querySelector('.rw-sc').addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
R.querySelector('.rw-sc').addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)go(i+(dx<0?1:-1));x0=null});
S.addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(i+1);if(e.key==='ArrowLeft')go(i-1)});var sc=R.querySelector('.rw-sc');if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)&&window.matchMedia&&matchMedia('(hover:hover)').matches){
sc.addEventListener('mousemove',function(e){var r=sc.getBoundingClientRect();sc.style.setProperty('--mx',((e.clientX-r.left)/r.width-.5)*2);sc.style.setProperty('--my',((e.clientY-r.top)/r.height-.5)*2)});
sc.addEventListener('mouseleave',function(){sc.style.setProperty('--mx',0);sc.style.setProperty('--my',0)})}
go(0)})();
