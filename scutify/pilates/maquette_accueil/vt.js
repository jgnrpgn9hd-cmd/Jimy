(function(){var b=document.createElement('div');b.className='vt-bar';document.body.appendChild(b);
function u(){var H=document.documentElement.scrollHeight-innerHeight;b.style.transform='scaleX('+(H>0?Math.min(1,scrollY/H):0)+')'}addEventListener('scroll',u,{passive:true});u();
if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
document.addEventListener('click',function(e){var a=e.target.closest('a[href]');if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||a.target==='_blank'||a.hasAttribute('download'))return;
 var u=new URL(a.href,location.href);if(u.origin!==location.origin||(u.pathname===location.pathname&&u.hash)||u.href===location.href)return;
 e.preventDefault();document.documentElement.classList.add('vt-out');setTimeout(function(){location.href=u.href},300)});
addEventListener('pageshow',function(){document.documentElement.classList.remove('vt-out')})})();
