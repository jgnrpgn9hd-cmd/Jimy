(function(){var s=document.querySelector('.fin');if(!s)return;var h=s.querySelector('h2'),W=[];
(function x(el){[].slice.call(el.childNodes).forEach(function(c){if(c.nodeType===3){var f=document.createDocumentFragment();c.textContent.split(/([ \t\n]+)/).forEach(function(p){if(!p)return;if(/^[ \t\n]+$/.test(p))f.appendChild(document.createTextNode(p));else{var sp=document.createElement('span');sp.className='fw';sp.textContent=p;W.push(sp);f.appendChild(sp)}});el.replaceChild(f,c)}else if(c.nodeType===1&&c.tagName!=='BR')x(c)})})(h);
if(matchMedia('(prefers-reduced-motion:reduce)').matches){s.classList.add('d');return}
function u(){var r=s.getBoundingClientRect(),H=s.offsetHeight-innerHeight,k=Math.min(1,Math.max(0,-r.top/Math.max(1,H)));var n=Math.round(k*1.25*W.length);W.forEach(function(w,i){w.classList.toggle('l',i<n)});s.classList.toggle('d',n>=W.length)}
addEventListener('scroll',u,{passive:true});u()})();
