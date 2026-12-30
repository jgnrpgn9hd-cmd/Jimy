// Apercu du style v3 sur les pages du brouillon, sans rien enregistrer dans Shopify : node apercu.js <d|m> <dossier>
const {chromium}=require('playwright'),fs=require('fs');const [,,n,O]=process.argv,B='https://losjimenez.com',Q='?preview_theme_id=214949069145';
const D=f=>'data:image/jpeg;base64,'+fs.readFileSync(__dirname+'/img/'+f+'.jpg').toString('base64'),IM={j:D('famille-jambon'),c:D('famille-charcuterie'),h:D('famille-huile'),z:D('chorizo'),e:D('rayon-epaules')};
const css=fs.readFileSync(__dirname+'/base-ajout.css','utf8')+fs.readFileSync(__dirname+'/neuf-ajout.css','utf8');
(async()=>{const b=await chromium.launch(),m=n=='m',p=await b.newPage({viewport:m?{width:390,height:844}:{width:1440,height:900},userAgent:m?'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile Safari/604.1':undefined});
setTimeout(()=>{console.log('trop long');process.exit(1)},80000);
await p.emulateMedia({reducedMotion:'reduce'});
await p.addInitScript(()=>{try{localStorage.setItem('lj-offres',Date.now()+9e9)}catch{}});
const P=[['accueil','/'],['rayon','/collections/charcuterie'],['epaules','/collections/epaules'],['fiche','/products/jambon-b100'],['livraison','/pages/livraison']];
for(const [k,u] of P){{const r=await p.goto(B+u+Q);if(!r.ok())console.log(k,r.status())}p.removeAllListeners('console');p.on('console',x=>/^\d$/.test(x.text())&&console.log(k,'en liste',x.text()));await p.addStyleTag({content:css+'#shopify-pc__banner,#preview-bar-iframe,#PBarNextFrameWrapper,shopify-chat{display:none!important}'});
await p.evaluate(IM=>{const d='Commandes préparées à partir du <b>lundi 4 janvier</b>.',ras=`<section class="ras"><ul><li><b>Colis suivi</b><span>Vous recevez un numéro de suivi quand il part.</span></li><li><b>Abîmé à l’arrivée&nbsp;?</b><span>On remplace ou on rembourse.</span></li><li><b>Paiement sécurisé</b><span>Carte, PayPal ou Apple Pay, sans créer de compte.</span></li><li><b>Une question&nbsp;?</b><span>Avant ou après la commande, <a href="/pages/contact">écrivez-nous.</a></span></li></ul><ul class="ras-d"><li>${d}</li></ul></section>`;
const met=(i,u)=>{if(!i)return;const c=i.closest('picture');if(c)c.querySelectorAll('source').forEach(x=>x.remove());i.removeAttribute('srcset');i.loading='eager';i.src=u};
const S=q=>{const e=document.querySelector(q);return e&&(e.closest('.shopify-section')||e)};
if(S('.une-h')){document.querySelectorAll('.dia:not(:first-child),.pt,.traits').forEach(e=>e.remove());S('.une-h').insertAdjacentHTML('afterend',ras);S('.calme').after(S('.duo'));document.querySelectorAll('.ar').forEach(a=>a.insertAdjacentHTML('beforeend','<span class="nbt">Voir</span>'))}
document.querySelectorAll('.ar img').forEach((i,k)=>met(i,[IM.j,IM.c,IM.h][k]));
const mo=document.querySelector('.t.moitie');if(mo){met(mo.querySelector('img'),IM.z);mo.querySelector('h2').firstChild.data='Le chorizo. '}
const ep=document.querySelector('.un .im');if(ep){ep.classList.add('ph-e');ep.classList.remove('d');met(ep.querySelector('img'),IM.e)}
if(/charcuterie/.test(location.pathname)){const g=document.querySelector('.gr'),l=document.createElement('ul');l.className='ls';g.querySelectorAll('.ca').forEach(a=>{if(/\/(lomito|morcon-lomo|morcon-chorizo)$/.test(a.pathname)){a.querySelector('.im').remove();const t=a.querySelector('.ca-t');a.replaceChildren(...t.childNodes);a.className='';const li=document.createElement('li');li.append(a);l.append(li)}});console.log(l.children.length);g.after(l);g.querySelectorAll('.der').forEach(x=>x.classList.remove('der'));const ed=g.querySelector('.ed');if(ed)g.querySelectorAll('.ca')[2].after(ed)}
if(S('.ray'))S('.ray').insertAdjacentHTML('afterend',ras);
if(/livraison/.test(location.pathname))document.querySelector('main').insertAdjacentHTML('afterbegin',`<p class="avis-d">Les commandes sont préparées à partir du <b>lundi 4 janvier</b>. Les délais indiqués sur cette page reprennent à cette date.</p>`)},IM);
await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,70))}scrollTo(0,0)});await p.waitForTimeout(700);
const x=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(x>0)console.log(k,n,'deborde',x);
await p.screenshot({path:`${O}/v3-${k}-${n}.jpg`,type:'jpeg',quality:86,fullPage:!/fiche/.test(k)})}
await b.close();process.exit()})()
