{
  // pas de « % » ni de « ? » seul en debut de ligne
  document.querySelectorAll("h1,h2,h3,h3 a").forEach(h => h.childNodes.forEach(n => { if (n.nodeType === 3) n.data = n.data.replace(/ ([%?!:])/g, "\u00a0$1"); }));
  // demande de prix : le message est deja commence
  const p = new URLSearchParams(location.search).get("produit"), m = document.querySelector('textarea[name="contact[body]"]');
  if (p && m && !m.value) m.value = "Bonjour, je voudrais le poids et le prix de : " + p.slice(0, 120) + ".";
}
{
const $ = s => document.querySelector(s), home = $("#home"), vue = $("#vue");
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const eur = c => LJ.monnaie.replace("@", (c / 100).toFixed(2).replace(".", ","));
let JP = {}; try { JP = JSON.parse($("#jeu-produits").textContent); } catch {}
const JEU = [["C’est pour quand\u00a0?", ["Ce soir, à l’apéro", "Un cadeau", "Une grande tablée"]], ["Et vous aimez plutôt\u00a0?", ["Doux, tout le monde se sert", "Intense, on en parle après"]]];
const FIN = [["jambon-cebo", "jambon-b100"], ["huile-coffret", "jambon-jabugo"], ["jambon-campo", "epaule-b100"]];
const POURQUOI = [["Doux et facile. Un sachet, du pain, et l’apéro est prêt.", "Un sachet suffit. Mais prenez-en deux."], ["Trois huiles à comparer. Ça plaît même à ceux qui ont déjà tout.", "Le plus haut du comptoir. On ne l’oublie pas."], ["Prenez-le entier, et laissez chacun se servir.", "Une épaule entière au milieu de la table, et personne ne s’en va."]];
let rep = [];
function jeu() {
  const b = $("#jeu"); if (!b) return;
  if (rep.length < 2) { const [q, r] = JEU[rep.length]; b.innerHTML = `<h2>${rep.length ? q : "Quel jambon êtes-vous\u00a0?"}</h2>${rep.length ? "" : `<p class="intro">Deux questions, et on vous dit quoi goûter. ${q}</p>`}<div class="choix">${r.map((x, i) => `<button type="button" class="lien vide" data-r="${i}">${x}</button>`).join("")}</div>`; }
  else { const p = JP[FIN[rep[0]][rep[1]]]; b.innerHTML = `<p class="intro" style="margin:0 0 10px">Pour vous, c’est :</p><h2>${p.nom.replace(" %", "\u00a0%")}</h2><p class="intro">${POURQUOI[rep[0]][rep[1]]}</p><div class="choix"><a class="lien gros" href="${p.url}">Voir ce produit</a><button type="button" class="lien nu" data-r="x">Recommencer</button></div>${p.note?.length ? `<p class="note">* ${p.note.join(" · ")}</p>` : ""}`; }
  b.classList.toggle("fini", rep.length === 2);
}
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
addEventListener("scroll", () => { if (calme || vuScroll) return; vuScroll = true; requestAnimationFrame(() => { vuScroll = false; if (home) depart(); document.querySelectorAll(".av:not(.vu),.repere").forEach(m => { const b = m.getBoundingClientRect(); if ((b.height || m.cible) && b.top < innerHeight * .92) (m.cible || m).classList.add("vu"); }); }); }, { passive: true });


// ---------- panier ----------
let minuteur, qte = 1;
document.addEventListener("submit", async e => {
  const f = e.target; if (!f.classList.contains("ajout")) return;
  e.preventDefault(); const er = f.querySelector(".erreur"); if (er) er.hidden = true;
  try {
    const r = await fetch(LJ.ajout + ".js", { method: "POST", headers: { Accept: "application/json" }, body: new FormData(f) }), d = await r.json();
    if (!r.ok) { if (er) { er.textContent = d.description || "Ce produit n’est plus disponible."; er.hidden = false; } return; }
    const c = await (await fetch(LJ.panier + ".js", { headers: { Accept: "application/json" } })).json();
    $("#compte").textContent = c.item_count; goutte();
    $("#mot span").textContent = d.product_title + " : ajouté au panier."; $("#mot").hidden = false; clearTimeout(minuteur); minuteur = setTimeout(() => $("#mot").hidden = true, 5000);
  } catch { f.submit(); }
});
const prix = () => { const r = $(".fiche input[name=id]:checked"), p = $("#prix"); if (r && p) p.textContent = eur(r.dataset.prix * qte); };
document.addEventListener("change", e => { if (e.target.closest(".fiche") && e.target.name === "id") prix(); if (e.target.name === "contact[Olives]") e.target.closest(".olives").querySelectorAll("label").forEach((l, i) => l.classList.toggle("on", i < +e.target.value)); });
// ---------- menu ----------
function menu(o) { $(".tete").classList.toggle("ouvert", o); $("#ouvre").setAttribute("aria-expanded", o); $("#ouvre").textContent = o ? "Fermer" : "Menu"; document.body.style.overflow = o ? "hidden" : ""; }
addEventListener("keydown", e => { if (e.key === "Escape" && $(".tete").classList.contains("ouvert")) { menu(false); $("#ouvre").focus(); } });
$("#voile").addEventListener("click", () => menu(false));
matchMedia("(min-width:701px)").addEventListener("change", () => menu(false));
document.addEventListener("click", e => {
  if (e.target.closest(".tete nav a")) menu(false);
  const b = e.target.closest("button"); if (!b) return;
  if (b.id === "ouvre") menu(!$(".tete").classList.contains("ouvert"));
  if (b.dataset.n) { qte = Math.max(1, qte + +b.dataset.n); $("#n").textContent = qte; b.closest("form").elements.quantity.value = qte; prix(); }
  if (b.dataset.r) { b.dataset.r === "x" ? rep = [] : rep.push(+b.dataset.r); jeu(); $("#jeu").classList.remove("joue"); void $("#jeu").offsetWidth; $("#jeu").classList.add("joue"); $("#jeu").querySelector("button,a").focus({ preventScroll: true }); }
});
jeu(); prix(); animer(home || vue); enVolume(); enCarreaux(home || vue);
}
{
  // bouton cookies : visible seulement si la banniere Shopify est activee
  const b = document.querySelector("#cookies");
  const voir = () => { if (b && window.privacyBanner) b.hidden = false; };
  addEventListener("load", () => { voir(); setTimeout(voir, 2500); });
  if (b) b.addEventListener("click", () => window.privacyBanner.showPreferences());
}
{
  // fenetre des offres : une seule fois, 20 secondes apres l'arrivee sur le site
  const f = document.querySelector("#fenetre"), J = 864e5;
  const lire = (s, k) => { try { return s.getItem(k); } catch { return null; } }, ecrire = (s, k, v) => { try { s.setItem(k, v); } catch {} };
  if (f) {
    const attente = +f.dataset.attente * 1000, formu = f.querySelector("form"), tel = f.querySelector("#fenetre-tel");
    const plusTard = n => ecrire(localStorage, "lj-offres", Date.now() + n * J);
    if (!lire(sessionStorage, "lj-arrivee")) ecrire(sessionStorage, "lj-arrivee", Date.now());
    const occupe = () => { const c = document.querySelector("#shopify-pc__banner"), a = document.activeElement; return document.hidden || document.querySelector(".tete.ouvert") || (c && c.getBoundingClientRect().height > 0) || (a && a.matches("input:not([type=radio]),textarea,select")); };
    const ouvrir = () => { if (occupe()) return setTimeout(ouvrir, 2000); f.showModal(); };
    if (lire(sessionStorage, "lj-envoi")) { try { sessionStorage.removeItem("lj-envoi"); } catch {} if (/customer_posted=true/.test(location.search) || f.querySelector(".errors")) f.showModal(); }
    else if (!(+lire(localStorage, "lj-offres") > Date.now())) setTimeout(ouvrir, Math.max(1500, attente - (Date.now() - (+lire(sessionStorage, "lj-arrivee") || Date.now()))));
    f.addEventListener("close", () => { if (!(+lire(localStorage, "lj-offres") > Date.now())) plusTard(30); });
    f.addEventListener("click", e => { if (e.target === f || e.target.closest(".ferme,.non")) { plusTard(30); f.close(); } });
    if (formu) formu.addEventListener("submit", () => {
      const n = tel.value.replace(/[^+\d]/g, "").replace(/^00/, "+").replace(/^0/, "+33");
      formu.querySelector('[name="contact[tags]"]').value = "newsletter,accord-sms,tel " + n;
      ecrire(sessionStorage, "lj-envoi", 1); plusTard(365); f.close();
    });
  }
}
