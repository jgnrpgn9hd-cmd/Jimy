(function(){var t=document.querySelector('.tapis');if(!t)return;if(!('IntersectionObserver' in window)){t.classList.add('vu');return}
var o=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){t.classList.add('vu');o.disconnect()}})},{threshold:.25});o.observe(t)})();
