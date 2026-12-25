const {chromium}=require('playwright');const fs=require('fs');const [,,F,L,O,C]=process.argv;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.setContent(`<style>*{margin:0}body{background:${C};width:1080px;height:1350px;position:relative;overflow:hidden}img{position:absolute}</style><img style="width:1400px;left:-190px;top:170px" src="data:image/jpeg;base64,${fs.readFileSync(F).toString('base64')}"><img style="height:46px;right:56px;bottom:52px" src="data:image/svg+xml;base64,${fs.readFileSync(L).toString('base64')}">`);
await p.waitForTimeout(400);await p.screenshot({path:O});await b.close()})()
