(function(){
var mn=document.querySelector('.pp .ga .mn');
if(mn&&matchMedia('(hover:hover)').matches){
 mn.addEventListener('mousemove',function(e){var r=mn.getBoundingClientRect();mn.style.setProperty('--ox',((e.clientX-r.left)/r.width*100)+'%');mn.style.setProperty('--oy',((e.clientY-r.top)/r.height*100)+'%')});
 mn.addEventListener('click',function(){mn.classList.toggle('zm')});
 mn.addEventListener('mouseleave',function(){mn.classList.remove('zm')});
}
var add=document.getElementById('add');
if(add)add.addEventListener('click',function(){var t=add.textContent;add.classList.add('ok');add.textContent='Ajouté au panier';setTimeout(function(){add.classList.remove('ok');add.textContent=t},1800)});
var els=document.querySelectorAll('.pp-spec dl>div,.pp-ex li,.pp-cb,.pp-fin>.pp-w,.pp-h2');
if('IntersectionObserver' in window){els.forEach(function(e){e.classList.add('pp-rv')});
 var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});
 els.forEach(function(e){io.observe(e)})}
})();
(function(){var im=document.querySelector('[data-ppy]');if(!im||matchMedia('(prefers-reduced-motion:reduce)').matches)return;var f=0;
function t(){var r=im.parentNode.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;var p=(r.top+r.height/2-innerHeight/2)/innerHeight;im.style.setProperty('--y',(-7-p*8).toFixed(2)+'%')}
addEventListener('scroll',function(){if(!f){f=1;requestAnimationFrame(function(){f=0;t()})}},{passive:true});t()})();
