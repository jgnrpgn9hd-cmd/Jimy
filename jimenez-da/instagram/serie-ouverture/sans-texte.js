const {chromium}=require('playwright');const fs=require('fs');const [,,T,P,OUT]=process.argv;
const u=(f,t='image/jpeg')=>`url(data:${t};base64,${fs.readFileSync(P+f).toString('base64')})`;
const svg=n=>`data:image/svg+xml;base64,${fs.readFileSync(T+'/'+n).toString('base64')}`;
const C='#F2E6CF',N='#2A1812',R='#8F2B1B';
const css=`<style>${fs.readFileSync(T+'/polices.css','utf8')}*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;color:${C};background:${N};font-family:Caprasimo}div,img,i{position:absolute}.logo{height:56px;left:50%;transform:translateX(-50%);bottom:64px;z-index:9}.w{white-space:nowrap;line-height:.92;z-index:3}.im{background-repeat:no-repeat}.o{left:0;right:0}</style>`;
const logo=(n='logo-clair.svg',s='')=>`<img class="logo" style="${s}" src="${svg(n)}">`;
// data-w : largeur voulue du mot
const w=(t,W,s)=>`<div class="w" data-w="${W}" style="${s}">${t}</div>`;
const bas=(h,c='20,11,8')=>`<div class="o" style="bottom:0;height:${h}px;background:linear-gradient(transparent,rgba(${c},.88) 72%)"></div>`;
const haut=(h,c='20,11,8')=>`<div class="o" style="top:0;height:${h}px;background:linear-gradient(rgba(${c},.8),transparent)"></div>`;
const L=(n)=>logo(n,'left:auto;right:56px;transform:none;bottom:54px;height:46px');
const ph=(f,z,pos,c)=>`<body><div class="im" style="inset:0;background-image:${u(f)};background-size:${z};background-position:${pos}"></div><div style="right:0;bottom:0;width:760px;height:420px;background:radial-gradient(ellipse at 100% 100%,rgba(${c||'20,11,8'},.72),transparent 68%)"></div>${L()}</body>`;
const V={
'02-olives':ph('/ph/entree-olives.jpg','1080px auto','0 -150px'),
'03-jambon':`<body style="background:${R}"><div class="im" style="left:20px;top:150px;width:1040px;height:1040px;background-image:${u('/ph/v-jambon-b100.png','image/png')};background-size:1040px;filter:drop-shadow(0 26px 30px rgba(40,10,4,.45))"></div>${L()}</body>`,
'04-olivier':ph('/ph/branche.jpg','1080px auto','0 -60px','16,18,8'),
'05-cuillere':ph('/ph/entree-huile.jpg','auto 1350px','-640px 0','16,20,14'),
'06-saucisson':ph('/pub/sal.jpg','1350px','0 0'),
'07-glands':`<body><div class="im" style="left:172px;top:130px;width:736px;height:1020px;background-image:${u('/ph/glands.jpg')};background-position:0 -40px"></div>${L()}</body>`,
'08-tranches':ph('/pub/src/v-lomito-bellota.jpg','1350px','0 0'),
'09-ceramique':ph('/ph/ceramique.jpg','1080px auto','0 -330px'),
'10-chorizo':ph('/ph/entree-charcuterie.jpg','auto 1350px','-610px 0'),
'11-morcon':`<body style="background:${C}"><div class="im" style="left:28px;top:150px;width:1024px;height:1000px;background-image:${u('/pub/src/v-morcon-chorizo.png','image/png')};background-size:1130px;background-position:-60px -50px;filter:drop-shadow(0 22px 22px rgba(42,24,18,.28))"></div>${L('logo.svg')}</body>`,
'12-saucissons':`<body><div class="im" style="inset:0;background-image:${u('/sc/c.png','image/png')};background-size:1084px auto;background-position:-2px -3px"></div><div style="right:0;bottom:0;width:760px;height:420px;background:radial-gradient(ellipse at 100% 100%,rgba(20,11,8,.8),transparent 68%)"></div>${L()}</body>`};
(async()=>{const b=await chromium.launch();await Promise.all(Object.keys(V).map(async k=>{const p=await b.newPage({viewport:{width:1080,height:1350}});await p.setContent(css+V[k]);await p.evaluate(async()=>{await document.fonts.load('100px Caprasimo');for(const e of document.querySelectorAll('.w')){e.style.fontSize='100px';e.style.fontSize=100*e.dataset.w/e.offsetWidth+'px'}});await p.waitForTimeout(500);await p.screenshot({path:`${OUT}/${k}.png`})}));await b.close()})()
