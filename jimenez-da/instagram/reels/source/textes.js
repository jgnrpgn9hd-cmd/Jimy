// node textes.js <dossier-sortie> : ecrit les textes et la carte de fin en PNG transparents
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const O=process.argv[2];
const A=path.resolve(__dirname,'../../../shopify/theme-range/assets');
const T={j1:'Juste<br>une tranche.',j2:'Bon, deux.',j3:'Trois, allez.',j4:'Qui a fini<br>le jambon ?',
c1:'Vos amis arrivent<br>dans 5 minutes.',c2:'Planquez<br>le chorizo.',c3:'Et le saucisson.',c4:'Laissez-leur<br>les chips.',
h1:'Au début,<br>il y a ça.',h2:'Puis ça.',h3:'Puis ça.',h4:'Et à la fin, il faut<br>plus de pain.'};
const F={fj:'Jambon ibérique d’Andalousie',fc:'Charcuterie ibérique d’Andalousie',fh:'Huile d’olive d’Andalousie'};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
const css=fs.readFileSync(A+'/polices.css','utf8');const logo=Buffer.from(fs.readFileSync(A+'/logo-clair.svg')).toString('base64');
const base=`<style>${css}*{margin:0}body{width:1080px;height:1920px;position:relative;color:#F2E6CF;text-align:center}h1{font:400 104px/1.08 Caprasimo;position:absolute;left:0;right:0;top:300px}h1.g{top:800px}img{position:absolute;left:190px;width:700px;top:790px}p{position:absolute;left:0;right:0;font:400 50px/1.3 Alegreya;top:960px}p.s{top:1050px;font:400 56px Caprasimo}</style>`;
const go=async(n,h)=>{await p.setContent(base+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:`${O}/${n}.png`,omitBackground:true})};
for(const k in T)await go(k,`<h1 class="${/j4|c4/.test(k)?'g':''}" style="${k=='h4'?'color:#2A1812':''}">${T[k]}</h1>`);
for(const k in F)await go(k,`<img src="data:image/svg+xml;base64,${logo}"><p>${F[k]}</p><p class=s>losjimenez.com</p>`);
console.log(await p.evaluate(()=>[...document.fonts].map(f=>f.family+f.status).join()));await b.close()})()
