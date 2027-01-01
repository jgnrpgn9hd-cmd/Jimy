// node faire.js : 6 publications 1080 x 1350, produits suspendus a la meme barre
const {chromium}=require('playwright'),fs=require('fs'),P=require('path');const R=P.join(__dirname,'../..'),t=require('child_process').execSync(`find ${R} -name logo.svg -o -name logo-clair.svg -o -name polices.css -o -name famille-huile.jpg`).toString().trim().split('\n'),f=n=>t.find(x=>x.endsWith('/'+n));
const u=(p,m)=>`data:${m};base64,`+fs.readFileSync(p).toString('base64'),I=n=>u(`${R}/shopify/theme-neuf-v3/images/pend-${n}.webp`,'image/webp');
const L=u(f('logo.svg'),'image/svg+xml'),C=u(f('logo-clair.svg'),'image/svg+xml');
const B='<i class="b"></i>',lg=`<img class="l" src="${L}">`,lc=`<img class="l" src="${C}">`;
const V=[
['1-jambon',`${B}<img style="height:1010px;left:404px" src="${I('jambon-jabugo')}"><p>Il n’en restera pas.</p>${lg}`],
['2-saucisson',`${B}<img style="height:1060px;left:436px" src="${I('saucisson')}"><p>Qui coupe ?</p>${lg}`],
['3-olivier',`${B}<img style="width:1000px;left:60px" src="${I('olivier')}"><p>Après, c’est de l’huile.</p>${lg}`],
['4-cinq-jambons',`<i class="b" style="top:176px"></i>${['jabugo','b100','b50','campo','cebo'].map((n,i)=>`<span style="left:${30+i*204}px;top:180px"><img src="${I('jambon-'+n)}"></span>`).join('')}<p>Lequel part en premier ?</p>${lg}`],
['5-huile',`<img class="p" src="${u(f('famille-huile.jpg'),'image/jpeg')}">${lc}`],
['6-chorizo',`<img class="p" src="${u(R+'/tunnel/img/entree.jpg','image/jpeg')}"><img class="l" style="left:64px;right:auto;top:64px;bottom:auto" src="${C}">`]];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});for(const[n,h]of V){await p.setContent(`<style>${fs.readFileSync(f('polices.css'),'utf8')}*{margin:0}body{width:1080px;height:1350px;background:#F7F0E1;position:relative;overflow:hidden}img{position:absolute;top:96px}.b{position:absolute;top:92px;left:0;right:0;height:4px;background:#2A1812}span{position:absolute;top:96px;width:204px;height:820px}span img{top:0;height:830px;left:50%;transform:translateX(-50%)}p{position:absolute;left:64px;bottom:58px;font:400 68px/1 Alegreya;letter-spacing:-.015em;color:#2A1812}.l{top:auto;bottom:62px;right:64px;width:210px;height:auto}.p{inset:0;width:1080px;height:1350px;object-fit:cover}</style>${h}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:`${__dirname}/${n}.png`})}await b.close()})()
