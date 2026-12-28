const {chromium}=require('playwright');
const A=__dirname+'/deck/assets/';
const ring=`<svg viewBox="0 0 120 120" style="height:230px;width:230px;display:block">
 <circle cx="60" cy="60" r="40" fill="none" stroke="#5FB8BC" stroke-width="9"/>
 <rect x="6" y="48" width="16" height="24" rx="8" fill="#5FB8BC"/><rect x="98" y="48" width="16" height="24" rx="8" fill="#5FB8BC"/></svg>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1,viewport:{width:2400,height:800}});
await p.setContent(`<html><body style="margin:0;background:transparent"><div id=w style="display:inline-flex;align-items:center;gap:44px;padding:20px 30px">
${ring}<span style="font-family:Inter;font-weight:600;font-size:250px;letter-spacing:-0.035em;color:#1E1712;line-height:1;padding-bottom:28px">vauriva</span></div></body></html>`);
await p.waitForTimeout(300);await p.locator('#w').screenshot({path:A+'logo_vauriva.png',omitBackground:true});
await p.setContent(`<html><body style="margin:0;background:transparent"><div id=w style="display:inline-flex;align-items:center;gap:56px;padding:20px 30px;color:#1E1712">
<div style="width:290px;height:290px;border:5px solid #1E1712;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:Caladea;font-size:150px;letter-spacing:-0.02em;line-height:1"><span style="margin-top:12px">S<i>G</i></span></div>
<div><div style="font-family:Caladea;font-size:170px;line-height:1">Studio <i>Galbe</i></div>
<div style="font-family:Inter;font-weight:500;font-size:44px;letter-spacing:.42em;margin-top:26px;color:#4C4540">PILATES À LA MAISON</div></div></div></body></html>`);
await p.waitForTimeout(300);await p.locator('#w').screenshot({path:A+'logo_studiogalbe.png',omitBackground:true});
await b.close();})();
