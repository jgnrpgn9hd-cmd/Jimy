// Usage : node fait.js <assets du theme> <dossier photos> <sortie>. Meme mise en page que la publication « lame ».
const {chromium}=require('playwright');const fs=require('fs');const [,,A,P,O]=process.argv;
const u=f=>`data:image/${f.endsWith('png')?'png':'jpeg'};base64,${fs.readFileSync(P+'/'+f).toString('base64')}`;
const logo=`data:image/svg+xml;base64,${fs.readFileSync(A+'/logo-clair.svg').toString('base64')}`;
const page=(im,petit,gros,W,top)=>`${im}<div style="position:absolute;left:64px;top:${top}px"><p>${petit}</p><h1 data-w="${W}">${gros}</h1></div><img src="${logo}" style="position:absolute;left:64px;bottom:82px;height:56px">`;
const det=(f,w,x,y)=>`<img src="${u(f)}" style="position:absolute;width:${w}px;left:${x}px;top:${y}px;filter:drop-shadow(0 22px 26px rgba(0,0,0,.45))">`;
const ph=(f,h,py)=>`<div style="position:absolute;left:0;top:0;width:1080px;height:${h}px;background:url(${u(f)}) 0 ${py}px/1080px auto"></div>`;
const V={
'1-jambon':page(det('vid/bt/p-v-jambon-b100.png',930,75,-45),'Jambon ibérique entier','Il va falloir<br>pousser le grille-pain.',952,890),
'2-morcon':page(det('vid/bt/morcon.png',1000,40,-130),'Morcón, le gros chorizo','Ne le jugez pas<br>avant de<br>l’avoir coupé.',850,725),
'3-huile':page(det('vid/bt/c-huile-arbequina-1.png',480,560,165),'Huile d’olive<br>vierge extra','Prévoyez<br>du pain.<br>Beaucoup.',470,470),
'4-saucisson':page(ph('pub/sal.jpg',735,-165),'Saucisson ibérique','Personne n’a dit<br>qu’il fallait<br>partager.',765,775),
'5-lomito':page(ph('pub/src/v-lomito-bellota.jpg',735,-345),'Lomito ibérique','Vous aviez dit<br>deux tranches.<br>On a compté.',700,775)};
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(V).map(async([k,x])=>{const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.setContent(`<style>${fs.readFileSync(A+'/polices.css','utf8')}*{margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#2A1912;color:#F2E6CF;font-family:Caprasimo}p{font-size:44px;margin-bottom:22px;white-space:nowrap}h1{font-weight:400;font-size:100px;line-height:1.06;white-space:nowrap;display:inline-block}</style>${x}`);
await p.evaluate(async()=>{await document.fonts.load('100px Caprasimo');await document.fonts.ready;const h=document.querySelector('h1');h.style.fontSize=100*h.dataset.w/h.offsetWidth+'px'});
await p.waitForTimeout(400);await p.screenshot({path:`${O}/${k}.png`})}));await b.close()})()
