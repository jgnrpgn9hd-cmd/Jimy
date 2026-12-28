(function(){var D=document,R=document.documentElement,M=matchMedia('(prefers-reduced-motion:reduce)').matches;
function hh(){var h=innerHeight,s=screen&&screen.height?screen.height:h;R.style.setProperty('--hh',Math.min(h,Math.max(s,600))+'px')}
hh();addEventListener('resize',hh);
/* carrousel : la carte la plus centrée passe en avant ; départ sur la deuxième */
var c=D.getElementById('a3car');if(c){var ph=[].slice.call(c.children);
 function on(){var m=c.getBoundingClientRect(),x=m.left+m.width/2,b=null,bd=1e9;ph.forEach(function(p){var r=p.getBoundingClientRect(),d=Math.abs(r.left+r.width/2-x);if(d<bd){bd=d;b=p}});ph.forEach(function(p){p.classList.toggle('on',p===b)})}
 var st=function(){var p=ph[1];if(p)c.scrollLeft=p.offsetLeft-(c.clientWidth-p.offsetWidth)/2;on()};
 requestAnimationFrame(st);addEventListener('load',st);c.addEventListener('scroll',function(){requestAnimationFrame(on)},{passive:true})}
if(M)return;
/* phrase qui s'éclaire mot par mot */
var bg=D.querySelector('.a3-big'),ws=[];
if(bg){[].slice.call(bg.childNodes).forEach(function(n){if(n.nodeType!==3)return;var f=D.createDocumentFragment();
 n.textContent.split(/(\s+)/).forEach(function(t){if(!t)return;if(/^\s+$/.test(t)){f.appendChild(D.createTextNode(t));return}var s=D.createElement('span');s.className='wd';s.textContent=t;f.appendChild(s);ws.push(s)});
 bg.replaceChild(f,n)})}
var t=0;function f(){t=0;var H=Math.min(innerHeight,parseFloat(R.style.getPropertyValue('--hh'))||innerHeight);
 if(bg&&ws.length){var b=bg.getBoundingClientRect(),q=(H*.85-b.top)/(b.height+H*.3);for(var i=0;i<ws.length;i++)ws[i].classList.toggle('on',i/ws.length<q)}}
addEventListener('scroll',function(){if(!t){t=1;requestAnimationFrame(f)}},{passive:true});f()})();
