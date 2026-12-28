const {chromium}=require('playwright');const fs=require('fs');
const S=__dirname+'/';const A=S+'deck/assets/';
const font=fs.readFileSync(S+'font/InterTight-300.ttf').toString('base64');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1,viewport:{width:2200,height:600}});
await p.setContent(`<html><body style="margin:0;background:transparent"><div id=w style="display:inline-block;padding:20px">${fs.readFileSync(S+'vauriva.svg','utf8').replace('<svg ','<svg style="height:300px;width:auto;display:block" ')}</div></body></html>`);
await p.locator('#w').screenshot({path:A+'logo_vauriva.png',omitBackground:true});
const e=fs.readFileSync(S+'e_only.svg','utf8').replace('<svg ','<svg style="height:300px;width:auto;display:block;margin-left:36px" ');
await p.setContent(`<html><head><style>@font-face{font-family:T;src:url(data:font/ttf;base64,${font})}</style></head><body style="margin:0;background:transparent">
<div id=w style="display:inline-flex;flex-direction:column;align-items:flex-start;padding:20px;color:#1E1712">
<div style="font-family:T;font-weight:300;font-size:92px;letter-spacing:.62em;line-height:1;margin-bottom:26px">STUDIO</div>
<div style="display:flex;align-items:flex-end"><span style="font-family:T;font-weight:300;font-size:412px;letter-spacing:.06em;line-height:.73;display:block">GALB</span>${e}</div></div></body></html>`);
await p.waitForTimeout(400);await p.locator('#w').screenshot({path:A+'logo_studiogalbe.png',omitBackground:true});
await b.close();})();
