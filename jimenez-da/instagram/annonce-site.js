const {chromium}=require('playwright');const fs=require('fs');const [,,T,P,OUT]=process.argv;
const u=(f,t)=>`data:${t};base64,${fs.readFileSync(f).toString('base64')}`;
const ham=u(P+'/ph/v-jambon-b100.png','image/png'),sau=u(P+'/sc/c.png','image/png'),logo=u(T+'/logo-clair.svg','image/svg+xml');
const base=`<style>${fs.readFileSync(T+'/polices.css','utf8')}*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;color:#F2E6CF;font-family:Caprasimo}div,img{position:absolute}.l{left:50%;transform:translateX(-50%)}.w{left:0;right:0;text-align:center;line-height:.9;white-space:nowrap}</style>`;
const V={
jambon:`<body style="background:#8F2B1B"><div class="w" style="top:120px;font-size:292px">Ouvert</div><img src="${ham}" style="width:1000px;left:40px;top:262px;filter:drop-shadow(0 26px 30px rgba(40,10,4,.45))"><img class="l" src="${logo}" style="height:58px;bottom:70px"></body>`,
saucissons:`<body style="background:#2A1812"><img src="${sau}" style="width:1080px;left:0;top:-4px;-webkit-mask:linear-gradient(#000 70%,transparent 87%)"><div class="w" style="top:915px;font-size:276px">Ouvert</div><img class="l" src="${logo}" style="height:58px;bottom:70px"></body>`};
(async()=>{const b=await chromium.launch();for(const k in V){const p=await b.newPage({viewport:{width:1080,height:1350}});await p.setContent(base+V[k]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:`${OUT}/${k}.png`})}await b.close()})()
