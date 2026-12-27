// node parle.js <tl.json> <dossier-images> [t1,t2,... apercu] : reel « voix + gros mots », une image par 1/30 s
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,TL,O,AP]=process.argv,tl=JSON.parse(fs.readFileSync(TL)),R=path.resolve(__dirname,'../../..'),A=R+'/shopify/theme-range/assets',S='/tmp/claude-0/s/235209592962/scratchpad/';
const b64=(f,m)=>`data:${m};base64,${fs.readFileSync(f).toString('base64')}`,N=R+'/instagram/photos-nettes/';
const css=fs.readFileSync(A+'/polices.css','utf8'),I={lame:S+'reel/lame.png',planche:N+'09-planche.jpg',chorizo:N+'06-chorizo.jpg',olivier:N+'2-olivier.jpg',huile:S+'reel/v2fond.png'};
const w=(k,x,c='')=>`<b class="w ${c}" data-t="${tl.m[k]}">${x}</b>`,ph=(n,o='')=>`<div class=ph style="background-image:url(${b64(I[n],I[n].endsWith('png')?'image/png':'image/jpeg')});${o}"></div>`;
const volet=(k,c,mot)=>`<div class="vo ha" data-v="${tl.m[k]}" style="background:${c}"></div><div class="vo ba" data-v="${tl.m[k]}" style="background:${c}"></div><h1 class="geant" style="top:800px">${w(k,mot)}</h1>`;
const L=b64(A+'/logo-clair.svg','image/svg+xml');
const sc={
amis:`${ph('planche','background-position:55% 50%')}<div class=om></div><h1 style="top:330px;font-size:150px">${w('vos','Vos')} ${w('amis','amis')}<br>${w('arrivent','arrivent')}</h1>`,
cinq:`<div class="fd bq"></div><h1 style="top:420px;font-size:900px;line-height:.9">${w('cinq','5')}</h1><h1 style="top:1290px;font-size:190px">${w('minutes','minutes.')}</h1>`,
ecoute:`<div class="fd cr"></div><h1 class=br style="top:640px;font-size:120px">${w('alors','Alors,')}</h1><h1 class="br" style="top:780px;font-size:176px;line-height:1.02">${w('ecoutez','écoutez-')}<br>${w('moi','moi')} ${w('bien','bien.','bqt')}</h1>`,
jambon:`<div class="fd br2"></div>${ph('lame','')}<h1 style="top:330px;font-size:120px">${w('le1','Le')}</h1><h1 style="top:450px;font-size:208px">${w('jambon','jambon ?')}</h1>${volet('planquez1','#8F2B1B','<small>Vous le</small><br>planquez.')}`,
chorizo:`${ph('chorizo','background-position:62% 50%')}<div class=om></div><h1 style="top:270px;font-size:120px">${w('le2','Le')}</h1><h1 style="top:390px;font-size:208px">${w('chorizo','chorizo ?')}</h1>${volet('planquez2','#2A1812','<small>Vous le</small><br>planquez.')}`,
huile:`${ph('huile','')}<h1 class=br style="top:250px;font-size:200px">${w('huile','L’huile')}</h1><h1 class=br style="top:455px;font-size:130px">${w('olive','d’olive ?')}</h1>${volet('planquee','#8F2B1B','Elle aussi.')}`,
chips:`<div class="fd cr"></div><h1 class=br style="top:760px;font-size:150px">${w('et','Et')} ${w('vous','vous')}<br>${w('sortez','sortez…')}</h1><p class=br style="top:1130px;font-size:64px">${w('chips','les chips.')}</p>`,
anda:`${ph('olivier','background-position:45% 50%')}<div class=om></div><h1 style="top:330px;font-size:120px">${w('ca','Ça')} ${w('vient','vient')}</h1><h1 style="top:470px;font-size:128px">${w('andalousie','d’Andalousie,')}</h1>`,
partage:`<div class="fd bq"></div><h1 style="top:560px;font-size:130px">${w('etca','et ça')} ${w('ne','ne se')}</h1><h1 style="top:720px;font-size:206px">${w('partage','partage')}</h1><h1 style="top:930px;font-size:380px">${w('pas','pas.')}</h1>`,
logo:`<div class="fd br2"></div><img class=w data-t="${tl.m.logo}" style="position:absolute;left:140px;width:800px;top:800px" src="${L}"><p style="top:1010px;font-size:52px">${w('sous','Jambon, charcuterie, huile d’olive')}</p><h1 style="top:1110px;font-size:62px">${w('site','losjimenez.com')}</h1>`};
const html=`<style>${css}*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#2A1812;color:#F2E6CF;text-align:center}
.s{position:absolute;inset:0;visibility:hidden;overflow:hidden}.ph,.fd,.om{position:absolute;inset:0}.ph{background-size:cover;background-position:center}.om{background:linear-gradient(rgba(12,7,5,.78),rgba(12,7,5,.5) 32%,transparent 52%)}
h1,p{position:absolute;left:0;right:0;font-family:Caprasimo;font-weight:400;line-height:1.05}p{font-family:Alegreya}.geant{font-size:196px}
.geant small{font-size:110px}.w{display:inline-block;font-weight:inherit;visibility:hidden}.bq{background:#8F2B1B}.cr{background:#F2E6CF}.br2{background:#2B1A13}.br{color:#2A1812}.bqt{color:#8F2B1B}.vo{position:absolute;left:0;right:0;height:961px}.ha{top:0}.ba{bottom:0}</style>`+Object.keys(sc).map(k=>`<div class=s id=${k}>${sc[k]}</div>`).join('');
const seek=(t,Sx)=>{const e=x=>1-Math.pow(1-Math.max(0,Math.min(1,x)),3);let c=Sx[0];for(const s of Sx)if(t>=s[1]-1e-6)c=s;
for(const d of document.querySelectorAll('.s'))d.style.visibility=d.id==c[0]?'visible':'hidden';const D=document.getElementById(c[0]);
for(const x of D.querySelectorAll('.w')){const u=t-x.dataset.t;x.style.visibility=u>=-1e-6?'visible':'hidden';const p=e(u/.2);x.style.transform=`translateY(${(1-p)*46}px) scale(${1.16-.16*p})`;x.style.opacity=.35+.65*Math.min(1,Math.max(0,u)/.07)}
const u=t-c[1];for(const x of D.querySelectorAll('.ph'))x.style.transform=`scale(${1.02+.035*u/1.5+.05*Math.exp(-u*14)})`;
for(const x of D.querySelectorAll('.vo')){const p=Math.pow(Math.max(0,Math.min(1,(t-x.dataset.v+.1)/.12)),2);x.style.transform=`translateY(${(x.classList.contains('ha')?-1:1)*(1-p)*100}%)`}
const v=D.querySelector('.vo');if(v){const k=t-v.dataset.v-.02;D.style.transform=k>0&&k<.25?`translateY(${Math.sin(k*70)*14*Math.exp(-k*16)}px)`:''}};
(async()=>{const b=await chromium.launch(),n=Math.round(tl.fin*30),fr=AP?AP.split(',').map(Number):[...Array(n).keys()].map(i=>i/30);
await Promise.all([0,1,2,3].map(async q=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(let i=q;i<fr.length;i+=4){await p.evaluate(`(${seek})(${fr[i]},${JSON.stringify(tl.s)})`);await p.screenshot({path:`${O}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:96})}}));await b.close()})()
