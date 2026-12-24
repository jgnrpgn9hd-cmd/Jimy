const{chromium}=require('playwright'),fs=require('fs');const R='/home/user/Jimy/jimenez-da/',U='/root/.claude/uploads/671e7f6e-aa7c-57b7-a642-3a726a601dfd/',V='site-avantpied/img/',O=R+'instagram/serie/';fs.mkdirSync(O,{recursive:true});
const d=f=>'data:image/'+(f.endsWith('svg')?'svg+xml':'jpeg')+';base64,'+fs.readFileSync(f).toString('base64');
const css=fs.readFileSync(R+'site/polices.css','utf8'),logo=d(R+'site/img/logo-clair.svg');
const S=[
['1-huile',U+'c385d260-image.jpg','50% 45%','Huile d’olive vierge extra','Récoltée tôt,<br>pressée à froid.'],
['2-chorizo',U+'15127d64-image.jpg','58% 82%','Chorizo ibérique','Rouge de paprika,<br>parfumé à l’ail.'],
['3-glands',U+'5a8902cf-image.jpg','50% 40%','Jambon 100 % ibérique','Tout son goût<br>commence ici.'],
['4-saucisson',V+'v-salchichon.jpg','50% 50%','Saucisson ibérique','Plus doux<br>que le chorizo,<br>et bien poivré.'],
['5-premiere-recolte',U+'f7102509-image.jpg','50% 40%','Huile d’olive, première récolte','La plus vive.<br>À goûter crue,<br>sur une tomate.'],
['6-longe',V+'v-lomo-bellota-100.jpg','12% 100%','Longe séchée, 100 % ibérique','Un seul morceau,<br>tranché très fin.'],
['7-recolte',U+'dd3db769-image.jpg','50% 50%','Huile d’olive d’Andalousie','Du filet<br>à la bouteille.'],
['8-charcuterie',U+'ded14ea7-image.jpg','50% 40%','Charcuterie ibérique','On les suspend,<br>et on attend.']];
(async()=>{const b=await chromium.launch();await Promise.all(S.flatMap(([k,f,pos,l,t])=>[['publication',1350,138,960],['story',1920,390,1380]].map(async([n,h,bot,ih])=>{const p=await b.newPage({viewport:{width:1080,height:h}});
await p.setContent(`<style>${css}*{margin:0}body{width:1080px;height:${h}px;overflow:hidden;position:relative;background:#2A1812;color:#F2E6CF;font-family:Caprasimo,serif;line-height:1}h1{font-weight:400;font-size:101px;line-height:1.08;white-space:nowrap}</style><div style="position:absolute;left:0;right:0;top:0;height:${ih}px;background:url(${d(f)}) ${pos}/${{2:1,6:1}[k[0]]?'auto '+Math.round(ih*(k[0]=='2'?1.32:1.18))+'px':'cover'}"></div><div style="position:absolute;left:0;right:0;top:0;height:${ih+2}px;background:linear-gradient(rgba(42,24,18,0) 45%,rgba(42,24,18,.75) 74%,#2A1812 98%)"></div><div style="position:absolute;left:64px;bottom:${bot}px"><p style="font-size:52px;margin-bottom:26px;white-space:nowrap">${l}</p><h1>${t}</h1></div><img src="${logo}" style="position:absolute;left:64px;bottom:${bot-76}px;height:56px">`.replace(`bottom:${bot}px"><p`,`bottom:${bot+48}px"><p`),{waitUntil:'load'});
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);const w=await p.evaluate(()=>Math.max(...[...document.querySelectorAll('h1,p')].map(e=>e.getBoundingClientRect().right)));if(w>1030)console.log('large',k,w);await p.screenshot({path:O+k+'-'+n+'.png'});await p.close()})));await b.close()})()
