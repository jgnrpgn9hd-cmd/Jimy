// node naturel-texte.js <image nettoyee> : pose le logo et les textes
const {chromium}=require('playwright'),fs=require('fs'),A=__dirname+'/../../shopify/theme-range/assets/';const u=(f,m)=>`data:${m};base64,${fs.readFileSync(f).toString('base64')}`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1088,height:1920}});
await p.setContent(`<style>${fs.readFileSync(A+'polices.css','utf8')}*{margin:0}body{width:1088px;height:1920px;background:url(${u(process.argv[2],'image/png')});position:relative;color:#F2E6CF}img{position:absolute;left:66px;top:285px;width:300px}h1{position:absolute;left:66px;top:420px;font:400 112px/1.05 Caprasimo}p{position:absolute;left:68px;top:925px;font:500 38px/1.35 Alegreya}</style>
<img src="${u(A+'logo-clair.svg','image/svg+xml')}"><h1>Le goût<br>d’Espagne,<br>livré<br>chez vous.</h1><p>Jambon ibérique,<br>charcuterie et huile<br>d’olive vierge extra.</p>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:__dirname+'/gout-espagne-naturel.png'});await b.close()})()
