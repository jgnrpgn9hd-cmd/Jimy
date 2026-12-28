(function(){
var o=document.querySelector('.pgo');
if(o){var h=o.querySelector('h1'),i=0;(function w(el){[].slice.call(el.childNodes).forEach(function(c){if(c.nodeType===3){var f=document.createDocumentFragment();c.textContent.split(/([ \t\n]+)/).forEach(function(p){if(!p)return;if(/^[ \t\n]+$/.test(p))f.appendChild(document.createTextNode(p));else{var s=document.createElement('span');s.className='pgo-w';s.style.transitionDelay=(i++*80)+'ms';s.textContent=p;f.appendChild(s)}});el.replaceChild(f,c)}else if(c.nodeType===1)w(c)})})(h);
requestAnimationFrame(function(){requestAnimationFrame(function(){o.classList.add('on')})});
if(!matchMedia('(prefers-reduced-motion:reduce)').matches){var u=function(){var r=o.getBoundingClientRect(),d=o.offsetHeight-innerHeight;var k=d>0?Math.min(1,Math.max(0,-r.top/d)):0;o.style.setProperty('--k',k.toFixed(3))};addEventListener('scroll',u,{passive:true});u()}}
var hs=document.querySelector('.hs');
if(hs){var I=[].slice.call(hs.querySelectorAll('.hs-ph img')),C=[].slice.call(hs.querySelectorAll('.hs-c'));var set=function(n){C.forEach(function(c,j){c.classList.toggle('on',j===n)});I.forEach(function(m,j){m.classList.toggle('on',j===n)})};set(0);
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)set(C.indexOf(e.target))})},{rootMargin:'-45% 0px -45% 0px'});C.forEach(function(c){io.observe(c)})}
var fn=document.querySelector('.fqn');
if(fn){var G=[].slice.call(document.querySelectorAll('.fq h2')).map(function(h){return [h,h.nextElementSibling]});
fn.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;[].forEach.call(fn.children,function(x){x.classList.toggle('on',x===b)});var v=b.getAttribute('data-g');
G.forEach(function(g,j){var s=v==='*'||+v===j;g[0].classList.toggle('is-h',!s);g[1].classList.toggle('is-h',!s)});var t=fn.getBoundingClientRect().top+scrollY-80;if(scrollY>t)scrollTo({top:t,behavior:'smooth'})})}
var cm=document.querySelector('.cmp');
if(cm){var T=cm.querySelector('.cmp-t'),P=cm.querySelector('.cmp-p'),N=cm.querySelector('.cmp-x'),B=cm.querySelector('.cmp-b i'),F=cm.querySelector('.cmp-f');
var up=function(){var m=T.scrollWidth-T.clientWidth;var r=T.clientWidth/T.scrollWidth;B.style.width=(r*100)+'%';B.style.transform='translateX('+(m>0?T.scrollLeft/m*(1/r-1)*100:0)+'%)';P.disabled=T.scrollLeft<4;N.disabled=T.scrollLeft>m-4};
T.addEventListener('scroll',up,{passive:true});addEventListener('resize',up);
var st=function(d){var c=T.querySelector('.cmp-c:not([hidden])');T.scrollBy({left:d*((c?c.offsetWidth:260)+16)*2,behavior:'smooth'})};P.onclick=function(){st(-1)};N.onclick=function(){st(1)};
F.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;[].forEach.call(F.children,function(x){x.classList.toggle('on',x===b)});var v=b.getAttribute('data-c');[].forEach.call(T.children,function(c){c.hidden=!(v==='*'||c.getAttribute('data-c')===v)});T.scrollLeft=0;up()});up()}
})();
(function(){var m=document.querySelector('main.e404');if(!m||matchMedia('(prefers-reduced-motion:reduce)').matches)return;m.addEventListener('mousemove',function(e){m.style.setProperty('--mx',(e.clientX/innerWidth-.5).toFixed(3));m.style.setProperty('--my',(e.clientY/innerHeight-.5).toFixed(3))})})();
(function(){if(document.querySelector('.cx-o'))return;var P=[].slice.call(document.querySelectorAll('.cx-g .pv'));if(!P.length)return;
if(!('IntersectionObserver'in window)||matchMedia('(prefers-reduced-motion:reduce)').matches){P.forEach(function(p){p.classList.add('in')});return}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var k=P.indexOf(e.target);e.target.style.transitionDelay=(k%3*110)+'ms';e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});P.forEach(function(p){io.observe(p)})})();
(function(){var D=[].slice.call(document.querySelectorAll('.dr'));if(!D.length||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
function u(){D.forEach(function(d,i){var n=D[i+1];if(!n){d.style.setProperty('--z',0);return}var r=n.getBoundingClientRect(),t=parseFloat(getComputedStyle(n).top)||0,h=innerHeight;var z=Math.min(1,Math.max(0,(h-r.top)/(h-t)));d.style.setProperty('--z',z.toFixed(3))})}
addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u()})();
