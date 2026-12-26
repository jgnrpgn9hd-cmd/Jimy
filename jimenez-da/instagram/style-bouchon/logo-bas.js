const {chromium}=require('playwright');const fs=require('fs');const [,,F,L,O]=process.argv;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.setContent(`<style>*{margin:0}img{position:absolute}</style><img style="left:0;top:0" src="data:image/png;base64,${fs.readFileSync(F).toString('base64')}"><img style="height:46px;right:56px;bottom:52px" src="data:image/svg+xml;base64,${fs.readFileSync(L).toString('base64')}">`);
await p.waitForTimeout(400);await p.screenshot({path:O});await b.close()})()
