// Les photos en volume : on gonfle la photo detouree et on la fait tourner. Sans bibliotheque.
{
const calme = matchMedia("(prefers-reduced-motion:reduce)").matches;
const VS = `attribute vec2 p;uniform sampler2D h;uniform vec2 r,e;uniform float g;uniform float t,s,o,f,z;varying vec2 u;varying vec3 n;varying float d;
float H(vec2 q){return texture2D(h,q).r;}
void main(){u=p;float a=H(p)*z;vec2 q=1./vec2(96.);float dx=(H(p+vec2(q.x,0.))-H(p-vec2(q.x,0.)))*z/(4.*q.x),dy=(H(p+vec2(0.,q.y))-H(p-vec2(0.,q.y)))*z/(4.*q.y);
vec3 v=vec3((p.x-.5)*2.,(.5-p.y)*2.,a*s);n=normalize(vec3(-dx*s,dy*s,1.)*s);
if(f>.5){float w=smoothstep(.36,.85,p.y);v.z+=w*(sin(t*1.5+p.x*5.+p.y*4.)*.085+sin(t*.9+p.y*7.)*.05);v.x+=w*sin(t*.8+p.y*3.)*.018;}
if(o>.5){v.z=-.42;v.xy+=vec2(.07,-.09);}
float cy=cos(r.x),sy=sin(r.x),cx=cos(r.y),sx=sin(r.y);
if(o<.5){v=vec3(cy*v.x+sy*v.z,v.y,-sy*v.x+cy*v.z);v=vec3(v.x,cx*v.y-sx*v.z,sx*v.y+cx*v.z);n=vec3(cy*n.x+sy*n.z,n.y,-sy*n.x+cy*n.z);n=vec3(n.x,cx*n.y-sx*n.z,sx*n.y+cx*n.z);}
else v.x*=mix(.35,1.,abs(cy));
d=v.z;float w=3.6-v.z;gl_Position=vec4(v.xy*e*3.6+vec2(g*w,0.),(-v.z*.2)*w,w);}`;
const FS = `precision highp float;uniform sampler2D c,b;uniform float o,f,s;varying vec2 u;varying vec3 n;varying float d;
void main(){if(o>.5){float a=texture2D(b,u).a;gl_FragColor=vec4(0.,0.,0.,a*.5);return;}
vec4 k=texture2D(c,u);if(f>.5){vec2 g=min(u,1.-u);gl_FragColor=vec4(k.rgb,1.)*(smoothstep(0.,.02,g.x)*smoothstep(0.,.05,g.y));return;}
if(k.a<.45)discard;vec3 m=normalize(n);float l=max(dot(m,normalize(vec3(-.55,.55,.75))),0.);
vec3 q=k.rgb/max(k.a,.01);q*=.62+.52*l;q+=pow(max(dot(m,normalize(vec3(-.35,.4,1.))),0.),26.)*.10*q;if(s<0.)q*=.42;gl_FragColor=vec4(q,1.)*smoothstep(.45,.7,k.a);}`;
let arret = null;
// angle maximum : au-dela, on verrait le dos, qu'aucune photo ne montre
const MAXI = .62;
// hauteur : plus on est loin du bord, plus c'est epais
function relief(img, plat) {
  const N = 128, k = document.createElement("canvas"); k.width = k.height = N; const x = k.getContext("2d", { willReadFrequently: true }); x.drawImage(img, 0, 0, N, N);
  const a = x.getImageData(0, 0, N, N), d = new Float32Array(N * N), D = a.data;
  for (let i = 0; i < N * N; i++) d[i] = (plat ? D[i * 4] - D[i * 4 + 2] > 45 : D[i * 4 + 3] > 120) ? 1e3 : 0;
  const v = (i, j, w) => { if (d[j] + w < d[i]) d[i] = d[j] + w; };
  for (let y = 1; y < N - 1; y++) for (let i = y * N + 1; i < y * N + N - 1; i++) { v(i, i - 1, 1); v(i, i - N, 1); v(i, i - N - 1, 1.41); v(i, i - N + 1, 1.41); }
  for (let y = N - 2; y; y--) for (let i = y * N + N - 2; i > y * N; i--) { v(i, i + 1, 1); v(i, i + N, 1); v(i, i + N + 1, 1.41); v(i, i + N - 1, 1.41); }
  let h = d.map(q => q > 500 ? 0 : Math.sqrt(q / 26));
  for (let r = 0; r < 5; r++) { const g = new Float32Array(N * N); for (let y = 1; y < N - 1; y++) for (let i = y * N + 1; i < y * N + N - 1; i++) g[i] = (h[i] * 4 + (h[i - 1] + h[i + 1] + h[i - N] + h[i + N]) * 2 + h[i - N - 1] + h[i - N + 1] + h[i + N - 1] + h[i + N + 1]) / 16; h = g; }
  h.forEach((q, i) => { D[i * 4] = Math.min(255, q * 200); D[i * 4 + 3] = 255; }); return a;
}
function ombre(img) { const k = document.createElement("canvas"); k.width = k.height = 128; const x = k.getContext("2d"), p = document.createElement("canvas"); p.width = p.height = 26; p.getContext("2d").drawImage(img, 2, 2, 22, 22); x.imageSmoothingQuality = "high"; x.drawImage(p, 0, 0, 128, 128); return k; }
function volume(boite, img, plat) {
  const toile = document.createElement("canvas"), g = toile.getContext("webgl", { alpha: true, antialias: true, premultipliedAlpha: true });
  if (!g || !g.getParameter(g.MAX_VERTEX_TEXTURE_IMAGE_UNITS)) return;
  const pr = g.createProgram();
  for (const [t, s] of [[g.VERTEX_SHADER, VS], [g.FRAGMENT_SHADER, FS]]) { const q = g.createShader(t); g.shaderSource(q, (t === g.VERTEX_SHADER ? "precision highp float;" : "") + s); g.compileShader(q); g.attachShader(pr, q); }
  g.linkProgram(pr); if (!g.getProgramParameter(pr, g.LINK_STATUS)) return; g.useProgram(pr);
  const N = 120, S = [], I = []; for (let y = 0; y <= N; y++) for (let x = 0; x <= N; x++) S.push(x / N, y / N);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const a = y * (N + 1) + x; I.push(a, a + 1, a + N + 1, a + 1, a + N + 2, a + N + 1); }
  g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array(S), g.STATIC_DRAW); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ELEMENT_ARRAY_BUFFER, new Uint16Array(I), g.STATIC_DRAW);
  g.enableVertexAttribArray(0); g.bindAttribLocation(pr, 0, "p"); g.vertexAttribPointer(g.getAttribLocation(pr, "p"), 2, g.FLOAT, false, 0, 0);
  const U = {}; for (const n of "h c b r e t s o f z g".split(" ")) U[n] = g.getUniformLocation(pr, n);
  g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
  [["c", img], ["h", relief(img, plat)], ["b", ombre(img)]].forEach(([n, q], i) => { g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, g.createTexture()); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, q); for (const [k, v] of [[g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, v); g.uniform1i(U[n], i); });
  g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); g.clearColor(0, 0, 0, 0); g.uniform1f(U.f, plat ? 1 : 0); g.uniform1f(U.z, plat ? .22 : .42);
  toile.className = "volume"; toile.setAttribute("aria-hidden", "true"); boite.append(toile);
  let vu = true, fini = false, id = 0, t0 = 0, x = 0, y = 0, vx = 0, vy = 0, prise = null, garde = 0;
  const taille = () => { const q = Math.min(devicePixelRatio || 1, 2), w = toile.clientWidth, h = toile.clientHeight; toile.width = w * q; toile.height = h * q; g.viewport(0, 0, w * q, h * q);
    const m = plat ? Math.min(w * 1.16, Math.max(w * 1.03, h * 1.85)) : Math.min(w, h) * .96; g.uniform2f(U.e, m / w, m / h); g.uniform1f(U.g, plat ? m / w - 1 : 0); };
  const trait = (s, o) => { g.uniform1f(U.s, s); g.uniform1f(U.o, o); g.drawElements(g.TRIANGLES, I.length, g.UNSIGNED_SHORT, 0); };
  function image(ms) {
    id = 0; if (fini) return; if (!toile.isConnected) return stop(); t0 = t0 || ms; const t = (ms - t0) / 1000, k = Math.min(1, t / 1.9), entree = plat ? 0 : (1 - k) ** 3 * -.95;
    if (!prise) { garde = Math.max(0, garde - 1 / 200); vx *= .94; x += vx; const m = garde > 0 ? .004 : .03; x += (0 - x) * m; y += (vy - y) * .05; }
    const lac = entree + x + Math.sin(t * .55) * (plat ? .10 : .24) * (prise ? 0 : 1 - Math.min(1, garde * 1.5));
    g.uniform2f(U.r, plat ? lac : MAXI * Math.tanh(lac / MAXI), y + Math.sin(t * .4) * .05); g.uniform1f(U.t, t);
    g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT); if (!plat) { g.depthMask(false); trait(1, 1); g.depthMask(true); trait(-.22, 0); } trait(1, 0);
    if (!boite.classList.contains("en3d")) boite.classList.add("en3d");
    if (vu && !document.hidden) id = requestAnimationFrame(image);
  }
  const lance = () => { if (!id && !fini && vu && !document.hidden) id = requestAnimationFrame(image); };
  const oeil = new IntersectionObserver(e => { vu = e[0].isIntersecting; lance(); }), cadre = new ResizeObserver(() => { taille(); lance(); });
  const bouge = e => { if (prise) { const dx = (e.clientX - prise) / boite.clientWidth; prise = e.clientX; x = Math.max(-1.3, Math.min(1.3, x + dx * 2.6)); vx = dx; } else if (e.pointerType === "mouse") { const b = boite.getBoundingClientRect(); vy = ((e.clientY - b.top) / b.height - .5) * .5; if (plat) x += (((e.clientX - b.left) / b.width - .5) * .6 - x) * .08; } };
  const lache = () => { if (prise) { prise = null; garde = 1; } };
  function stop() { fini = true; cancelAnimationFrame(id); oeil.disconnect(); cadre.disconnect(); removeEventListener("pointerup", lache); removeEventListener("pointercancel", lache); document.removeEventListener("visibilitychange", lance); g.getExtension("WEBGL_lose_context")?.loseContext(); toile.remove(); boite.classList.remove("en3d"); }
  toile.addEventListener("webglcontextlost", () => fini || stop());
  if (!plat) toile.addEventListener("pointerdown", e => { prise = e.clientX; boite.classList.add("touche"); try { toile.setPointerCapture(e.pointerId); } catch {} });
  boite.addEventListener("pointermove", bouge); boite.addEventListener("pointerleave", () => vy = 0); addEventListener("pointerup", lache); addEventListener("pointercancel", lache); document.addEventListener("visibilitychange", lance);
  oeil.observe(boite); cadre.observe(boite); return stop;
}
const pret = (img, f) => img.complete && img.naturalWidth ? f() : img.addEventListener("load", f, { once: true });
// appele a chaque changement de page
window.enVolume = () => {
  arret?.(); arret = null; if (calme) return;
  const b = document.querySelector("#vue:not([hidden]) .vis.objet") || document.querySelector("#home:not([hidden]) .entree>div:last-child"); if (!b) return;
  const i = b.querySelector("img"); pret(i, () => { if (b.isConnected && !arret && b.offsetParent) try { arret = volume(b, i, !b.matches(".objet")); } catch {} });
};
// les carreaux se retournent un par un
const carreaux = new IntersectionObserver(l => l.forEach(({ target: m, isIntersecting }) => { if (!isIntersecting) return; carreaux.unobserve(m);
  const c = innerWidth < 701 ? 72 : 120, n = Math.ceil(m.clientWidth / c / 2) * 2 + 1, l0 = m.clientWidth / 2 - n * c / 2; const f = document.createElement("div"); f.className = "volte";
  for (let i = 0; i < n; i++) { const s = document.createElement("i"); s.style.cssText = `left:${l0 + i * c}px;background-position:${-(l0 + i * c) + (m.clientWidth / 2 - c * 2)}px 0;animation-delay:${Math.abs(i - (n - 1) / 2) * 70}ms`; f.append(s); }
  m.classList.add("tourne"); m.append(f); setTimeout(() => { f.remove(); m.classList.remove("tourne"); }, 1000 + n * 35); }), { threshold: .4 });
window.enCarreaux = r => calme || r.querySelectorAll(".mur").forEach(m => carreaux.observe(m));
// photos qui se penchent sous la souris
if (!calme && matchMedia("(hover:hover)").matches) document.addEventListener("pointermove", e => { const p = e.target.closest?.(".carte .ph,.vis.bord"); document.querySelectorAll(".penche").forEach(q => { if (q !== p) { q.classList.remove("penche"); q.style.transform = ""; } }); if (!p) return; const b = p.getBoundingClientRect(), t = p.matches(".vis") ? p.firstElementChild : p; if (p === t) p.classList.add("penche"); t.style.transform = `perspective(900px) rotateY(${((e.clientX - b.left) / b.width - .5) * 14}deg) rotateX(${(.5 - (e.clientY - b.top) / b.height) * 10}deg)${p === t ? "" : " scale(1.12)"}`; });
}
