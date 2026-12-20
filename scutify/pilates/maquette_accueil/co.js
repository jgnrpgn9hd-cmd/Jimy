(function(){var s=document.querySelector('.a8-pr');if(!s||s.dataset.co)return;s.dataset.co=1;var N={beige:'Beige',grisvert:'Gris-vert',noir:'Noir'},n=s.querySelector('.co-n'),bs=[].slice.call(s.querySelectorAll('.co-pick button'));
function set(c){s.dataset.c=c;bs.forEach(function(x){x.setAttribute('aria-checked',x.dataset.c===c?'true':'false')});n.classList.remove('in');void n.offsetWidth;n.textContent=c?N[c]:'';if(c)n.classList.add('in');
var first=null;s.querySelectorAll('.a8-pc').forEach(function(a){var d={};try{d=JSON.parse(a.dataset.co||'{}')}catch(e){}var w=a.querySelector('.a8-pim'),k=w.querySelector('img.k');
if(c&&d[c]){if(!k){k=document.createElement('img');k.className='k';k.alt='';w.appendChild(k)}k.classList.remove('on');k.src=d[c];requestAnimationFrame(function(){requestAnimationFrame(function(){k.classList.add('on')})});a.classList.remove('off');a.classList.add('kc');if(!first)first=a}
else{if(k)k.classList.remove('on');a.classList.remove('kc');a.classList.toggle('off',!!c)}});
var r=s.querySelector('.a8-pcs');if(r)r.scrollTo({left:first?first.offsetLeft-r.offsetLeft:0,behavior:'smooth'})}
bs.forEach(function(b){b.addEventListener('click',function(){set(b.dataset.c)})});
s.querySelector('.co-pick').addEventListener('keydown',function(e){if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;e.preventDefault();var i=bs.findIndex(function(x){return x.getAttribute('aria-checked')==='true'}),j=(i+(e.key==='ArrowRight'?1:bs.length-1))%bs.length;bs[j].click();bs[j].focus()})})();
