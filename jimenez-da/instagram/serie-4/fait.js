// node fait.js : 9 publications 1080x1350, photo + phrase
const {chromium}=require('playwright'),fs=require('fs'),A=__dirname+'/../../shopify/theme-range/assets/',N=__dirname+'/../photos-nettes/',S='/tmp/claude-0/s/235209592962/scratchpad/';
const u=(f,m='image/jpeg')=>`data:${m};base64,${fs.readFileSync(f).toString('base64')}`,CR='#F2E6CF',BQ='#8F2B1B',BR='#2A1812';
const UP='/root/.claude/uploads/671e7f6e-aa7c-57b7-a642-3a726a601dfd/';
// fond, photo(css), texte(css), couleur, titre, sous-titre, logo clair ?
const ph=(f,css,m)=>`<div style="position:absolute;background:url(${u(f,m)}) center/cover;${css}"></div>`,full='inset:0;';
const bas='<div style="position:absolute;left:0;right:0;bottom:0;height:330px;background:linear-gradient(transparent,rgba(20,11,8,.82))"></div>';
const V={
'1-jambon-tranche':['#2B1A13',ph(S+'ph/jambon-lame-grand.jpg','left:0;top:330px;width:1080px;height:1080px;'),'top:120px;font-size:138px',CR,'Juste<br>une tranche.','C’est ce qu’ils disent tous.',1],
'2-huile-placard':[CR,ph(S+'reel/v2fond.png','left:0;top:-425px;width:1080px;height:1920px;','image/png'),'top:72px;font-size:100px',BR,'Elle ne va pas<br>dans le placard.','',0],
'3-chorizo-planque':[BR,ph(S+'ph/chorizo-entier.jpg',full)+bas,'top:110px;font-size:138px',CR,'Planquez<br>le chorizo.','Vos amis arrivent.',1],
'4-olivier-avant':[BR,ph(N+'2-olivier.jpg',full)+`<div style="position:absolute;inset:0;background:linear-gradient(rgba(14,21,40,.85),rgba(14,21,40,.55) 28%,transparent 50%)"></div>`,'top:96px;font-size:120px',CR,'Votre huile,<br>avant.','',1],
'5-saucisson-touche':[BQ,ph(S+'ph/accueil-charcuterie.jpg','left:540px;top:0;width:540px;height:1350px;background-position:44% 50%;'),'top:330px;font-size:104px;width:470px;left:64px',CR,'On ne<br>touche<br>pas.','Enfin, pas encore.',1],
'6-huile-pain':['#8f8e93',ph(S+'pub/coupage.png',full,'image/png'),'top:62px;font-size:112px',BR,'Le pain sec,<br>c’est fini.','',0],
'7-resolutions':[BQ,'','top:215px;font-size:138px;left:80px',CR,'Cette année :<br>moins<br>de chips,<br>plus<br>de jambon.','',1],
'8-olives-kilos':[BR,ph(N+'5-olives.jpg',full)+`<div style="position:absolute;left:120px;right:120px;top:350px;height:650px;background:${CR}"></div>`,'top:420px;left:0;width:1080px;text-align:center;font-size:104px',BR,'Il en faut<br>des kilos<br>pour un litre.','Alors on ne laisse rien dans l’assiette.',2],
'9-saucisson-grosse':[BR,ph(N+'07-tranches.jpg','left:0;top:440px;width:1080px;height:910px;')+bas,'top:92px;font-size:122px',CR,'Qui a pris<br>la plus grosse ?','',3]};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}}),L={0:u(A+'logo.svg','image/svg+xml'),1:u(A+'logo-clair.svg','image/svg+xml')};L[2]=L[0];L[3]=L[1];
const css=fs.readFileSync(A+'polices.css','utf8');for(const n in V){const[bg,im,t,c,h,s,lo]=V[n];const lp=lo==2?'left:425px;top:900px;width:230px':n[0]=='5'?'left:64px;bottom:64px;width:230px':n[0]=='7'?'left:80px;bottom:76px;width:260px':'right:60px;bottom:56px;width:250px';
await p.setContent(`<style>${css}*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:${bg};position:relative;overflow:hidden}.t{position:absolute;left:70px;color:${c};font-family:Caprasimo;line-height:1.04}.t p{font:500 44px/1.3 Alegreya;margin-top:26px}img{position:absolute;${lp}}</style>${im}<div class=t style="${t}">${h}${s?`<p>${s}</p>`:''}</div><img src="${L[lo]}">`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:`${__dirname}/${n}.png`})}await b.close()})()
