const{chromium}=require('playwright'),fs=require('fs');const R='/home/user/Jimy/jimenez-da/';
const d=f=>'data:image/'+({png:'png',webp:'webp'}[f.split('.').pop()]||'jpeg')+';base64,'+fs.readFileSync(f).toString('base64');
const css=fs.readFileSync(R+'site/polices.css','utf8'),mur=d('site/img/carreaux.webp'),cap=d('cap-0.png');
const T=(w,top,band,ty,fs_)=>`<div style="position:absolute;inset:0;background:url(${mur}) 50% 0/540px"></div><div style="position:absolute;left:0;right:0;top:${band}px;bottom:0;background:#F2E6CF"></div>
<div style="position:absolute;left:50%;transform:translateX(-50%);top:${top}px;padding:16px;background:#120a07;border-radius:74px;box-shadow:0 34px 60px rgba(42,24,18,.6),0 0 0 3px #5b4a40"><img src="${cap}" style="display:block;width:${w}px;border-radius:58px"></div>
<h1 style="top:${ty}px;font-size:${fs_}px">Bientôt en ligne.</h1>`;
const S={publication:[1350,T(486,50,900,1172,112)],story:[1920,T(540,210,1180,1440,112)]};
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(S).map(async([k,[h,x]])=>{const p=await b.newPage({viewport:{width:1080,height:h}});await p.setContent(`<style>${css}*{margin:0}body{width:1080px;height:${h}px;overflow:hidden;position:relative}h1{position:absolute;left:0;right:0;text-align:center;font-weight:400;font-family:Caprasimo,serif;line-height:1;color:#2A1812;white-space:nowrap}</style>${x}`,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:`tel-${k}.png`})}));await b.close()})()
