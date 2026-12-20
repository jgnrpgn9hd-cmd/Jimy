const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1000}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+__dirname+'/identite.html');await p.waitForTimeout(2500);
console.log('fonts',await p.evaluate(()=>[document.fonts.check('40px "Instrument Serif"'),document.fonts.check('16px Jost')]));
const pgs=await p.$$('.pg');require('fs').mkdirSync(__dirname+'/pages',{recursive:true});
for(let i=0;i<pgs.length;i++) await pgs[i].screenshot({path:`${__dirname}/pages/${String(i+1).padStart(2,'0')}.png`});
await p.pdf({path:__dirname+'/VAURE_identite_visuelle.pdf',width:'1600px',height:'1000px',printBackground:true,margin:{top:0,bottom:0,left:0,right:0}});
console.log(pgs.length,errs);await b.close();})();
