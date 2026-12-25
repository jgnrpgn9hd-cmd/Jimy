(() => {
  const calme = matchMedia("(prefers-reduced-motion: reduce)").matches, sc = document.getElementById("scene"), tete = document.querySelector(".tete");
  if (sc) {
    const d = [...sc.querySelectorAll(".sc-d")], bt = [...sc.querySelectorAll(".sc-n button")], n = d.length;
    const cadre = sc.querySelector(".sc-f");
    let prevu = false;
    const pas = () => (sc.offsetHeight - cadre.offsetHeight) / Math.max(1, n - 1);
    const debut = () => sc.getBoundingClientRect().top + scrollY - (parseFloat(getComputedStyle(cadre).top) || 0);
    const trace = () => {
      prevu = false;
      const p = Math.min(n - 1, Math.max(0, (scrollY - debut()) / pas())), pres = Math.round(p);
      d.forEach((e, i) => {
        const x = p - i, a = Math.abs(x), o = a < .3 ? 1 : a > .7 ? 0 : 1 - (a - .3) / .4;
        e.style.setProperty("--o", o.toFixed(3)); e.style.setProperty("--to", Math.max(0, Math.min(1, (.46 - a) / .16)).toFixed(3)); e.classList.toggle("on", o > 0); e.style.pointerEvents = i === pres ? "" : "none";
        if (!calme) { e.style.setProperty("--s", (1 + a * .07).toFixed(4)); e.style.setProperty("--t", (x * -70).toFixed(1) + "px"); }
      });
      bt.forEach((b, i) => i === pres ? b.setAttribute("aria-current", "true") : b.removeAttribute("aria-current"));
      if (tete) tete.classList.toggle("nuit", sc.getBoundingClientRect().bottom > tete.offsetHeight + 10);
    };
    const demande = () => { if (!prevu) { prevu = true; requestAnimationFrame(trace); } };
    addEventListener("scroll", demande, { passive: true }); addEventListener("resize", demande); trace();
    bt.forEach((b, i) => b.addEventListener("click", () => scrollTo({ top: debut() + i * pas(), behavior: calme ? "auto" : "smooth" })));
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
