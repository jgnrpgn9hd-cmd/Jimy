// Parcours reel sur le brouillon : node essai-boutique.js <d|m> <dossier>. S'arrete a la page de paiement, ne paie rien.
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const[,,n,O]=process.argv,m=n=='m';fs.mkdirSync(O,{recursive:true});setTimeout(()=>{console.log('trop long');process.exit(1)},100000);
const b=await chromium.launch(),p=await b.newPage({viewport:m?{width:390,height:780}:{width:1440,height:860},userAgent:m?'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1':undefined});p.setDefaultTimeout(9000);p.on('pageerror',e=>!/sandbox|localStorage/i.test(e.message)&&console.log(n,'ERR',e.message));
const css='#preview-bar-iframe,#PBarNextFrameWrapper,#shopify-pc__banner{display:none!important}',U='https://losjimenez.com',Q='?preview_theme_id=214949069145';let i=0;
const s=async(f,full)=>{await p.addStyleTag({content:css}).catch(()=>{});if(full)await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,80))}scrollTo(0,0)});await p.waitForTimeout(500);await p.screenshot({path:`${O}/${n}-${i++}-${f}.jpg`,type:'jpeg',quality:86,fullPage:!!full})};
const go=async u=>{const r=await p.goto(U+u+Q);console.log(n,u,r.status(),'deborde',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth),'erreur liquid',await p.evaluate(()=>/Liquid error|translation missing/i.test(document.body.innerText)))};
await go('/');await s('accueil',true);
if(!await p.$('#table')){console.log('pas de table');process.exit()}
await p.click('.une-h [data-va]');await s('jambon');console.log(await p.$$eval('.chx button',l=>l.map(x=>x.innerText.replace(/\n+/g,' | '))));
for(let k=0;k<3;k++){await p.click('.chx button:has(em)');await p.waitForTimeout(1300);if(k<2){await s('etape'+(k+2));console.log(await p.$$eval('.chx button',l=>l.map(x=>x.innerText.replace(/\n+/g,' | '))))}}
await s('fin');console.log(n,await p.textContent('.som'));await p.evaluate(()=>document.querySelector('#table-c').scrollTo(0,9e3));await s('fin-bas');
console.log(n,'total livre visible ?',/total livr/i.test(await p.evaluate(()=>document.body.innerText)));
await p.click('[data-paye]');await p.waitForURL(/checkout|cart|challenge/,{timeout:25000}).catch(()=>{});await p.waitForTimeout(3500);console.log(n,'arrive',p.url().slice(0,70),(await p.evaluate(()=>document.body.innerText)).match(/51,00|chorizo|Bellota|Arbequina/gi));await s('paiement');
if(!m||1){await go('/cart');await s('panier',true);await go('/collections/charcuterie');await s('charcuterie',true);await go('/collections/epaules');await s('epaules',true)}
await b.close();process.exit()})()
