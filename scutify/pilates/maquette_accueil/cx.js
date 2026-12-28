(function(){var o=document.querySelector('.cx-o');if(!o)return;var rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
var h=o.querySelector('h1'),i=0;[].slice.call(h.childNodes).forEach(function x(c){if(c.nodeType===3){var f=document.createDocumentFragment();c.textContent.split(/([ \t\n]+)/).forEach(function(p){if(!p)return;if(/^[ \t\n]+$/.test(p))f.appendChild(document.createTextNode(p));else{var s=document.createElement('span');s.className='w-o';s.style.transitionDelay=(i++*90)+'ms';s.textContent=p;f.appendChild(s)}});c.parentNode.replaceChild(f,c)}else if(c.nodeType===1&&c.tagName!=='BR')[].slice.call(c.childNodes).forEach(x)});
requestAnimationFrame(function(){o.classList.add('on')});
var fr=o.querySelector('.cx-of');
function u(){var r=o.getBoundingClientRect(),H=o.offsetHeight-innerHeight;var k=Math.min(1,Math.max(0,-r.top/Math.max(1,H)));fr.style.setProperty('--k',k.toFixed(3))}
if(!rm){addEventListener('scroll',u,{passive:true});u();
 if(matchMedia('(pointer:fine)').matches)o.addEventListener('pointermove',function(e){fr.style.setProperty('--mx',(e.clientX/innerWidth-.5).toFixed(3));fr.style.setProperty('--my',(e.clientY/innerHeight-.5).toFixed(3))})}
var P=[].slice.call(document.querySelectorAll('.cx-g .pv'));
if('IntersectionObserver'in window&&!rm){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var g=e.target.parentNode,k=[].indexOf.call(g.children,e.target);e.target.style.transitionDelay=(k%2*120)+'ms';e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.15});P.forEach(function(p){io.observe(p)})}else P.forEach(function(p){p.classList.add('in')});
var N=[].slice.call(document.querySelectorAll('.cx-nav a')),C=N.map(function(a){return document.querySelector(a.getAttribute('href'))});
function act(){var y=innerHeight*.35,a=-1;C.forEach(function(c,j){if(c&&c.getBoundingClientRect().top<y)a=j});N.forEach(function(n,j){n.classList.toggle('on',j===a)})}
addEventListener('scroll',act,{passive:true});act()})();
