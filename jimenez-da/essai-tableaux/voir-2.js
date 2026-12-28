// Captures de l'essai 2 : node voir-2.js <dossier>
const {chromium}=require('playwright'),O=process.argv[2];(async()=>{const b=await chromium.launch();const w=setTimeout(()=>{console.log('trop long');process.exit(1)},70000);
await Promise.all([['d',1440,900],['m',390,844]].map(async([n,w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}});p.setDefaultTimeout(8000);p.on('pageerror',e=>console.log(n,e.message));await p.goto('file://'+__dirname+'/los-jimenez-essai-2.html');let i=0;const s=async(t=500)=>{await p.waitForTimeout(t);await p.screenshot({path:`${O}/g-${n}${String(i++).padStart(2,'0')}.jpg`,type:'jpeg',quality:86});const x=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(x>0)console.log(n,i,'deborde',x)};const y=v=>p.evaluate(v=>scrollTo(0,v),v);
await s();await p.click('.pt button:nth-child(2)');await s(1700);await p.click('.pt button:nth-child(3)');await s(1700);
const g=await p.evaluate(()=>{const o=q=>{const e=document.querySelector(q).getBoundingClientRect();return[e.top+scrollY,e.height]};return{c:o('.calme'),s:o('.scene'),d:o('.duo'),f:o('.fin'),H:document.body.scrollHeight}});
await y(g.c[0]);await s();await y(g.c[0]+h*.75);await s();for(let k=0;k<4;k++){await y(g.s[0]+(g.s[1]-h)*k/3);await s()}await y(g.d[0]);await s();await y(g.f[0]+h*1.1);await s();
await p.click('.fin [data-r=jambons]');await s();await y(h*.8);await s();await y(h*1.6);await s();await p.click('.ong [data-r=charcuterie]');await y(h*1.6);await s();
await p.click('.ong [data-r=jambons]');await p.click('[data-p=jambon-b100]');await s();await y(h);await s(700);await y(h*1.95);await s();
await p.click(n=='d'?'.col-h [data-ajout]':'.ac [data-ajout]');await s();console.log(n,await p.textContent('.bas-p'))}));clearTimeout(w);await b.close()})()
