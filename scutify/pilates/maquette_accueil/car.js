(function(){var r=document.getElementById('carr');if(!r)return;var bs=document.querySelectorAll('.car-n button');
function st(){var m=r.scrollWidth-r.clientWidth;document.querySelector('.car').classList.toggle('plein',m<4);bs[0].disabled=r.scrollLeft<4;bs[1].disabled=r.scrollLeft>m-4}
bs.forEach(function(b){b.addEventListener('click',function(){var c=r.querySelector('.pc');r.scrollBy({left:(+b.dataset.c)*(c.offsetWidth+16),behavior:'smooth'})})});
r.addEventListener('scroll',st,{passive:true});addEventListener('resize',st);st()})();
