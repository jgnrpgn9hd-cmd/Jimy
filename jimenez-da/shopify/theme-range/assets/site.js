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
// jeu : trois questions sur la personne. Chaque reponse vaut 0, 1 ou 2, du plus doux au plus entier.
const JEU = [
  ["On vous attend à 20\u00a0h. Vous arrivez\u00a0?", ["En avance, avec le pain", "À 20\u00a0h pile", "En dernier, et on vous attendait"]],
  ["Il reste une seule tranche dans l’assiette.", ["Vous la proposez à tout le monde", "Vous la coupez en deux", "Quelle tranche\u00a0?"]],
  ["À table, on vous reconnaît à quoi\u00a0?", ["Vous riez à toutes les blagues", "Vous écoutez, puis vous placez la bonne", "Vous racontez, et on se tait"]]
];
const PROFILS = {
  "jambon-cebo": ["Vous êtes facile à vivre.", "On vous invite partout, et tout le monde vous aime bien. Lui, c’est pareil : il est doux, et on se ressert sans réfléchir."],
  "jambon-campo": ["Vous avez besoin d’air.", "Vous êtes simple et franc, sans chichis. Lui aussi : son cochon a vécu en plein air, et ça se goûte."],
  "jambon-b50": ["Vous cachez bien votre jeu.", "Calme au début, puis on découvre votre caractère. Lui aussi : la douceur d’abord, le goût du gland après."],
  "jambon-b100": ["Vous avez du caractère.", "Vous savez ce que vous aimez, et vous ne faites pas semblant. Lui non plus : 100\u00a0% ibérique, nourri aux glands."],
  "jambon-jabugo": ["Vous ne passez pas inaperçu.", "Quand vous arrivez, la table se tait. Lui, c’est le plus haut du comptoir : on en parle encore le lendemain."]
};
const profil = () => Object.keys(PROFILS)[[0, 0, 1, 2, 3, 3, 4][rep.reduce((a, b) => a + b, 0)]];
let rep = [], finJeu;
const imageJeu = $("#jeu-image")?.innerHTML;
function jeu() {
  const b = $("#jeu"), n = rep.length; if (!b) return;
  const p = n === 3 && JP[profil()];
  if (n < 3) {
    const [q, r] = JEU[n];
    b.innerHTML = `${n ? "" : `<h2>Quel jambon êtes-vous\u00a0?</h2><p class="intro">Trois petites questions, et on vous présente le vôtre.</p>`}<p class="pas"><span aria-hidden="true">${JEU.map((_, i) => `<i${i <= n ? ' class="on"' : ""}></i>`).join("")}</span>Question ${n + 1} sur 3</p><h3 tabindex="-1">${q}</h3><div class="choix">${r.map((x, i) => `<button type="button" class="lien vide" data-r="${i}">${x}</button>`).join("")}${n ? `<button type="button" class="lien nu" data-r="retour">Question d’avant</button>` : ""}</div>`;
  } else {
    const [titre, texte] = PROFILS[profil()];
    b.innerHTML = `<p class="intro verdict">${titre}</p><h2 tabindex="-1">${esc(p.nom).replace(" %", "\u00a0%")}</h2><p class="intro">${texte}</p><div class="choix">${p.v ? `<form class="ajout" method="post" action="${LJ.ajout}"><input type="hidden" name="id" value="${p.v}"><input type="hidden" name="quantity" value="1"><button class="lien gros">Goûter un sachet de 100\u00a0g, ${eur(p.prix)}</button><p class="erreur" role="alert" hidden></p></form>` : ""}<a class="lien vide" href="${p.url}">Voir ce jambon</a><span class="suite"><button type="button" class="lien nu" data-r="envoyer">Envoyer à un ami</button><button type="button" class="lien nu" data-r="x">Recommencer</button></span></div>${p.note?.length ? `<p class="note">* ${p.note.map(esc).join(" · ")}</p>` : ""}`;
  }
  const im = $("#jeu-image"); im.classList.toggle("plein", n === 3);
  im.innerHTML = n === 3 ? `<img src="${esc(p.img)}" alt="${esc(p.alt || p.nom.replace("*", ""))}" width="1000" height="1000">` : imageJeu;
  b.classList.toggle("encours", n > 0); clearTimeout(finJeu); if (n === 3) finJeu = setTimeout(() => b.classList.remove("encours"), 12000);
}
function repondre(r) {
  if (r === "envoyer") {
    const texte = "Je suis un " + JP[profil()].nom.replace("*", "").replace("Jambon", "jambon") + ". Et vous ?", url = location.origin + "/#jeu";
    const dire = m => { $("#mot span").textContent = m; $("#mot").hidden = false; clearTimeout(minuteur); minuteur = setTimeout(() => $("#mot").hidden = true, 5000); };
    if (navigator.share) navigator.share({ text: texte, url }).catch(() => {});
    else navigator.clipboard?.writeText(texte + " " + url).then(() => dire("Message copié. Collez-le où vous voulez."), () => {});
    return;
  }
  r === "x" ? rep = [] : r === "retour" ? rep.pop() : rep.push(+r); jeu();
  const b = $("#jeu"), s = $("#quel-jambon"), h = s.getBoundingClientRect().top;
  for (const x of [b, $("#jeu-image")]) { x.classList.remove("joue"); void x.offsetWidth; x.classList.add("joue"); }
  b.querySelector("[tabindex]").focus({ preventScroll: true });
  if (innerWidth < 701 && (h < 0 || h > innerHeight * .4)) s.scrollIntoView({ behavior: calme ? "auto" : "smooth" });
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
    [...s.children].forEach(c => { if (c.classList.contains("note") || c.classList.contains("scene")) return;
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
const depart = () => { const e = $("#home .entree"); if (!e) return; const b = e.firstElementChild, k = Math.min(1, Math.max(0, scrollY / (e.offsetHeight * .9))); b.style.translate = `0 ${k * 70}px`; b.style.opacity = 1 - k * .9; };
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
  if (b.dataset.r) repondre(b.dataset.r);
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
    const occupe = () => { const c = document.querySelector("#shopify-pc__banner"), a = document.activeElement; return document.hidden || document.querySelector(".tete.ouvert,.jeu.encours") || (c && c.getBoundingClientRect().height > 0) || (a && a.matches("input:not([type=radio]),textarea,select")); };
    const achete = () => /cart|apero/.test(location.pathname) || /[1-9]/.test((document.querySelector(".tete .p") || {}).textContent || "");
    const ouvrir = () => { if (achete()) return; if (occupe()) return setTimeout(ouvrir, 2000); f.showModal(); };
    if (lire(sessionStorage, "lj-envoi")) { try { sessionStorage.removeItem("lj-envoi"); } catch {} if (/contact_posted=true/.test(location.search) || f.querySelector(".errors")) f.showModal(); }
    else if (!(+lire(localStorage, "lj-offres") > Date.now())) setTimeout(ouvrir, Math.max(1500, attente - (Date.now() - (+lire(sessionStorage, "lj-arrivee") || Date.now()))));
    f.addEventListener("close", () => { if (!(+lire(localStorage, "lj-offres") > Date.now())) plusTard(30); });
    f.addEventListener("click", e => { if (e.target === f || e.target.closest(".ferme,.non")) { plusTard(30); f.close(); } });
    if (formu) formu.addEventListener("submit", () => {
      const n = tel.value.replace(/[^+\d]/g, "").replace(/^00/, "+").replace(/^0/, "+33");
      tel.value = n; const c = formu.querySelector('[name="contact[body]"]'); c.value = "Numéro : " + n + ". Accord donné le " + new Date().toLocaleString("fr-FR") + " : « " + c.value + " »";
      ecrire(sessionStorage, "lj-envoi", 1); plusTard(365); f.close();
    });
  }
}
