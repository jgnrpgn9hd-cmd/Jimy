const {chromium}=require('playwright');const fs=require('fs');const [,,F,L,O]=process.argv;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:960,height:1200}});
await p.setContent(`<style>*{margin:0}body{width:960px;height:1200px;position:relative;overflow:hidden}img{position:absolute}</style><img src="data:image/png;base64,${fs.readFileSync(F).toString('base64')}"><img style="height:38px;right:56px;bottom:40px" src="data:image/svg+xml;base64,${fs.readFileSync(L).toString('base64')}">`);
await p.waitForTimeout(400);await p.screenshot({path:O});await b.close()})()
