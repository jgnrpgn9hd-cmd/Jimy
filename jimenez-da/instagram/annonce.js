const{chromium}=require('playwright'),fs=require('fs');const R='/home/user/Jimy/jimenez-da/';
const d=f=>'data:image/'+({png:'png',svg:'svg+xml',webp:'webp'}[f.split('.').pop()]||'jpeg')+';base64,'+fs.readFileSync(f).toString('base64');
const css=fs.readFileSync(R+'site/polices.css','utf8'),logo=d(R+'site/img/logo-clair.svg'),I='site-avantpied/img/';
const U='/root/.claude/uploads/671e7f6e-aa7c-57b7-a642-3a726a601dfd/';
const mur=d('mail/mail-carreaux.jpg');
const col=(f,p,z,x,w,h)=>`<div style="position:absolute;left:${x}px;top:0;width:${w}px;height:${h}px;background:url(${d(f)}) ${p}/${z}"></div>`;
const bandes=h=>col(I+'tranches.jpg','50% 50%','auto 115%',0,352,h)+col(U+'15127d64-image.jpg','50% 72%','auto 135%',364,352,h)+col(U+'c385d260-image.jpg','50% 50%','cover',728,352,h);
const P={
'annonce-publication':[1080,1350,bandes(800)+`<h1 style="position:absolute;left:84px;right:60px;top:872px;font-size:112px">La boutique ouvre bientôt.</h1><img src="${logo}" style="position:absolute;left:84px;top:1206px;height:52px">`],
'annonce-story':[1080,1920,bandes(900)+`<div style="position:absolute;left:0;right:0;top:980px;text-align:center"><img src="${logo}" style="height:64px;display:block;margin:0 auto 44px"><h1 style="font-size:124px">La boutique<br>ouvre bientôt.</h1></div><div style="position:absolute;left:0;right:0;bottom:0;height:216px;background:url(${mur}) 0 0/1080px"></div>`]};
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(P).map(async([k,[w,h,x]])=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent(`<style>${css}*{margin:0;box-sizing:border-box}body{width:${w}px;height:${h}px;overflow:hidden;position:relative;background:#2A1812;color:#F2E6CF}h1{font:400 100px/1.08 Caprasimo,serif}</style>${x}`,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);console.log(k,await p.evaluate(()=>document.fonts.check('100px Caprasimo')));await p.screenshot({path:R+'instagram/'+k+'.png'})}));await b.close()})()
