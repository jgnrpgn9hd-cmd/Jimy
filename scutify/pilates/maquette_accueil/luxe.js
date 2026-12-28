(function(){
var R=matchMedia('(prefers-reduced-motion:reduce)').matches,D=document;
var els=D.querySelectorAll('.lx-r,.lx-im');
if(R||!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('vu')})}
else{var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('vu');io.unobserve(x.target)}})},{rootMargin:'0px 0px -12% 0px'});
 els.forEach(function(e){io.observe(e)})}
/* parallaxe lente : ouverture et bande vidéo */
var h=D.querySelector('.lx-h .lx-hm img'),v=D.querySelector('.lx-vd video'),t=0;
function f(){t=0;var y=scrollY;if(h&&y<innerHeight*1.2)h.style.translate='0 '+(y*.18).toFixed(1)+'px';
 if(v){var r=v.parentNode.getBoundingClientRect();if(r.bottom>0&&r.top<innerHeight){var c=(r.top+r.height/2-innerHeight/2)/innerHeight;v.style.translate='0 '+(c*-6).toFixed(2)+'%'}}}
if(!R){addEventListener('scroll',function(){if(!t){t=1;requestAnimationFrame(f)}},{passive:true});f()}
/* lettre */
var nl=D.querySelector('.lx-nl form');if(nl)nl.addEventListener('submit',function(e){e.preventDefault();var i=nl.querySelector('input');if(!i.value||!i.checkValidity()){i.focus();i.reportValidity&&i.reportValidity();return}var s=nl.closest('.lx-nl');s.classList.add('fait');s.querySelector('.ok').focus()});
})();
