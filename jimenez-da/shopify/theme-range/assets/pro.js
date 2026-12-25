(() => {
  const calme = matchMedia("(prefers-reduced-motion: reduce)").matches, sc = document.getElementById("scene"), tete = document.querySelector(".tete");
  const borne = x => Math.max(0, Math.min(1, x));
  if (sc) {
    const cadre = sc.querySelector(".sc-f"), bt = [...sc.querySelectorAll(".sc-n button")], F = .4;
    let s = 0;
    const d = [...sc.querySelectorAll(".sc-d")].map(e => { const l = +e.dataset.l || .9, o = { e, s, l, r: [...e.querySelectorAll(".rp li")], pt: [...e.querySelectorAll(".pt-r")] }; s += l; return o; }), T = s, n = d.length;
    let prevu = false;
    const pas = () => (sc.offsetHeight - cadre.offsetHeight) / T;
    const debut = () => sc.getBoundingClientRect().top + scrollY - (parseFloat(getComputedStyle(cadre).top) || 0);
    const trace = () => {
      prevu = false;
      const p = Math.min(T, Math.max(0, (scrollY - debut()) / pas()));
      let pres = 0;
      d.forEach((v, i) => {
        const fin = v.s + v.l, dans = i ? p - v.s : 9, hors = i < n - 1 ? fin - p : 9;
        if (i && p >= v.s) pres = i;
        const o = Math.min(borne(dans / F + .5), borne(hors / F + .5)), t = Math.min(borne((dans - .03) / .17), borne((hors - .03) / .17));
        v.e.style.setProperty("--o", o.toFixed(3)); v.e.style.setProperty("--to", t.toFixed(3)); v.e.classList.toggle("on", o > 0); v.e.style.pointerEvents = t > .4 ? "" : "none";
        if (!calme) { const x = i && p < v.s + .3 ? (p - v.s - .3) : i < n - 1 && p > fin - .3 ? p - fin + .3 : 0; v.e.style.setProperty("--s", (1 + Math.abs(x) * .1).toFixed(4)); v.e.style.setProperty("--t", (x * -70).toFixed(1) + "px"); }
        if (v.r.length) { const k = Math.min(v.r.length - 1, Math.max(0, Math.floor((p - v.s - .22) / (v.l - .44) * v.r.length))); v.r.forEach((e, j) => { e.classList.toggle("vu", j <= k); e.classList.toggle("ici", j === k); }); v.pt.forEach((e, j) => { e.classList.toggle("vu", j <= k); e.classList.toggle("ici", j === k); }); }
      });
      let c = -1; bt.forEach((b, i) => { if (+b.dataset.i <= pres) c = i; });
      bt.forEach((b, i) => i === c ? b.setAttribute("aria-current", "true") : b.removeAttribute("aria-current"));
      if (tete) tete.classList.toggle("nuit", sc.getBoundingClientRect().bottom > tete.offsetHeight + 10);
    };
    const demande = () => { if (!prevu) { prevu = true; requestAnimationFrame(trace); } };
    addEventListener("scroll", demande, { passive: true }); addEventListener("resize", demande); trace();
    bt.forEach(b => b.addEventListener("click", () => { const v = d[+b.dataset.i]; scrollTo({ top: v.s ? debut() + (v.s + .3) * pas() : 0, behavior: calme ? "auto" : "smooth" }); }));
  }
  if (!calme && "IntersectionObserver" in window) {
    const vus = new IntersectionObserver(l => l.forEach(e => { if (e.isIntersecting) { e.target.classList.add("la"); vus.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px" });
    document.querySelectorAll(".cp,.cx>h2,.cx-v,.pt>div>div,.sec>h2,.sec .infos>div").forEach(e => {
      if (e.getBoundingClientRect().top < innerHeight) return;
      const f = e.parentElement.children, i = [...f].indexOf(e); e.style.transitionDelay = (e.matches(".cp,.pt>div>div,.infos>div") ? i % 4 * 90 : 0) + "ms"; e.classList.add("ap"); vus.observe(e);
    });
  }
  document.addEventListener("click", e => { const a = e.target.closest(".cp a[href*='/products/'],.cx-p a"); if (!a) return; const im = a.closest(".cp,.cx-p").querySelector("img"); if (im) { im.style.viewTransitionName = "produit"; setTimeout(() => im.style.viewTransitionName = "", 3000); } });
})();
/* entree plein ecran : les photos se relaient, deux tours, puis s'arretent */
(() => {
  const en = document.getElementById("entree"); if (!en) return;
  const d = [...en.querySelectorAll(".en-d")], m = [...en.querySelectorAll("h1 a")], b = [...en.querySelectorAll(".en-b a")];
  let i = 0, tours = 0, t;
  const va = k => { i = k; en.classList.add("vu"); [d, m, b].forEach(l => l.forEach((e, j) => e.classList.toggle("on", j === k))); en.style.background = d[k].dataset.fond; };
  const stop = () => clearInterval(t);
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) t = setInterval(() => { if (document.hidden) return; va((i + 1) % d.length); if (++tours >= d.length * 2) stop(); }, 4200);
  m.forEach((a, k) => { const f = () => { stop(); va(k); }; a.addEventListener("mouseenter", f); a.addEventListener("focus", f); });
})();
/* l'entree et les affiches se fondent l'une dans l'autre au defilement */
(() => {
  const en = document.getElementById("entree"), c = document.querySelector(".afs"); if (!en || !c || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const s = document.createElement("div"); s.className = "fo"; const af = [...c.children]; s.append(en, ...af); c.append(s); c.classList.add("fondu"); c.style.setProperty("--n", af.length);
  const debut = () => c.getBoundingClientRect().top + scrollY - (parseFloat(getComputedStyle(s).top) || 0), pas = () => (c.offsetHeight - s.offsetHeight) / (af.length + .3);
  let prevu = false;
  const trace = () => {
    prevu = false; const p = (scrollY - debut()) / pas();
    const o = af.map((e, i) => Math.max(0, Math.min(1, (p - i - .3) / .5)));
    af.forEach((e, i) => { const k = o[i] * o[i] * (3 - 2 * o[i]); e.style.setProperty("--f", k.toFixed(3)); e.style.pointerEvents = o[i] > .5 ? "" : "none"; });
    [en, ...af].forEach((e, i) => { const a = i ? (o[i - 1] - .5) * 2 : 1, z = i < o.length ? 1 - o[i] * 2.4 : 1; e.style.setProperty("--c", Math.max(0, Math.min(1, a, z)).toFixed(3)); });
    en.classList.toggle("passe", o[0] > .5);
  };
  addEventListener("scroll", () => { if (!prevu) { prevu = true; requestAnimationFrame(trace); } }, { passive: true }); addEventListener("resize", trace); trace();
  af.forEach((e, i) => e.addEventListener("focusin", () => { if (+e.style.getPropertyValue("--f") < .9) scrollTo(0, debut() + (i + .9) * pas()); }));
})();
/* en-tete sombre tant que l'entree est a l'ecran */
(() => {
  const en = document.getElementById("entree"), t = document.querySelector(".tete"); if (!en || !t || document.getElementById("scene")) return;
  const f = () => t.classList.toggle("nuit", !en.classList.contains("passe") && en.getBoundingClientRect().bottom > t.offsetHeight + 10);
  addEventListener("scroll", f, { passive: true }); addEventListener("resize", f); f();
})();
