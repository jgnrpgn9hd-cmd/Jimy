// node fait.js <photo> <logo-clair.svg> <sortie> : photo recadree 4:5, petit logo en haut sur le fond sombre
const {chromium}=require('playwright');const fs=require('fs');const [,,F,L,O]=process.argv;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.setContent(`<style>*{margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden}img,div{position:absolute}</style><img style="width:1080px;top:-90px" src="data:image/jpeg;base64,${fs.readFileSync(F).toString('base64')}"><img style="height:50px;left:50%;transform:translateX(-50%);top:150px" src="data:image/svg+xml;base64,${fs.readFileSync(L).toString('base64')}">`);
await p.waitForTimeout(400);await p.screenshot({path:O});await b.close()})()
