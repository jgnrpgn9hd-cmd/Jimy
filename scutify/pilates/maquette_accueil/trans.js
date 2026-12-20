(function(){var R=matchMedia('(prefers-reduced-motion:reduce)').matches;if(R)return;
addEventListener('pageshow',function(){document.body.classList.remove('vh-out')});
document.addEventListener('click',function(e){var a=e.target.closest('a[href]');if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||a.target)return;
var h=a.getAttribute('href');if(!h||h[0]==='#'||/^(https?:|mailto:|tel:)/.test(h)||a.hasAttribute('download'))return;
var u=new URL(a.href,location.href);if(u.pathname===location.pathname&&u.hash)return;
e.preventDefault();document.body.classList.add('vh-out');setTimeout(function(){location.href=a.href},260)})})();
