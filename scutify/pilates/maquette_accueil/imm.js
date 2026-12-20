(function(){var D=document,R=document.documentElement,M=matchMedia('(prefers-reduced-motion:reduce)').matches;
function hh(){var h=innerHeight,s=screen&&screen.height?screen.height:h;R.style.setProperty('--hh',Math.min(h,Math.max(s,600))+'px')}
hh();addEventListener('resize',hh);if(M)return;
var h=D.querySelector('.v3-h'),ex=D.querySelector('.v3-ex'),bg=D.querySelector('.v3-big'),ws=[];
if(bg){[].slice.call(bg.childNodes).forEach(function(n){if(n.nodeType!==3)return;var f=D.createDocumentFragment();
 n.textContent.split(/(\s+)/).forEach(function(t){if(!t)return;if(/^\s+$/.test(t)){f.appendChild(D.createTextNode(t));return}var s=D.createElement('span');s.className='w';s.textContent=t;f.appendChild(s);ws.push(s)});
 bg.replaceChild(f,n)})}
var t=0;function f(){t=0;var H=Math.min(innerHeight,parseFloat(R.style.getPropertyValue('--hh'))||innerHeight);
 if(h){var r=h.getBoundingClientRect(),p=Math.max(0,Math.min(1,-r.top/(r.height*.7)));h.style.setProperty('--p',p.toFixed(3))}
 if(bg&&ws.length){var b=bg.getBoundingClientRect(),q=(H*.88-b.top)/(b.height+H*.35);for(var i=0;i<ws.length;i++)ws[i].classList.toggle('on',i/ws.length<q)}
 if(ex){var e=ex.getBoundingClientRect(),k=Math.max(0,Math.min(1,(H-e.top)/(H*.75)));ex.style.setProperty('--q',k.toFixed(3))}}
addEventListener('scroll',function(){if(!t){t=1;requestAnimationFrame(f)}},{passive:true});addEventListener('resize',f);f()})();
