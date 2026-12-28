const {chromium}=require('playwright');
const A=__dirname+'/deck/assets/';const OUT=process.argv[2]||A;
const AQ='#5FB8BC',CH='#1E1712';
const teaser=`<svg viewBox="0 0 100 100" style="height:250px;width:250px;display:block" fill="none" stroke-linecap="round" stroke-linejoin="round">
 <path d="M31 40 L47 82 L84 30" stroke="${AQ}" stroke-width="9"/>
 <path d="M35 50 L60 18" stroke="${AQ}" stroke-width="5.5"/>
 <circle cx="26" cy="25" r="8.5" fill="${AQ}"/></svg>`;
const galbe=`<svg viewBox="0 0 100 100" style="height:200px;width:200px;display:block" fill="none" stroke="${CH}" stroke-linecap="round">
 <circle cx="50" cy="50" r="47" stroke-width="1.6"/>
 <path d="M36 16 C 47 38, 47 62, 34 86" stroke-width="2.4"/>
 <path d="M64 16 C 53 38, 53 62, 66 86" stroke-width="2.4"/></svg>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1,viewport:{width:2400,height:1200}});
await p.setContent(`<html><body style="margin:0;background:transparent"><div id=w style="display:inline-flex;align-items:flex-end;gap:34px;padding:20px 30px">
${teaser}<span style="font-family:'Inter Display';font-weight:500;font-size:230px;letter-spacing:-0.03em;color:${CH};line-height:1;margin-bottom:6px">vauriva</span></div></body></html>`);
await p.waitForTimeout(300);await p.locator('#w').screenshot({path:OUT+'logo_vauriva.png',omitBackground:true});
await p.setContent(`<html><body style="margin:0;background:transparent"><div id=w style="display:inline-flex;flex-direction:column;align-items:center;padding:20px 40px;color:${CH}">
${galbe}<div style="font-family:Caladea;font-size:118px;letter-spacing:.34em;margin-right:-.34em;line-height:1;margin-top:40px">GALBE</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:22px"><span style="width:90px;height:2px;background:${CH}"></span><span style="font-family:Inter;font-weight:500;font-size:34px;letter-spacing:.5em;margin-right:-.5em">STUDIO</span><span style="width:90px;height:2px;background:${CH}"></span></div></div></body></html>`);
await p.waitForTimeout(300);await p.locator('#w').screenshot({path:OUT+'logo_studiogalbe.png',omitBackground:true});
await b.close();})();
