// La table : trois choix, puis la table complete. Les donnees viennent de sections/n-table.liquid. Jamais de total avec livraison : le prix des produits, et la livraison en petit.
{const D=document.getElementById("table"),X=document.getElementById("table-d");
if(D&&X&&D.showModal){
const DATA=JSON.parse(X.textContent),E=DATA.etapes.filter(e=>e.choix.length),PORT=DATA.port.split(",").map(p=>p.split(":").map(Number)),C=D.querySelector("#table-c"),B=D.querySelector("#table-b"),R=document.documentElement;
const sou=c=>(c/100).toFixed(2).replace(".",",")+"\u00a0€",nu=t=>t.replace(/\*/g,"").replace(/ %/g,"\u00a0%"),lit=k=>{try{return JSON.parse(sessionStorage.getItem(k))||{}}catch{return{}}},ecr=(k,v)=>{try{sessionStorage.setItem(k,JSON.stringify(v))}catch{}};
let S=lit("table"),pas=0,neuf="",att=0;const garde=()=>ecr("table",S);
for(const k in S){const e=E.find(e=>e.k===k);if(!e||!e.choix.some(c=>c.id===S[k].id))delete S[k]}
const choix=k=>S[k]&&E.find(e=>e.k===k).choix.find(c=>c.id===S[k].id),prix=g=>g?PORT.find(p=>g<=p[0])[1]:0;
const calc=()=>{let s=0,a=0,h=0;for(const e of E){const c=choix(e.k);if(!c)continue;const q=S[e.k].q;s+=c.p*q;c.huile?h+=c.g*q:a+=c.g*q}return{s,a,h,l:prix(a)+prix(h),n:(a>0)+(h>0)}};
const photo=e=>(choix(e.k)||{}).img||e.photo,mini=e=>(choix(e.k)||{}).mini||e.mini;
const bas=()=>{const c=calc(),der=pas===E.length-1,ok=!!choix(E[pas].k);
B.innerHTML=`<div>${E.map((e,i)=>`<button type="button" class="s${neuf===e.k?" v":""}" data-va="${i}" aria-label="${e.nom}"${i===pas?' aria-current="step"':""}>${choix(e.k)?`<img src="${mini(e)}" alt="">`:i+1}</button>`).join("")}<span class="tt" aria-live="polite">${c.s?`<b>${sou(c.s)}</b><small>hors livraison</small>`:""}</span>${ok||(der&&c.s)?`<button type="button" class="nbt" data-suite>${der?"Ma commande":"Continuer"}</button>`:""}</div>`;neuf=""};
const etape=()=>{const e=E[pas],c=choix(e.k),ims=[...new Set([e.photo,...e.choix.map(x=>x.img).filter(Boolean)])],av=e.choix.some(x=>x.img);
C.innerHTML=`<section class="et${av?" avec":""}"><div class="g">${ims.map(f=>`<img src="${f}" data-f="${f}" alt=""${f===photo(e)?' class="on"':""}>`).join("")}</div><div class="d"><small>${pas+1} sur ${E.length}</small><h2 tabindex="-1">${e.titre} <i>${e.suite}</i></h2><p>${e.texte}</p><div class="chx">${e.choix.map(x=>`<button type="button" data-id="${x.id}" aria-pressed="${!!c&&c.id===x.id}">${av?`<img src="${x.mini||e.mini}" alt="">`:""}<span>${x.conseil?"<em>Notre conseil</em>":""}<h3>${x.n.replace(/ %/g,"\u00a0%")}</h3><p>${x.t}</p></span><span class="p">${sou(x.p)}<small>${x.u}</small></span></button>`).join("")}</div>${e.note?`<p class="no">* ${e.note}</p>`:""}<div class="deux"><button type="button" class="l" data-sans>${e.sans}</button>${e.tout&&e.url?`<a class="l" href="${e.url}">${e.tout}</a>`:""}</div></div></section>`;bas()};
const fin=anime=>{const c=calc(),L=E.filter(e=>choix(e.k));if(!L.length)return va(0);
B.innerHTML=`<div><span class="tt gch" aria-live="polite"><b>${sou(c.s)}</b><small>hors livraison</small></span><button type="button" class="nbt" data-paye>Commander</button></div>`;
const j=choix("jambon"),pl=c.a?PORT.find(p=>c.a<=p[0])[0]:0,place=j?Math.floor((pl-c.a)/j.g):0,vide=E.findIndex(e=>!choix(e.k));
C.innerHTML=`<section class="tfi"><h2 tabindex="-1">La table est mise.</h2><div class="pag"><p class="n-err" role="alert"></p>${L.map(e=>{const x=choix(e.k),q=S[e.k].q,n=nu(x.n);return`<div class="tli"><img src="${mini(e)}" alt=""><div><b>${n}</b><small>${x.d}</small></div><div class="qt"><button type="button" data-m="${e.k}" aria-label="Un de moins : ${n}">−</button><span>${q}</span><button type="button" data-p="${e.k}" aria-label="Un de plus : ${n}">+</button></div><b>${sou(x.p*q)}</b></div>`}).join("")}
${place>0&&place<10?`<div class="tco"><span>Il reste de la place : <b>${place} sachet${place>1?"s":""} de plus</b>, sans payer plus de livraison.</span><button type="button" class="nbt" data-p="jambon">Ajouter un sachet</button></div>`:vide>=0?`<div class="tco"><span>${E[vide].k==="huile"?"Et un filet d’huile dessus ?":"Il manque quelque chose à table ?"}</span><button type="button" class="nbt" data-va="${vide}">Voir ${E[vide].nom.replace(/^L/,"l")}</button></div>`:""}
<div class="som"><div class="to"><span>Vos produits</span><span>${sou(c.s)}</span></div><p>Livraison en plus : ${sou(c.l)}${c.n>1?", en deux colis, car l’huile ne part pas du même endroit":""}. ${DATA.fetes?"Commandes préparées à partir du <b>lundi 4 janvier</b>. ":""}En France, hors Corse.</p></div><ul class="okk"><li>Paiement sécurisé, sans créer de compte</li><li>Colis suivi jusque chez vous</li><li>Abîmé&nbsp;? On remplace ou on rembourse</li></ul></div></section>`};
const ouvre=()=>{if(!D.open)D.showModal();R.classList.add("table-o")};
const va=(i,h=true)=>{pas=i;ouvre();if(h)history.pushState({table:i},"","#"+(i<E.length?E[i].k:"table"));i<E.length?etape():fin(true);C.scrollTop=0;D.classList.remove("souris");const t=C.querySelector("h2");if(t)t.focus({preventScroll:true})};
const ferme=()=>{clearTimeout(att);R.classList.remove("table-o");if(D.open)D.close()},range=()=>{if(location.hash)history.pushState(null,"",location.pathname+location.search)};
const refais=()=>{const y=C.scrollTop;garde();fin(false);C.scrollTop=y};
// Commander : le panier de Shopify recoit ces produits. S'il contenait deja autre chose, on passe par la page panier pour tout montrer.
const paye=async b=>{b.disabled=true;const err=t=>{const e=C.querySelector(".n-err");if(e){e.textContent=t;C.scrollTop=0}b.disabled=false};
try{const la=await(await fetch("/cart.js",{headers:{Accept:"application/json"}})).json(),deja={},mis=lit("table-mis"),up={},note={};la.items.forEach(i=>deja[i.variant_id]=(deja[i.variant_id]||0)+i.quantity);
for(const id in mis)if(deja[id]===mis[id])up[id]=0;
for(const k in S){const{id,q}=S[k];up[id]=deja[id]&&deja[id]!==mis[id]?Math.max(deja[id],q):q;note[id]=up[id]}
const r=await fetch("/cart/update.js",{method:"POST",headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify({updates:up})}),j=await r.json();
if(!r.ok)return err(typeof j.description==="string"?j.description:"Un de ces produits n’est plus disponible.");
ecr("table-mis",note);const n=document.getElementById("compte");if(n)n.textContent=j.item_count;
const pareil=Object.keys(note).every(id=>j.items.some(i=>String(i.variant_id)===id&&i.quantity===note[id]));if(!pareil)return err("Un de ces produits n’est plus disponible dans cette quantité.");
location.href=j.total_price===calc().s?"/checkout":DATA.panier}catch{err("La connexion a coupé. Touchez « Commander » pour réessayer.")}};
document.addEventListener("click",ev=>{const t=q=>ev.target.closest(q);let b;
if(b=t("[data-va]")){ev.preventDefault();clearTimeout(att);return va(!D.open&&!+b.dataset.va&&calc().s?E.length:+b.dataset.va)}
if(!D.contains(ev.target))return;
if(b=t("[data-id]")){const e=E[pas],id=+b.dataset.id,av=S[e.k];S[e.k]={id,q:av&&av.id===id?av.q:1};garde();neuf=e.k;C.querySelectorAll("[data-id]").forEach(x=>x.setAttribute("aria-pressed",x===b));const f=photo(e);C.querySelectorAll(".g img").forEach(x=>x.classList.toggle("on",x.dataset.f===f));bas();clearTimeout(att);const la=pas;att=setTimeout(()=>{if(pas===la&&D.open)va(pas+1)},850);return}
clearTimeout(att);
if(t("[data-suite]"))return va(pas+1);
if(t("[data-sans]")){delete S[E[pas].k];garde();return va(pas===E.length-1&&!calc().s?0:pas+1)}
if(b=t("[data-p]")){S[b.dataset.p].q++;return refais()}
if(b=t("[data-m]")){const k=b.dataset.m;if(--S[k].q<1)delete S[k];return refais()}
if(b=t("[data-paye]"))return paye(b);
if(t("[data-retour]")){if(pas>0)va(pas-1);else{ferme();range()}return}
if(t("[data-quitte]")){ferme();range()}});
// Le survol ne s'allume que si la souris bouge vraiment : sinon la ligne sous le curseur semble deja choisie.
let sx,sy;D.addEventListener("pointermove",e=>{if(e.pointerType==="mouse"&&sx!=null&&(e.clientX!==sx||e.clientY!==sy))D.classList.add("souris");sx=e.clientX;sy=e.clientY});
D.addEventListener("cancel",e=>{e.preventDefault();ferme();range()});
addEventListener("popstate",e=>{e.state&&e.state.table!=null?va(e.state.table,false):ferme()});
addEventListener("pageshow",e=>{if(e.persisted){const b=D.querySelector("[data-paye]");if(b)b.disabled=false}});
// La commande est passee (le panier est vide) : la table repart de zero.
const vieux=()=>{if(Object.keys(lit("table-mis")).length)fetch("/cart.js",{headers:{Accept:"application/json"}}).then(r=>r.json()).then(j=>{if(!j.item_count){for(const k in S)delete S[k];garde();ecr("table-mis",{});if(D.open)va(0,false)}}).catch(()=>{})};vieux();
const depart=location.hash.slice(1),i=depart==="table"?E.length:E.findIndex(e=>e.k===depart);if(depart&&i>=0){history.replaceState({table:i},"");va(i,false)}
}}
