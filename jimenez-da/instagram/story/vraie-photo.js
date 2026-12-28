// node vraie-photo.js : la story « gout d'Espagne » avec de vraies photos
const {chromium}=require('playwright'),fs=require('fs'),A=__dirname+'/../../shopify/theme-range/assets/',N=__dirname+'/../photos-nettes/';
const u=(f,m)=>`data:${m};base64,${fs.readFileSync(f).toString('base64')}`;
const V={'gout-espagne-jambon':['4-tapas.jpg','#1d120d',590,1450]};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const n in V){const[f,c,t,h]=V[n];await p.setContent(`<style>${fs.readFileSync(A+'polices.css','utf8')}*{margin:0}body{width:1080px;height:1920px;background:${c};position:relative;overflow:hidden;color:#F2E6CF}
.f{position:absolute;left:0;right:0;top:${t}px;height:${h}px;background:url(${u(N+f,'image/jpeg')}) center/cover}.g{position:absolute;left:0;right:0;top:${t-2}px;height:640px;background:linear-gradient(${c},${c}f5 28%,${c}a0 50%,${c}00)}
img{position:absolute;left:80px;top:255px;width:300px}h1{position:absolute;left:80px;top:365px;font:400 118px/1.04 Caprasimo}p{position:absolute;left:82px;top:755px;font:500 43px/1.35 Alegreya}</style>
<div class=f></div><div class=g></div><img src="${u(A+'logo-clair.svg','image/svg+xml')}"><h1>Le goût<br>d’Espagne,<br>livré chez vous.</h1><p>Jambon ibérique, charcuterie<br>et huile d’olive vierge extra.</p>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:`${__dirname}/${n}.png`})}await b.close()})()
