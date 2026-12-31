const {chromium}=require('playwright');const A='/home/user/Jimy/jimenez-da/shopify/theme-neuf-v3/brouillon/assets/';const loc=process.argv[2]=='loc',O=process.argv[3]||'tn';require('fs').mkdirSync(O,{recursive:true});
(async()=>{const b=await chromium.launch();setTimeout(()=>{console.log('long');process.exit(1)},58000);
await Promise.all([['s',375,600],['m',390,760],['d',1366,700]].map(async([n,w,h])=>{const p=await b.newPage({viewport:{width:w,height:h}});p.setDefaultTimeout(9000);let i=1;
if(loc)await p.route(/\/(neuf-base|neuf|table)\.(css|js)/,r=>{const f=r.request().url().match(/(neuf-base|neuf|table)\.(css|js)/);r.fulfill({contentType:f[2]=='js'?'text/javascript':'text/css',path:A+f[0]})});
await p.addInitScript(()=>{try{localStorage.setItem('lj-offres',Date.now()+9e9)}catch{}});
const pr=async()=>p.addStyleTag({content:'#preview-bar-iframe,#PBarNextFrameWrapper,#shopify-pc__banner,shopify-chat{display:none!important}'});
const s=async t=>{await p.waitForTimeout(500);await p.screenshot({path:`${O}/${n}${i++}.png`});const x=await p.evaluate(()=>{const c=document.querySelector('#table-c');return c?[c.scrollHeight-c.clientHeight,c.scrollWidth-c.clientWidth]:0});console.log(n,t,'reste a defiler',x)};
try{await p.goto('https://losjimenez.com/?preview_theme_id=214949069145');await pr();await p.click('.hk [data-va]');await s('etape1');
await p.click('.chx button:has(em)');await p.waitForTimeout(1400);await s('etape2');await p.click('.chx button:has(em)');await p.waitForTimeout(1400);await s('etape3');await p.click('.chx button:has(em)');await p.waitForTimeout(1500);await s('fin');
await p.evaluate(()=>document.querySelector('#table-c').scrollTo(0,9999));await s('finbas');
await p.goBack();await p.waitForTimeout(600);console.log(n,'retour ->',await p.evaluate(()=>location.hash+' '+document.querySelector('#table h2')?.textContent));
await p.reload();await p.waitForTimeout(900);console.log(n,'recharge ->',await p.evaluate(()=>location.hash+' ouvert='+document.querySelector('#table').open));await pr();
await p.goto('https://losjimenez.com/?preview_theme_id=214949069145');await pr();await p.click('.hk [data-va]');await s('reprise')}catch(e){console.log(n,'ERR',e.message.slice(0,120))}}));process.exit()})()
