const{chromium}=require('playwright'),fs=require('fs');
const d=f=>'data:image/'+({png:'png',webp:'webp'}[f.split('.').pop()]||'jpeg')+';base64,'+fs.readFileSync(f).toString('base64');
const ham=d('pendu.png'),mur=d('site/img/carreaux.webp'),lame=d('sachet/jambon-couteau.jpg');
const T=(h,H,r)=>`<div style="position:absolute;inset:0;background:url(${mur}) 50% 50%/540px"></div><div style="position:absolute;inset:0;background:radial-gradient(ellipse at 45% 40%,rgba(42,24,18,0) 45%,rgba(42,24,18,.38))"></div><img src="${ham}" style="position:absolute;height:${H}px;left:50%;top:50%;transform:translate(-50%,-50%) rotate(${r}deg);filter:drop-shadow(10px 34px 26px rgba(42,24,18,.6))">`;
const L=(y)=>`<img src="${lame}" style="position:absolute;left:-30px;top:${y}px;width:1290px">`;
const S={'mur-publication':[1350,T(1350,1310,38)],'mur-story':[1920,T(1920,1440,28)],'lame-publication':[1350,L(140)],'lame-story':[1920,L(420)]};
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(S).map(async([k,[h,x]])=>{const p=await b.newPage({viewport:{width:1080,height:h}});await p.setContent(`<body style="margin:0;width:1080px;height:${h}px;overflow:hidden;position:relative;background:#2A1912">${x}`,{waitUntil:'load'});await p.screenshot({path:`sans-${k}.png`})}));await b.close()})()
