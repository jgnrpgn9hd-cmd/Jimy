const {chromium}=require('playwright');const fs=require('fs');const [,,A,P,OUT]=process.argv;const L=JSON.parse(fs.readFileSync(P+'/l.json'));
const d=(f,t)=>`data:${t};base64,${fs.readFileSync(f).toString('base64')}`;
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(L).map(async([k,v])=>{const p=await b.newPage({viewport:{width:1440,height:1800}});
const cre=v.bg=='#F2E6CF',x=(1440-v.W)/2|0,y=v.full?0:Math.max(110,((1800-150-v.H)/2|0)),png=/jambon|morcon/.test(k);
await p.setContent(`<style>*{margin:0}body{width:1440px;height:1800px;position:relative;overflow:hidden;background:${v.bg}}img,div{position:absolute}</style><img style="left:${x}px;top:${y}px;${png?'filter:drop-shadow(0 26px 26px rgba(30,10,4,.35))':''}" src="${d(P+'/'+k+'.png','image/png')}">${v.full?'<div style="left:0;right:0;bottom:0;height:420px;background:linear-gradient(transparent,rgba(20,11,8,.85))"></div>':''}<img style="height:76px;left:50%;transform:translateX(-50%);bottom:88px" src="${d(A+'/'+(cre?'logo.svg':'logo-clair.svg'),'image/svg+xml')}">`);
await p.waitForTimeout(400);await p.screenshot({path:`${OUT}/${k}.png`})}));await b.close()})()
