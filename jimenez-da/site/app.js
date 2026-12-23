{
const $ = s => document.querySelector(s), vue = $("#vue"), home = $("#home");
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const eur = n => n.toFixed(2).replace(".", ",") + "\u00a0€";
const P = id => PRODUITS.find(p => p.id === id);
const note = l => l.length ? `<p class="note">* ${l.join(" · ")}</p>` : "";
const src = p => `img/${p.img}.${p.img === "jambon-papier" ? "svg" : p.fond.includes("objet") ? "webp" : "jpg"}`;

// ---------- panier ----------
let panier = [];
try { panier = JSON.parse(localStorage.getItem("panier") || "[]").filter(l => P(l.id)?.f.some(f => f.id === l.f) && l.q > 0); } catch {}
const compte = () => { $("#compte").textContent = panier.reduce((s, l) => s + l.q, 0); try { localStorage.setItem("panier", JSON.stringify(panier)); } catch {} };
let minuteur;
function ajouter(id, f, q = 1) {
  const l = panier.find(x => x.id === id && x.f === f);
  l ? l.q += q : panier.push({ id, f, q });
  compte(); goutte();
  $("#mot span").textContent = P(id).nom.replace(/\*/g, "") + " : ajouté au panier.";
  $("#mot").hidden = false; clearTimeout(minuteur); minuteur = setTimeout(() => $("#mot").hidden = true, 5000);
}
let mode = "relais";
try { const m = localStorage.getItem("livraison"); if (LIVRAISON.modes[m]) mode = m; } catch {}
function port(fixe, peser) {
  const L = LIVRAISON, reste = L.offertDes - fixe, offert = reste <= 0;
  const phrase = offert ? "La livraison est offerte." : peser ? `Livraison offerte dès ${L.offertDes}\u00a0€, pièces pesées comprises.` : `Plus que ${eur(reste)} et la livraison est offerte.`;
  const cout = offert ? 0 : L.modes[mode].p;
  return `<p class="accroche" style="margin:20px 0 0">${phrase}</p><span class="jauge" aria-hidden="true"><i style="width:${Math.min(100, fixe / L.offertDes * 100)}%"></i></span><fieldset style="margin-top:16px"><legend>La livraison</legend>${Object.entries(L.modes).map(([k, m]) => `<label class="opt"><input type="radio" name="mode" id="mode-${k}" value="${k}" ${k === mode ? "checked" : ""}><span><b>${m.n}</b><small>${m.d}</small></span><b>${offert ? "Offerte" : eur(m.p)}</b></label>`).join("")}</fieldset>${peser ? `<p>Le total complet vous est envoyé après la pesée.</p>` : `<div><span>Total</span><b id="total">${eur(fixe + cout)}</b></div>`}`;
}
// Une seule suggestion, jamais plus
function conseil() {
  const a = c => panier.some(l => P(l.id).cat === c), x = !a("huile") ? ["Il manque le filet d’huile.", "huile-coupage", "u"] : !a("jambon") && !a("epaule") ? ["De l’huile, du pain… et le jambon ?", "jambon-b100", "couteau"] : null;
  if (!x) return ""; const p = P(x[1]), f = p.f.find(y => y.id === x[2]);
  return `<div class="pan"><div><p class="accroche" style="margin:0">${x[0]}</p><p>${p.nom}, ${eur(f.p)}</p></div><button type="button" class="lien vide" data-plus="${p.id},${f.id}">L’ajouter</button></div>`;
}
function vuePanier() {
  if (!panier.length) return `<section class="sec" style="min-height:60vh"><h1>Votre panier</h1><p class="intro">Il est vide. Un bon jambon arrangerait ça.</p><a class="lien" href="#boutique">Voir la boutique</a></section>`;
  let fixe = 0, peser = 0;
  const L = panier.map((l, i) => { const p = P(l.id), f = p.f.find(x => x.id === l.f); f.p ? fixe += f.p * l.q : peser += l.q;
    return `<div class="pan"><div><h3><a href="#${p.id}">${p.nom}</a></h3><p>${f.n}${f.p ? ", " + eur(f.p) : ""}</p></div><div class="qte"><button type="button" data-q="${i},-1" aria-label="Un de moins">−</button><span>${l.q}</span><button type="button" data-q="${i},1" aria-label="Un de plus">+</button></div><button type="button" class="lien nu" style="font-size:18px" data-q="${i},0">Retirer</button><b>${f.p ? eur(f.p * l.q) : eur(f.k) + "/kg"}</b></div>`; }).join("");
  const notes = [...new Set(panier.flatMap(l => P(l.id).notes.filter(n => !n.startsWith("pimentón") && !n.startsWith("lomo :"))))];
  return `<section class="sec n"><h1 style="margin-bottom:36px">Votre panier</h1>${L}${conseil()}<div class="tot">${fixe ? `<div><span>${peser ? "Sous-total, hors pièces au kilo" : "Sous-total"}</span><b>${eur(fixe)}</b></div>` : ""}${peser ? `<div><span>Pièces à peser</span><b>${peser}</b></div><p>On pèse chaque pièce, on vous envoie le prix exact, et vous payez seulement après avoir dit oui.</p>` : ""}${port(fixe, peser)}<button type="button" class="lien gros" id="payer">Passer commande</button><p class="ok" id="suite" role="status"></p><a href="#boutique">Continuer mes achats</a></div>${note(notes)}</section>`;
}

// ---------- jeu : quel jambon etes-vous ? ----------
const JEU = [["C’est pour quand ?", ["Ce soir, à l’apéro", "Un cadeau", "Une grande tablée"]], ["Et vous aimez plutôt ?", ["Doux, tout le monde se sert", "Intense, on en parle après"]]];
const FIN = [["jambon-cebo", "jambon-b100"], ["huile-coffret", "jambon-jabugo"], ["jambon-campo", "epaule-b100"]];
const POURQUOI = [["Doux et facile. Un sachet, du pain, et l’apéro est prêt.", "Un sachet suffit. Mais prenez-en deux."], ["Trois huiles à comparer. Ça plaît même à ceux qui ont déjà tout.", "Le plus haut du comptoir. On ne l’oublie pas."], ["Prenez-le entier ou désossé, et laissez chacun se servir.", "Une épaule entière au milieu de la table, et personne ne s’en va."]];
let rep = [];
function jeu() {
  const b = $("#jeu"); if (!b) return;
  if (rep.length < 2) { const [q, r] = JEU[rep.length]; b.innerHTML = `<h2>${rep.length ? q : "Quel jambon êtes-vous ?"}</h2>${rep.length ? "" : `<p class="intro">Deux questions, et on vous dit quoi goûter. ${q}</p>`}<div class="choix">${r.map((x, i) => `<button type="button" class="lien vide" data-r="${i}">${x}</button>`).join("")}</div>`; }
  else { const p = P(FIN[rep[0]][rep[1]]); b.innerHTML = `<p class="intro" style="margin:0 0 10px">Pour vous, c’est :</p><h2>${p.nom}</h2><p class="intro">${POURQUOI[rep[0]][rep[1]]}</p><div class="choix"><a class="lien gros" href="#${p.id}">Voir ce produit</a><button type="button" class="lien nu" data-r="x">Recommencer</button></div>${note(p.notes)}`; }
  b.classList.toggle("fini", rep.length === 2);
}
// ---------- animations ----------
const calme = matchMedia("(prefers-reduced-motion: reduce)").matches;
function goutte() {
  if (calme) return;
  const r = $("#compte").getBoundingClientRect(), haut = r.top > 0, d = document.createElement("div");
  d.className = "goutte"; d.style.left = (haut ? r.left + r.width / 2 : innerWidth / 2) + "px"; d.style.top = (haut ? r.top - 14 : innerHeight - 110) + "px";
  d.innerHTML = `<svg viewBox="0 0 60 48"><g transform="translate(30 24) rotate(-24)"><ellipse rx="25" ry="19" fill="#8F2B1B"/><circle cx="14" r="7" fill="#F2E6CF"/></g></svg>`;
  document.body.append(d); setTimeout(() => d.remove(), 1200);
}
const oeil = new IntersectionObserver(l => l.forEach(x => { if (x.isIntersecting || x.boundingClientRect.top < innerHeight * .9) { (x.target.cible || x.target).classList.add("vu"); oeil.unobserve(x.target); } }), { rootMargin: "0px 0px -8% 0px" });
function animer(racine) {
  if (calme) return;
  oeil.disconnect(); racine.querySelectorAll(".repere").forEach(r => { r.cible?.classList.add("vu"); r.remove(); });
  racine.querySelectorAll("section:not(.entree):not(.fiche)").forEach(s => {
    if (s.getBoundingClientRect().top < innerHeight * .8) return;
    s.querySelectorAll("h2").forEach(h => { if (!h.closest("#jeu,details")) motAMot(h); });
    const photos = [...s.children].filter(c => c.children.length === 1 && c.firstElementChild.tagName === "IMG");
    [...s.children].forEach(c => { if (c.classList.contains("note") || c.id === "jeu") return;
      const cible = photos.includes(c) ? [c] : c.matches(".glisse,.cartes") && innerWidth < 701 ? [c] : c.matches(".cartes,.duo,.infos,dl") || c.style.display === "grid" ? [...c.children] : [c];
      cible.forEach((x, i) => { if (x.classList.contains("vu")) return; x.classList.add(photos.includes(x) ? "av-img" : "av"); x.style.transitionDelay = Math.min(i, 5) * 70 + "ms"; if (photos.includes(x)) { const r = document.createElement("i"); r.className = "repere"; r.cible = x; x.before(r); oeil.observe(r); } else oeil.observe(x); }); });
  });
}
// titres qui arrivent mot par mot
function motAMot(h) {
  if (h.dataset.mots || h.querySelector("a,span,button")) return; h.dataset.mots = 1;
  h.innerHTML = h.textContent.trim().split(/[ \n]+/).map((m, i) => `<span class="mm"><span style="transition-delay:${120 + i * 70}ms">${esc(m)}</span></span>`).join(" ");
}
// l'accueil s'efface doucement quand on descend
const depart = () => { const e = $("#home .entree"), b = e.firstElementChild, k = Math.min(1, Math.max(0, scrollY / (e.offsetHeight * .9))); b.style.translate = `0 ${k * 70}px`; b.style.opacity = 1 - k * .9; };
let vuScroll = false;
addEventListener("scroll", () => { if (calme || vuScroll) return; vuScroll = true; requestAnimationFrame(() => { vuScroll = false; if (!home.hidden) depart(); document.querySelectorAll(".av:not(.vu),.repere").forEach(m => { const b = m.getBoundingClientRect(); if ((b.height || m.cible) && b.top < innerHeight * .92) (m.cible || m).classList.add("vu"); }); }); }, { passive: true });

// ---------- avis ----------
const olive = `<svg viewBox="0 0 60 48" aria-hidden="true"><g transform="translate(30 24) rotate(-24)"><ellipse rx="25" ry="18"/><circle cx="13" r="6"/></g></svg>`;
// EXEMPLES DE MISE EN PAGE, pas de vrais clients. À remplacer par de vrais avis avant l'ouverture, puis retirer exemple: 1.
const AVIS = [["jambon-b100", 5, "Le gras fond tout seul. Je voulais en garder pour le lendemain, c’est raté."], ["jambon-campo", 4, "Très bon goût, tranches bien fines. J’aurais dû prendre deux sachets."], ["huile-arbequina", 5, "Sur une tomate, avec du sel, et rien d’autre. Elle pique un peu, j’adore."], ["chorizo", 5, "Posé sur la table à 19 h. À 19 h 10, il restait la ficelle."], ["epaule-b100", 4, "Plus corsée que le jambon. Il faut aimer, et moi j’aime."], ["huile-coffret", 5, "Offert à mon beau-père. Il compare les trois huiles depuis dimanche."], ["lomo-bellota", 5, "Je ne connaissais pas. Fin, fondant, parfait à l’apéro."], ["jambon-jabugo", 5, "Tout le monde s’est tu pendant une minute. Chez nous, c’est rare."]].map(([produit, note, texte]) => ({ produit, note, texte, nom: "[Prénom]", exemple: 1 }));
const listeAvis = id => { const a = AVIS.filter(x => !id || x.produit === id);
  return a.length ? `${a.some(x => x.exemple) ? `<p class="exemple">Exemples pour la maquette. Les vrais avis des clients viendront ici.</p>` : ""}<div class="lesavis">${a.map(x => `<article class="avis"><div class="notes" role="img" aria-label="${x.note} olives sur 5">${[1, 2, 3, 4, 5].map(n => `<i class="${n <= x.note ? "on" : ""}">${olive}</i>`).join("")}</div><p>${esc(x.texte)}</p><footer><b>${esc(x.nom)}</b>${id ? "" : `<a href="#${x.produit}">${P(x.produit).nom.replace(/\*/g, "")}</a>`}${x.exemple ? "<small>Exemple</small>" : ""}</footer></article>`).join("")}</div>` : `<p class="intro">Pas encore d’avis. Les premiers arriveront avec les premières commandes.</p>`; };
const formAvis = id => `<form data-form="avis"><fieldset><legend>Combien d’olives ?</legend><div class="olives">${[1, 2, 3, 4, 5].map(n => `<label><input type="radio" name="olives" id="o${n}" value="${n}" required aria-label="${n} sur 5">${olive}</label>`).join("")}</div></fieldset>${id ? "" : `<label class="ch">Produit<select id="av-produit">${PRODUITS.map(p => `<option>${p.nom.replace(/\*/g, "")}</option>`).join("")}</select></label>`}<label class="ch">Prénom<input id="av-nom" required autocomplete="given-name"></label><label class="ch">Votre avis<textarea id="av-texte" rows="4" required></textarea></label><label class="ch">Numéro de commande<input id="av-commande" required></label><button class="lien gros" style="margin-top:16px">Envoyer mon avis</button><p class="ok" role="status"></p></form>`;
const vueAvis = () => `<section class="sec"><h1>Vos avis</h1>${listeAvis()}</section><div class="mur" aria-hidden="true"></div><section class="sec"><h2>Vous avez goûté ?</h2><p class="intro">Un avis est publié seulement s’il vient d’une vraie commande. Bon ou mauvais, on le garde.</p>${formAvis()}</section>`;

// ---------- boutique ----------
const LAB = { os: "avec l’os, au kilo", desosse: "désossé, au kilo", machine: "100 g, machine", couteau: "100 g, couteau" };
const desPrix = p => { const f = p.f[0]; return `<div class="des-prix"><b>${eur(f.p || f.k)}</b>${f.p ? "les 100 g" : "le kilo"}</div>`; };
const ligne = p => `<div class="ligne"><div><h3><a href="#${p.id}">${p.court}</a></h3><p>${p.sous}</p></div><div class="prix">${["os", "desosse", "machine", "couteau"].map(k => { const f = p.f.find(x => x.id === k); return f ? `<div>${k === "os" ? (p.cat === "jambon" ? "Entier" : "Entière") + ", au kilo" : k === "desosse" ? "Désossé" + (p.cat === "jambon" ? "" : "e") + ", au kilo" : LAB[k]}<b>${eur(f.p || f.k)}</b></div>` : `<div aria-hidden="true"></div>`; }).join("")}</div>${desPrix(p)}</div>`;
const item = p => `<div class="item"><div><h3><a href="#${p.id}">${p.nom}</a></h3><i></i><b>${eur(p.f[0].k)}/kg</b></div><p>${p.sous}</p></div>`;
const carte = p => `<div class="carte"><a class="ph ${p.img === "trio" ? "" : "zoom"}" href="#${p.id}" aria-label="${p.nom}"><img src="${src(p)}" alt=""></a><h3><a href="#${p.id}">${p.nom}</a></h3><p>${p.sous}</p><b>${eur(p.f[0].p)}</b><button type="button" class="lien" style="margin-top:auto" data-add="${p.id},u">Ajouter au panier</button></div>`;
const cat = c => PRODUITS.filter(p => p.cat === c);
const vueBoutique = () => `<div class="mur" aria-hidden="true"></div><section class="sec" style="padding-bottom:16px"><h1>Tout le comptoir</h1><p class="intro">Cinq jambons, cinq épaules, dix charcuteries et trois huiles de La Matilla.</p></section><nav class="ancres rayons" aria-label="Rayons"><a href="#jambons">Jambons</a><a href="#epaules">Épaules</a><a href="#charcuterie">Charcuterie</a><a href="#huiles">Huiles d’olive</a></nav>
<section class="sec n" id="r-jambons"><h2>Jambons</h2><p class="intro" style="margin-bottom:32px">La patte arrière du porc ibérique, la plus grande et la plus longuement affinée.</p>${cat("jambon").map(ligne).join("")}${note([N.bellota, N.campo, N.cebo])}</section>
<section class="sec n" id="r-epaules"><h2>Épaules</h2><p class="intro" style="margin-bottom:32px">La patte avant : plus petite, plus intense, et plus douce pour le budget.</p>${cat("epaule").map(ligne).join("")}${note([N.bellota, N.campo, N.cebo])}</section>
<section class="sec n terre" id="r-charcuterie" style="padding-bottom:170px"><h2>Charcuterie ibérique</h2><p class="intro" style="margin-bottom:28px">Vendue à la pièce, prix au kilo.</p><div class="duo">${cat("charcuterie").map(item).join("")}</div>${note([N.lomo, N.lomito, N.bellota, N.campo, N.salch, N.jabu, N.morcon, N.pim])}</section>
<section class="sec" id="r-huiles"><h2>Huiles de La Matilla</h2><p class="intro">Vierge extra, d’Andalousie, récoltées tôt et pressées à froid.</p><div class="cartes">${cat("huile").map(carte).join("")}</div></section>`;

// ---------- fiche produit ----------
const NOMCAT = { jambon: ["Jambons", "jambons"], epaule: ["Épaules", "epaules"], charcuterie: ["Charcuterie", "charcuterie"], huile: ["Huiles d’olive", "huiles"] };
const CONSEILS = {
  jambon: ["Comment le servir", ["Sortez-le avant", "Vingt minutes avant de manger. Froid, le jambon perd son goût."], ["Étalez les tranches", "Sur une assiette, sans les empiler. Le gras doit devenir brillant."], ["Gardez-le simple", "Du pain, un filet d’huile, et c’est tout. Avec les doigts, c’est encore mieux."]],
  epaule: ["Comment la servir", ["Sortez-la avant", "Vingt minutes avant de manger. Froide, l’épaule perd son goût."], ["Coupez petit", "Des tranches courtes et fines : l’épaule a plus de caractère que le jambon."], ["Avec quoi ?", "Du pain grillé, une tomate frottée, un filet d’huile."]],
  huile: ["Comment la goûter", ["Sur du pain", "Un bon pain, un filet d’huile, une pincée de sel. Rien d’autre."], ["À la fin", "Versez-la au dernier moment, sur le plat chaud. Le parfum monte tout de suite."], ["À l’ombre", "Gardez-la fermée, loin de la lumière et de la plaque de cuisson."]]
};
const pair = { jambon: ["epaule-b100", "chorizo", "huile-arbequina"], epaule: ["jambon-b100", "salchichon", "huile-coupage"], charcuterie: ["jambon-campo", "jabuguito", "huile-coupage"], huile: ["jambon-b100", "chorizo", "huile-coffret"] };
let qte = 1;
function vueFiche(p) {
  qte = 1;
  const [cn, ch] = NOMCAT[p.cat], un = p.f.length === 1;
  const c = CONSEILS[p.cat] || ["Comment le servir", ["À table", p.servir], ["Sortez-le avant", "Vingt minutes hors du froid. Le goût revient."], ["Coupez au fur et à mesure", "Tranchez seulement ce que vous mangez. Le reste sèche moins vite."]];
  const autres = pair[p.cat].filter(x => x !== p.id).map(P);
  return `<div class="achat"><b id="prix"></b><button type="button" class="lien" id="acheter">Ajouter au panier</button></div><section class="fiche"><div class="vis ${p.fond}"><img src="${src(p)}" alt="${p.alt ? p.alt : p.cat === "charcuterie" ? "Saucissons et chorizos alignés" : p.cat === "huile" ? p.nom + ", huile La Matilla" : p.cat === "jambon" ? "Tranche de jambon sur la lame d’un couteau" : "Dessin d’une patte de porc affinée"}">${p.fond.includes("objet") ? `<span class="aide" aria-hidden="true">Faites-le bouger</span>` : ""}</div>
<div class="txt"><p class="fil"><a href="#boutique">Boutique</a> / <a href="#${ch}">${cn}</a></p><h1>${p.nom}</h1><p class="accroche">${p.accroche}</p><p style="font-size:22px;margin:18px 0 0">${p.intro}</p>
<form data-form="ajout" data-id="${p.id}" style="margin:0"><fieldset><legend>${un ? "Le format" : "Choisir le format"}</legend>${p.f.map((f, i) => `<label class="opt"><input type="radio" name="format" value="${f.id}" ${i ? "" : "checked"}><span><b>${f.n}</b><small>${f.d}</small></span><b>${f.p ? eur(f.p) : eur(f.k) + "/kg"}</b></label>`).join("")}</fieldset>
<div style="display:flex;flex-wrap:wrap;align-items:center;gap:4px 32px;margin-top:18px"><div class="qte" role="group" aria-label="Quantité"><button type="button" data-n="-1" aria-label="Un de moins">−</button><span id="n">1</span><button type="button" data-n="1" aria-label="Un de plus">+</button></div><button class="lien gros">Ajouter au panier</button></div></form>${note(p.notes)}</div></section>
<div class="mur" aria-hidden="true"></div>
<section class="sec"><h2>${c[0]}</h2><div class="infos">${c.slice(1).map(x => `<div><h3>${x[0]}</h3><p>${x[1]}</p></div>`).join("")}</div></section>
${p.cat === "jambon" ? `<section class="bandeau"><div><img src="img/tranches.jpg" loading="lazy" alt="Tranches de jambon ibérique, brillantes, vues de très près"></div></section>` : ""}
${p.titre ? `<section class="sec n brique"><h2>${p.titre}</h2>${p.texte.map(x => `<p class="intro">${x}</p>`).join("")}${p.texte.join().includes("*") ? note([N.bellota]) : ""}</section>` : ""}
<section class="sec"><h2>La fiche</h2><dl>${p.fiche.map(([a, b]) => `<div><dt>${a}</dt><dd>${b}</dd></div>`).join("")}</dl></section>
<section class="sec terre"><h2>Les avis</h2>${listeAvis(p.id)}<details><summary class="lien">Donner mon avis</summary>${formAvis(p.id)}</details></section>
<section class="sec n"><h2 style="margin-bottom:24px">À poser à côté</h2>${autres.map(a => `<div class="item"><div><h3><a href="#${a.id}">${a.nom}</a></h3><i></i><b>${a.f[0].p ? eur(a.f[0].p) : eur(a.f[0].k) + "/kg"}</b></div><p>${a.sous}${a.f.length > 1 ? ". Sachet de 100 g" : ""}</p></div>`).join("")}${note([...new Set(autres.flatMap(a => a.notes))])}</section>`;
}

function prixChoisi() { const f = $("form[data-form=ajout]"); if (!f) return; const x = P(f.dataset.id).f.find(y => y.id === f.elements.format.value); $("#prix").textContent = x.p ? eur(x.p * qte) : eur(x.k) + "/kg"; }
// ---------- textes ----------
const autresPages = { livraison: "Livraison", retours: "Retours", faq: "FAQ", contact: "Contact" };
const vueTexte = k => { const [t, i, s] = PAGES[k]; return `<div class="mur" aria-hidden="true"></div><section class="sec"><div class="texte"><h1>${t}</h1>${i ? `<p class="intro">${i}</p>` : ""}${s.map(([a, b]) => `<h2>${a}</h2><p>${b}</p>`).join("")}</div><nav class="ancres" style="margin-top:48px" aria-label="Aide">${Object.entries(autresPages).filter(([x]) => x !== k).map(([x, n]) => `<a href="#${x}">${n}</a>`).join("")}</nav></section>`; };
const uneQ = ([q, r]) => `<details class="q"><summary>${q}</summary><p>${r}</p></details>`;
const vueFaq = () => `<div class="mur" aria-hidden="true"></div><section class="sec n"><h1>FAQ</h1><p class="intro">Toutes les questions qu’on se pose devant un jambon. Même celles qu’on n’ose pas poser au boucher.</p>${FAQ.map(([t, l]) => `<h2 class="theme">${t}</h2>${l.map(uneQ).join("")}`).join("")}${note([N.bellota, N.campo, N.cebo])}</section><section class="sec terre"><h2>Pas trouvé votre réponse ?</h2><p class="intro">Écrivez-nous. Un humain vous répond, en français.</p><div class="choix"><a class="lien gros" href="#contact">Nous écrire</a></div></section>`;
$("#faq-accueil").innerHTML = `<h2>On nous demande souvent</h2><div style="margin-top:28px">${FAQ.flatMap(x => x[1]).filter(q => q[2]).map(uneQ).join("")}</div><div class="choix"><a class="lien gros" href="#faq">Toutes les questions</a></div>`;
const vueContact = () => `<div class="mur" aria-hidden="true"></div><section class="sec"><h1>Nous écrire</h1><p class="intro">Une question sur un jambon, une commande, un cadeau ? Écrivez-nous, on répond en français.</p><form data-form="contact"><label class="ch">Prénom<input id="ct-nom" required autocomplete="given-name"></label><label class="ch">E-mail<input id="ct-mail" type="email" required autocomplete="email"></label><label class="ch">Votre message<textarea id="ct-texte" rows="6" required></textarea></label><button class="lien gros" style="margin-top:16px">Envoyer</button><p class="ok" role="status"></p></form><p style="margin-top:32px">Ou directement : [E-MAIL] · [TÉLÉPHONE]</p></section>`;

// ---------- navigation ----------
const rayons = ["jambons", "epaules", "charcuterie", "huiles"];
function menu(o) { $(".tete").classList.toggle("ouvert", o); $("#ouvre").setAttribute("aria-expanded", o); $("#ouvre").textContent = o ? "Fermer" : "Menu"; document.body.style.overflow = o ? "hidden" : ""; }
addEventListener("keydown", e => { if (e.key === "Escape" && $(".tete").classList.contains("ouvert")) { menu(false); $("#ouvre").focus(); } });
$("#voile").addEventListener("click", () => menu(false));
matchMedia("(min-width:701px)").addEventListener("change", () => menu(false));
function aller() {
  const h = location.hash.slice(1), p = P(h);
  const accueil = !h || h === "accueil" || h === "histoire";
  home.hidden = !accueil; vue.hidden = accueil; $("#mot").hidden = true;
  let html = "", titre = "";
  if (p) [html, titre] = [vueFiche(p), p.nom.replace(/\*/g, "")];
  else if (h === "boutique" || rayons.includes(h)) [html, titre] = [vueBoutique(), "Boutique"];
  else if (h === "panier") [html, titre] = [vuePanier(), "Panier"];
  else if (h === "avis") [html, titre] = [vueAvis(), "Avis"];
  else if (h === "faq" || h === "questions") [html, titre] = [vueFaq(), "FAQ"];
  else if (h === "contact") [html, titre] = [vueContact(), "Contact"];
  else if (PAGES[h]) [html, titre] = [vueTexte(h), PAGES[h][0]];
  else if (!accueil) { location.hash = "accueil"; return; }
  vue.innerHTML = html; prixChoisi(); menu(false); document.body.classList.toggle("avec-achat", !!p);
  document.title = titre ? `${titre} | ${MARQUE.nom}` : `${MARQUE.nom}, jambon et huile d’olive d’Espagne`;
  document.querySelectorAll(".tete nav a").forEach(a => a.getAttribute("href") === "#" + h ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current"));
  const cible = h === "histoire" ? $("#histoire") : rayons.includes(h) ? $("#r-" + h) : null;
  cible ? cible.scrollIntoView() : scrollTo(0, 0);
  animer(accueil ? home : vue); enVolume(); enCarreaux(accueil ? home : vue);
}
addEventListener("hashchange", aller);
document.addEventListener("click", e => {
  const b = e.target.closest("button"), a = e.target.closest("a[href^='#']");
  if (a && a.getAttribute("href") === location.hash) { e.preventDefault(); aller(); }
  if (!b) return;
  if (b.dataset.add) { const [i, f] = b.dataset.add.split(","); ajouter(i, f); }
  if (b.id === "ouvre") menu(!$(".tete").classList.contains("ouvert"));
  if (b.id === "acheter") $("form[data-form=ajout]").requestSubmit();
  if (b.dataset.plus) { ajouter(...b.dataset.plus.split(",")); vue.innerHTML = vuePanier(); }
  if (b.dataset.n) { qte = Math.max(1, qte + +b.dataset.n); $("#n").textContent = qte; prixChoisi(); }
  if (b.dataset.q) { const [i, d] = b.dataset.q.split(",").map(Number); d ? panier[i].q += d : panier[i].q = 0; panier = panier.filter(l => l.q > 0); compte(); vue.innerHTML = vuePanier(); vue.querySelector(`[data-q="${i},${d}"]`)?.focus(); }
  if (b.dataset.r) { b.dataset.r === "x" ? rep = [] : rep.push(+b.dataset.r); jeu(); $("#jeu").classList.remove("joue"); void $("#jeu").offsetWidth; $("#jeu").classList.add("joue"); $("#jeu").querySelector("button,a").focus({ preventScroll: true }); }
  if (b.id === "payer") $("#suite").textContent = "Le paiement sera branché à l’ouverture de la boutique.";
});
document.addEventListener("change", e => { if (e.target.name === "format") prixChoisi(); if (e.target.name === "mode") { mode = e.target.value; try { localStorage.setItem("livraison", mode); } catch {} vue.innerHTML = vuePanier(); $("#mode-" + mode).focus({ preventScroll: true }); } if (e.target.name === "olives") e.target.closest(".olives").querySelectorAll("label").forEach((l, i) => l.classList.toggle("on", i < +e.target.value)); });
document.addEventListener("submit", e => {
  e.preventDefault(); const f = e.target;
  if (f.dataset.form === "ajout") { ajouter(f.dataset.id, f.elements.format.value, qte); qte = 1; $("#n").textContent = 1; prixChoisi(); return; }
  f.querySelector(".ok").textContent = f.dataset.form === "avis" ? "Merci ! Ceci est une maquette : l’avis n’est pas encore envoyé." : "Merci ! Ceci est une maquette : le message n’est pas encore envoyé.";
});
document.querySelectorAll("[data-logo]").forEach(i => { i.src = MARQUE[i.dataset.logo]; i.alt = MARQUE.nom; });
jeu(); compte(); aller();
// Garde les champs remplis si la page est mise à jour
const champs = () => [...vue.querySelectorAll("input[id],textarea[id],select[id]")];
window.claude?.hot?.snapshot?.(() => champs().map(c => [c.id, c.type === "radio" ? c.checked : c.value]));
const remettre = d => { for (const [i, v] of Array.isArray(d) ? d : []) { const c = document.getElementById(i); if (!c) continue; if (c.type === "radio") { if (v) c.click(); } else c.value = v; } };
window.claude?.hot?.ready ? window.claude.hot.ready(remettre) : remettre(window.claude?.hot?.data);
}
