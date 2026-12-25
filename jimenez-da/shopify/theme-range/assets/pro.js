/* entree : trois annonces, puis l'accroche, puis les photos se relaient deux tours */
(() => {
  const en = document.getElementById("entree"); if (!en) return;
  const tous = s => [...en.querySelectorAll(s)], d = tous(".en-d"), n = tous(".en-n a"), b = tous(".en-b a"), m = tous(".en-m span");
  const calme = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let i = 0, vus = 0, t;
  const va = k => { i = k; [d, n, b, m].forEach(l => l.forEach((e, j) => e.classList.toggle("on", j === k))); en.style.background = d[k].dataset.fond; };
  const relais = () => { t = setInterval(() => { if (document.hidden) return; va((i + 1) % d.length); if (++vus >= d.length * 2) clearInterval(t); }, 4500); };
  const fin = () => { clearInterval(t); if (!en.classList.contains("intro")) return; en.classList.remove("intro"); try { sessionStorage.setItem("entree", "1"); } catch (e) {} };
  if (en.classList.contains("intro")) {
    const go = () => { t = setInterval(() => { if (i < d.length - 1) va(i + 1); else { fin(); va(0); relais(); } }, 1350); };
    const im = d[0].querySelector("img"); im && im.decode ? im.decode().then(go, go) : go();
  } else if (!calme) relais();
  n.forEach((a, k) => { const f = () => { fin(); va(k); }; a.addEventListener("mouseenter", f); a.addEventListener("focus", f); });
})();
