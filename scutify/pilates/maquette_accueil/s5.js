(function(){var D=document;if(D.body.classList.contains('home'))return;
var RM=matchMedia('(prefers-reduced-motion:reduce)').matches;if(RM)return;
/* grand titre : monte depuis sous la ligne */
var h=D.querySelector('.ph1 h1, .fp .in h1');if(h&&!h.querySelector('.s5-ti')){h.innerHTML='<span class="s5-ti"><span>'+h.innerHTML+'</span></span>';requestAnimationFrame(function(){requestAnimationFrame(function(){D.body.classList.add('s5-go')})})}
/* cartes et blocs : apparaissent en cascade */
var els=[].slice.call(D.querySelectorAll('.cgrid>.pv,.gui .tr,.hi .bl>div:not(.ph),.kit-tx,.ph1 p,.acc details,.av .rv,.faq details,.cp .top'));
var prev=null,i=0;els.forEach(function(e){if(e.parentNode!==prev){prev=e.parentNode;i=0}e.classList.add('s5-rv');e.style.setProperty('--d',(Math.min(i,3)*.08)+'s');i++});
/* images : se découvrent par le bas */
var cl=[].slice.call(D.querySelectorAll('.hi .ph,.kit-im'));cl.forEach(function(e){e.classList.remove('rv');e.classList.add('s5-cl')});
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -10% 0px'});
els.concat(cl).forEach(function(e){io.observe(e)});
/* photo pleine largeur : léger décalage au défilement */
var px=[].slice.call(D.querySelectorAll('.cit img'));px.forEach(function(e){e.classList.add('s5-px')});
if(px.length){var k=0;function f(){k=0;px.forEach(function(e){var r=e.parentNode.getBoundingClientRect(),c=(r.top+r.height/2-innerHeight/2)/innerHeight;e.style.transform='translateY('+(c*-60).toFixed(1)+'px)'})}
 addEventListener('scroll',function(){if(!k){k=1;requestAnimationFrame(f)}},{passive:true});f()}
})();
