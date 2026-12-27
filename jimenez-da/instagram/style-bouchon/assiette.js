const {chromium}=require('playwright');const fs=require('fs');const [,,F,L,O,Y='56',H='46',S='left']=process.argv;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.setContent(`<style>*{margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden}img{position:absolute}</style><img style="width:1080px" src="data:image/jpeg;base64,${fs.readFileSync(F).toString('base64')}"><img style="height:${H}px;${S}:36px;bottom:${Y}px" src="data:image/svg+xml;base64,${fs.readFileSync(L).toString('base64')}">`);
await p.waitForTimeout(600);await p.screenshot({path:O});await b.close()})()
