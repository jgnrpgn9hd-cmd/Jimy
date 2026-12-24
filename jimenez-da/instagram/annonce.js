const{chromium}=require('playwright'),fs=require('fs');const R='/home/user/Jimy/jimenez-da/';
const d=f=>'data:image/'+({png:'png',svg:'svg+xml',webp:'webp'}[f.split('.').pop()]||'jpeg')+';base64,'+fs.readFileSync(f).toString('base64');
const css=fs.readFileSync(R+'site/polices.css','utf8'),logo=d(R+'site/img/logo-clair.svg'),mur=d('site/img/carreaux.webp'),J=d('pendu.png');
const S=(H,dt,hj,ty,fs_,lh)=>`<div style="position:absolute;inset:0;background:url(${mur}) 0 0/540px"></div>
<div style="position:absolute;left:135px;right:135px;top:${dt}px;bottom:0;background:#2A1812;border-radius:405px 405px 0 0;box-shadow:0 0 0 14px #F2E6CF"></div>
<div style="position:absolute;left:538px;top:${dt}px;width:4px;height:110px;background:#F2E6CF"></div>
<img id=j src="${J}" style="position:absolute;top:${dt+92}px;height:${hj}px;left:540px;transform:translateX(-69.4%)">
<div style="position:absolute;left:135px;right:135px;top:${ty}px;text-align:center"><h1 style="font-size:${fs_}px">Ça ouvre<br>bientôt.</h1><img src="${logo}" style="height:${lh}px;margin-top:36px"></div>`;
const P={'annonce-publication':[1350,S(1350,70,690,890,124,50)],'annonce-story':[1920,S(1920,270,880,1290,132,58)]};
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(P).map(async([k,[h,x]])=>{const p=await b.newPage({viewport:{width:1080,height:h}});await p.setContent(`<style>${css}*{margin:0}body{width:1080px;height:${h}px;overflow:hidden;position:relative;background:#2A1812;color:#F2E6CF}h1{font:400 100px/1.06 Caprasimo,serif}</style>${x}`,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({path:k+'.png'})}));await b.close()})()
