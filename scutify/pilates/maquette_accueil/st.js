(function(){var st=document.querySelector('.ov4');if(!st)return;var k=st.querySelector('.ov4-k'),S=[].slice.call(st.querySelectorAll('.ov4-s')),D=[].slice.call(st.querySelectorAll('.ov4-d i')),hint=st.querySelector('.ov4-h'),n=S.length;
st.querySelectorAll('h1,h2').forEach(function(h){var i=0;(function w(el){[].slice.call(el.childNodes).forEach(function(c){if(c.nodeType===3){var f=document.createDocumentFragment();c.textContent.split(/([ \t\n]+)/).forEach(function(p){if(!p)return;if(/^[ \t\n]+$/.test(p)){f.appendChild(document.createTextNode(p))}else{var s=document.createElement('span');s.className='ov4-w';s.style.transitionDelay=(i++*70)+'ms';s.textContent=p;f.appendChild(s)}});el.replaceChild(f,c)}else if(c.nodeType===1&&c.tagName!=='BR')w(c)})})(h)});
if(matchMedia('(prefers-reduced-motion:reduce)').matches){var I0=st.querySelector('.ov4-in');if(I0)I0.remove();S.forEach(function(s){s.classList.add('a','on')});return}
var tone=S.map(function(s){return s.getAttribute('data-t')||'d'});st.style.height=(n*100)+'vh';
function cl(x){return x<0?0:x>1?1:x}
function u(){var h=innerHeight,r=st.getBoundingClientRect(),p=Math.min(n-1,Math.max(0,-r.top/h*(n-1)/((st.offsetHeight-h)/h)));
var c=Math.floor(p),f=p-c,t=cl((f-.55)/.45);if(c>=n-1){c=n-1;t=0;f=0}
S.forEach(function(s,i){var o=0,tr='';
 if(i===c){o=1-t;tr='translateY('+(-5*t)+'vh) scale('+(1-.05*t)+')';s.style.setProperty('--q',(1-t*.5).toFixed(3))}
 else if(i===c+1){o=t;tr='translateY('+(6*(1-t))+'vh) scale('+(1.03-.03*t)+')';s.style.setProperty('--q',(t*.5).toFixed(3))}
 s.style.opacity=o.toFixed(3);s.style.transform=tr;s.classList.toggle('a',o>0);
 if(o>.5)s.classList.add('on');else if(o===0)s.classList.remove('on')});
var a=t>.5?c+1:c;D.forEach(function(d,i){d.classList.toggle('on',i===a)});k.setAttribute('data-t',tone[a]);
if(hint)hint.style.opacity=p>.15?0:1}
addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();
var I=st.querySelector('.ov4-in');function fin(){if(!I||I.classList.contains('out'))return;I.classList.add('out');S[0].classList.add('on')}
if(I){requestAnimationFrame(function(){I.classList.add('on')});setTimeout(fin,2600);addEventListener('scroll',function(){if(scrollY>20)fin()},{passive:true});I.addEventListener('click',fin)}else requestAnimationFrame(function(){S[0].classList.add('on')})})();
