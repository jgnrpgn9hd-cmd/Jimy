const {chromium}=require('playwright');const fs=require('fs');const [,,LAME,TR,JB]=process.argv;
const A='/home/user/Jimy/jimenez-da/shopify/theme-range/assets/';
const u=f=>'data:image/'+(/svg$/.test(f)?'svg+xml':/png$/.test(f)?'png':'jpeg')+';base64,'+fs.readFileSync(f).toString('base64');
const B='#2b1a13',C='#F2E6CF';
const L=[ // nom,w,h,fond,image,largeur,x,y
['paysage-1-lame',1200,628,B,LAME,1150,50,-270],['paysage-2-tranches',1200,628,B,TR,1200,0,-560],
['carre-1-lame',1200,1200,B,LAME,1300,-65,-20],['carre-2-tranches',1200,1200,B,TR,1200,0,-300],['carre-3-jambon',1200,1200,C,JB,1000,100,100],
['portrait-1-lame',960,1200,B,LAME,1060,-50,70],['portrait-2-tranches',960,1200,B,TR,960,0,-120],
['logo-carre',1200,1200,C,A+'logo.svg',940,130,0],['logo-large',1200,300,C,A+'logo.svg',900,150,0]];
(async()=>{const b=await chromium.launch();for(const [n,w,h,f,i,l,x,y] of L){const p=await b.newPage({viewport:{width:w,height:h}});
const lg=/^logo/.test(n);await p.setContent(`<body style="margin:0;background:${f};overflow:hidden;position:relative;height:${h}px"><img src="${u(i)}" style="position:absolute;width:${l}px;left:${x}px;top:${lg?'50%':y+'px'};${lg?'transform:translateY(-50%)':''}">`);await p.waitForTimeout(300);
await p.screenshot(lg?{path:n+'.png'}:{path:n+'.jpg',type:'jpeg',quality:93});await p.close()}await b.close()})()
