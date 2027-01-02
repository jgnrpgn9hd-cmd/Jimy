// Nouveau site : menu, panier, accueil, fiche produit, fenetre des offres.
{
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)], R = document.documentElement;
const calme = matchMedia("(prefers-reduced-motion:reduce)").matches, lim = x => Math.max(0, Math.min(1, x));
// pas de « % » ni de « ? » seul en debut de ligne
$$("h1,h2,h3").forEach(h => h.childNodes.forEach(n => { if (n.nodeType === 3) n.data = n.data.replace(/ ([%?!:])/g, "\u00a0$1"); }));
// menu du telephone
const tete = $(".nt"), bm = $(".nt-b");
const menu = o => { tete.classList.toggle("o", o); bm.setAttribute("aria-expanded", o); bm.textContent = o ? "Fermer" : "Menu"; };
if (bm) bm.onclick = () => menu(!tete.classList.contains("o"));
document.addEventListener("click", e => { if (tete && tete.classList.contains("o") && (!e.target.closest(".nt") || e.target.closest(".nt nav a"))) menu(false); });
// en-tete claire sur la photo, barre d'achat du haut
const accueil = document.body.classList.contains("acc"), ac = $(".ac"), colh = $(".col-h");
const entete = () => { const une = accueil && $(".une-h"); if (accueil) R.classList.toggle("nuit", !!une && scrollY < une.offsetHeight - 90); if (ac && colh) colh.classList.toggle("on", ac.getBoundingClientRect().bottom < 80); };
addEventListener("scroll", entete, { passive: true }); entete();

// ---- panier ----
const T = $("#tiroir");
let avant = null;
const ouvre = o => { if (!T) return; if (o) { avant = document.activeElement; menu(false); } R.classList.toggle("pa", o); if (o) T.focus({ preventScroll: true }); else if (avant) { avant.focus({ preventScroll: true }); avant = null; } };
const pose = html => { const d = new DOMParser().parseFromString(html, "text/html").querySelector("#tiroir"); if (!d) return; const y = (T.querySelector(".pn-d") || {}).scrollTop || 0; T.innerHTML = d.innerHTML; const z = T.querySelector(".pn-d"); if (z) z.scrollTop = y; const p = $("#panier-page"); if (p) p.innerHTML = d.innerHTML; };
const compte = async () => { const c = await (await fetch("/cart.js", { headers: { Accept: "application/json" } })).json(); $("#compte").textContent = c.item_count; };
const erreur = (ou, t) => { const e = ou && ou.querySelector(".n-err"); if (e) e.textContent = t; };
document.addEventListener("submit", async e => {
  const f = e.target; if (!/\/cart\/add/.test(f.action) || !T) return;
  e.preventDefault(); const b = e.submitter, d = new FormData(f); d.delete("forme"); d.append("sections", "tiroir"); d.append("sections_url", "/");
  if (b) b.disabled = true; erreur(f, "");
  try {
    const r = await fetch("/cart/add.js", { method: "POST", headers: { Accept: "application/json" }, body: d }), j = await r.json();
    if (!r.ok) { const m = typeof j.description === "string" ? j.description : "Ce produit n’est plus disponible."; erreur(f, m); if (T.contains(f)) erreur(T, m); return; }
    pose(j.sections.tiroir); await compte(); if (!$("#panier-page")) ouvre(true);
  } catch { f.submit(); } finally { if (b) b.disabled = false; }
});
document.addEventListener("click", async e => {
  if (e.target.closest("[data-ferme]")) return ouvre(false);
  if (e.ctrlKey || e.metaKey || e.shiftKey) return;
  if (e.target.closest("[data-panier]") && T && !$("#panier-page")) { e.preventDefault(); return ouvre(true); }
  const a = e.target.closest("[data-ligne]"); if (!a) return;
  e.preventDefault(); const zone = a.closest(".pn"); if (zone.dataset.occupe) return; zone.dataset.occupe = 1;
  try {
    const r = await fetch("/cart/change.js", { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify({ line: +a.dataset.ligne, quantity: +a.dataset.q, sections: "tiroir", sections_url: "/" }) }), j = await r.json();
    if (!r.ok) { erreur(zone, typeof j.description === "string" ? j.description : "Impossible de changer la quantité."); return; }
    pose(j.sections.tiroir); $("#compte").textContent = j.item_count; if (R.classList.contains("pa")) T.focus({ preventScroll: true });
  } catch { location.href = a.href; } finally { delete zone.dataset.occupe; }
});
addEventListener("keydown", e => {
  if (e.key === "Escape") { ouvre(false); if (tete) menu(false); }
  if (e.key === "Tab" && R.classList.contains("pa")) { const l = [...T.querySelectorAll("a[href],button:not([disabled])")], i = l.indexOf(document.activeElement); if (e.shiftKey ? i <= 0 : i === l.length - 1) { e.preventDefault(); l[e.shiftKey ? l.length - 1 : 0].focus(); } }
});
addEventListener("pageshow", async e => { if (!e.persisted || !T) return; try { pose(await (await fetch("/?section_id=tiroir")).text()); await compte(); } catch {} });

// ---- fiche produit ----
const F = $("#achat");
if (F) F.addEventListener("change", e => {
  if (e.target.name === "forme") { const g = F.querySelector(e.target.value === "s" ? ".gs" : ".ge"), r = g && g.querySelector("input"); if (r) r.checked = true; }
  const v = F.querySelector("[name=id]:checked"); if (!v) return;
  $$("[data-px]").forEach(x => x.textContent = v.dataset.prix); const u = $("[data-pu]"); if (u) u.textContent = v.dataset.u; const fo = $("small[data-fo]"); if (fo) fo.textContent = v.dataset.fo; erreur(F, "");
  const l = new URL(location); l.searchParams.set("variant", v.value); history.replaceState(history.state, "", l);
});

// ---- petites choses des autres pages ----
{ const p = new URLSearchParams(location.search).get("produit"), m = $('textarea[name="contact[body]"]'); if (p && m && !m.value) m.value = "Bonjour, je voudrais le poids et le prix de : " + p.slice(0, 120) + "."; }
document.addEventListener("change", e => { if (e.target.name === "contact[Olives]") e.target.closest(".olives").querySelectorAll("label").forEach((l, i) => l.classList.toggle("on", i < +e.target.value)); });
{ const b = $("#cookies"), voir = () => { if (b && window.privacyBanner) b.hidden = false; }; addEventListener("load", () => { voir(); setTimeout(voir, 2500); }); if (b) b.addEventListener("click", () => window.privacyBanner.showPreferences()); }
{ // fenetre des offres : une seule fois, jamais pendant un achat
  const f = $("#fenetre"), J = 864e5, lire = (s, k) => { try { return s.getItem(k); } catch { return null; } }, ecrire = (s, k, v) => { try { s.setItem(k, v); } catch {} };
  if (f) {
    const attente = +f.dataset.attente * 1000, formu = f.querySelector("form"), tel = f.querySelector("#fenetre-tel"), plusTard = n => ecrire(localStorage, "lj-offres", Date.now() + n * J);
    if (!lire(sessionStorage, "lj-arrivee")) ecrire(sessionStorage, "lj-arrivee", Date.now());
    const occupe = () => { const c = $("#shopify-pc__banner"), a = document.activeElement; return document.hidden || R.classList.contains("table-o") || $(".nt.o") || (c && c.getBoundingClientRect().height > 0) || (a && a.matches("input:not([type=radio]),textarea,select")); };
    const achete = () => /cart|apero/.test(location.pathname) || +$("#compte").textContent > 0;
    const ouvrir = () => { if (achete()) return; if (occupe()) return setTimeout(ouvrir, 2000); f.showModal(); };
    if (lire(sessionStorage, "lj-envoi")) { try { sessionStorage.removeItem("lj-envoi"); } catch {} if (/contact_posted=true/.test(location.search) || f.querySelector(".errors")) f.showModal(); }
    else if (!(+lire(localStorage, "lj-offres") > Date.now())) setTimeout(ouvrir, Math.max(1500, attente - (Date.now() - (+lire(sessionStorage, "lj-arrivee") || Date.now()))));
    f.addEventListener("close", () => { if (!(+lire(localStorage, "lj-offres") > Date.now())) plusTard(30); });
    f.addEventListener("click", e => { if (e.target === f || e.target.closest(".ferme,.non")) { plusTard(30); f.close(); } });
    if (formu && tel) formu.addEventListener("submit", () => {
      const n = tel.value.replace(/[^+\d]/g, "").replace(/^00/, "+").replace(/^0/, "+33");
      tel.value = n; const c = formu.querySelector('[name="contact[body]"]'); c.value = "Numéro : " + n + ". Accord donné le " + new Date().toLocaleString("fr-FR") + " : « " + c.value + " »";
      ecrire(sessionStorage, "lj-envoi", 1); plusTard(365); f.close();
    });
  }
}
}
// telephone : le rayon ouvert est visible dans la barre
{ const n = document.querySelector(".ong"), a = n && n.querySelector("[aria-current]"); if (a) n.scrollLeft = a.offsetLeft - (n.clientWidth - a.offsetWidth) / 2; }
// accueil : phrase qui s'allume, photos qui avancent, rangee a faire glisser
{ const sec = [...document.querySelectorAll("[data-mots]")], pl = [...document.querySelectorAll(".pl")], doux = matchMedia("(prefers-reduced-motion:reduce)").matches;
const zs = [...document.querySelectorAll("[data-z]")];
if (!doux && (sec.length || pl.length || zs.length)) {
  const mots = sec.map(s => { const p = s.querySelector("p"), t = p.textContent.trim(); p.setAttribute("aria-label", t); p.setAttribute("role", "text"); p.innerHTML = ""; s.classList.add("v"); return t.split(/\s+/).map(m => { const e = document.createElement("span"); e.setAttribute("aria-hidden", "true"); e.textContent = m; p.append(e, " "); return e; }); });
  let prevu = false;
  const pas = () => { prevu = false; const h = innerHeight;
    sec.forEach((s, i) => { const r = s.getBoundingClientRect(), a = (h * .35 - r.top) / (r.height - h * .8) * mots[i].length; if (r.top < h && r.bottom > 0) mots[i].forEach((m, k) => m.style.opacity = Math.max(.16, Math.min(1, a - k))); });
    zs.forEach(s => { const r = s.getBoundingClientRect(); s.style.setProperty("--p", Math.max(0, Math.min(1, (h - r.top) / h)).toFixed(3)); });
    pl.forEach(s => { const q = s.parentElement.getBoundingClientRect().top + [...s.parentElement.children].indexOf(s) * (s.offsetHeight + 10) - parseFloat(getComputedStyle(s).top); s.style.setProperty("--p", Math.max(0, Math.min(1, 1 - q / h)).toFixed(3)); s.style.setProperty("--q", Math.max(0, Math.min(1, -q / h)).toFixed(3)); }); };
  addEventListener("scroll", () => { if (!prevu) { prevu = true; requestAnimationFrame(pas); } }, { passive: true }); addEventListener("resize", pas); pas();
}
const l = document.querySelector(".pr-l"), bs = [...document.querySelectorAll("[data-glisse]")];
if (l) { const voir = () => { bs[0].disabled = l.scrollLeft < 8; bs[1].disabled = l.scrollLeft > l.scrollWidth - l.clientWidth - 8; };
  bs.forEach(b => b.onclick = () => l.scrollBy({ left: b.dataset.glisse * (l.children[1].offsetLeft - l.children[0].offsetLeft), behavior: doux ? "auto" : "smooth" })); l.addEventListener("scroll", voir, { passive: true }); addEventListener("resize", voir); voir(); } }
// page livraison : le prix aligne a droite. Et jamais un "?" seul a la ligne
document.querySelectorAll(".cot-livraison .texte li").forEach(l=>{const m=l.textContent.match(/^(.*?)\s*:\s*([\d,]+\s*€)\s*$/);if(m){l.className="pxl";l.textContent=m[1];const b=document.createElement("b");b.textContent=m[2].replace(/\s/g,"\u00a0");l.append(b)}});
document.querySelectorAll(".npi a").forEach(a=>{if(/ \?$/.test(a.textContent)&&!a.children.length)a.textContent=a.textContent.replace(/ \?$/,"\u00a0?")});
// accueil : un geste, meme leger, passe a la page suivante (le css .ouv arrete deja chaque page a sa place)
{const P=[...document.querySelectorAll(".ouv,.pls .pl,.fin")];
if(document.querySelector(".pls .pl")){const ras=document.querySelector("#quel-jambon,.ras"),pied=document.querySelector(".npi"),mq=matchMedia("(min-height:541px)"),calme=matchMedia("(prefers-reduced-motion:reduce)");
const haut=e=>e===P[0]?0:Math.round(e.getBoundingClientRect().top+scrollY-parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop)),arrets=()=>{const a=P.map(haut);const bas=document.documentElement.scrollHeight-innerHeight;if(ras&&haut(ras)<bas-40)a.push(haut(ras));if(pied)a.push(bas);return a};
const libre=()=>!mq.matches||document.querySelector("dialog[open]")||getComputedStyle(document.documentElement).overflowY==="hidden";
// de : position au debut du geste. Renvoie l'arret voulu, ou rien si on est plus bas que les grandes pages
const cible=(de,s)=>{const a=arrets(),y=s>0?a.find(y=>y>de+8):a.filter(y=>y<de-8).pop();const d=a[P.length-1];return y==null||(de>d+8&&(s>0||y<d||de>(a[P.length]||0)+8))?null:y};
const va=y=>scrollTo({top:y,behavior:calme.matches?"auto":"smooth"});
// les arrets ne valent que sur les grandes photos ; plus bas, on defile librement
const regle=()=>document.documentElement.classList.toggle("page-a-page",scrollY<=haut(P[P.length-1])+8);addEventListener("scroll",regle,{passive:true});addEventListener("resize",regle);regle();
let verrou=0,der=0,force=0,servi=false;
addEventListener("wheel",e=>{if(e.ctrlKey||libre()||Math.abs(e.deltaY)<Math.abs(e.deltaX)||e.target.closest("dialog,.pn"))return;const t=e.timeStamp,d=Math.abs(e.deltaY),y=cible(scrollY,Math.sign(e.deltaY)),suite=t-der<90&&d<=force+12;der=t;force=d;
if(t<verrou){e.preventDefault();return}if(y==null)return;e.preventDefault();if(!suite)servi=false;if(servi||d<4)return;servi=true;verrou=t+750;pousse(y)},{passive:false});
let y0=0,d0=0,un=false,t0=0,fin=0;const R=document.documentElement;
// petit geste lent : le telephone reviendrait en arriere, on pousse nous-memes. Geste vif : le telephone le fait tout seul, on verifie juste apres
const pousse=y=>{clearTimeout(fin);R.style.scrollSnapType="none";va(y);fin=setTimeout(()=>{R.style.scrollSnapType=""},800)};
addEventListener("touchstart",e=>{clearTimeout(fin);R.style.scrollSnapType="";t0=e.timeStamp;un=e.touches.length===1&&!libre()&&!e.target.closest("dialog,.pn");y0=e.touches[0].clientY;d0=scrollY},{passive:true});
addEventListener("touchend",e=>{if(!un||e.touches.length||libre())return;un=false;const d=y0-e.changedTouches[0].clientY;if(Math.abs(d)<36||Math.abs(scrollY-d0)<4)return;const y=cible(d0,Math.sign(d));if(y==null)return;if(Math.abs(d)/(e.timeStamp-t0)<.5)pousse(y);else{clearTimeout(fin);fin=setTimeout(()=>{if(Math.abs(scrollY-d0)<8)pousse(y)},650)}},{passive:true})}}
