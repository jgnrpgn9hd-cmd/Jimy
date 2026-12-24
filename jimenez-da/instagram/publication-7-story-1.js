const{chromium}=require('playwright'),fs=require('fs');const R='/home/user/Jimy/jimenez-da/';
const d=f=>'data:image/'+({png:'png',svg:'svg+xml',webp:'webp'}[f.split('.').pop()]||'jpeg')+';base64,'+fs.readFileSync(f).toString('base64');
const css=fs.readFileSync(R+'site/polices.css','utf8'),logo=d(R+'site/img/logo-clair.svg'),I='site-avantpied/img/';
const U='/root/.claude/uploads/671e7f6e-aa7c-57b7-a642-3a726a601dfd/';
const mur=d('mail/mail-carreaux.jpg');
const P={
'publication-7-jambon-entier':[1080,1350,`<img src="${d(I+'v-jambon-b100.webp')}" style="position:absolute;left:30px;top:-40px;width:1020px"><h1 style="position:absolute;left:84px;right:60px;top:918px;font-size:104px">Il ne rentre pas dans le frigo.</h1><img src="${logo}" style="position:absolute;left:84px;top:1206px;height:52px">`],
'story-1-chorizo-ou-saucisson':[1080,1920,`<div style="position:absolute;inset:0 0 auto;height:740px;background:url(${d(U+'15127d64-image.jpg')}) 58% 60%/auto 1020px"></div><div style="position:absolute;left:0;right:0;top:740px;height:600px;text-align:center;padding-top:52px"><img src="${logo}" style="height:52px;display:block;margin:0 auto 30px"><h1 style="font-size:104px">Chorizo<br>ou saucisson ?</h1></div>
<div style="position:absolute;left:0;right:0;top:1340px;bottom:0;background:url(${d(I+'v-salchichon.jpg')}) 50% 30%/1080px"></div>`]};
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(P).map(async([k,[w,h,x]])=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent(`<style>${css}*{margin:0;box-sizing:border-box}body{width:${w}px;height:${h}px;overflow:hidden;position:relative;background:#2A1812;color:#F2E6CF}h1{font:400 100px/1.08 Caprasimo,serif}</style>${x}`,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);console.log(k,await p.evaluate(()=>document.fonts.check('100px Caprasimo')));await p.screenshot({path:R+'instagram/'+k+'.png'})}));await b.close()})()
