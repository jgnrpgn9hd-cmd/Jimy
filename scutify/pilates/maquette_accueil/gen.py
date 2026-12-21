# Génère les pages de la maquette VAURE (hors accueil) avec en-tête, pied de page,
# menu mobile et panier latéral communs. Lancer : python3 gen.py
import re, html
A = '../shopify/assets/'
# accueil : on repart de la version complète (avant la mise en page « luxe »), voir le dernier bloc
import os as _os, shutil as _sh
if _os.path.exists('accueil.base.htm'): _sh.copyfile('accueil.base.htm','index.html')
PA_HTML = '''<div class="pa" id="pa" role="dialog" aria-modal="true" aria-label="Votre panier"><div class="vo2" data-close></div><div class="pn">
  <header><b>Votre panier<span class="cnt"></span></b><button class="x" data-close aria-label="Fermer le panier">×</button></header>
  <div class="ok" hidden role="status">Ajouté à votre panier.</div>
  <div class="li" data-lignes></div>
  <div class="vide" data-vide><p>Votre panier est vide pour le moment.</p><a class="lien" href="collection.html">Voir la collection</a></div>
  <footer data-pied><div class="tt"><span>Sous-total</span><span class="st">0 €</span></div><small>Livraison calculée à l'étape suivante.</small><a class="btn" href="commande.html">Commander</a><a class="lien pa-vp" href="panier.html">Voir le panier</a><ul class="rass"><li>Livraison suivie</li><li>30 jours pour changer d'avis</li><li>Sans abonnement</li></ul></footer>
</div></div>
'''
BASE = open('base.css').read()
PROD = open('prod.css').read()
MCSS = open('motion.css').read()
MJS = '<script>'+open('motion.js').read()+'</script>\n'
MHEAD = '<script>document.documentElement.classList.add("mo")</script>'
LOGO = open('logo_inline.svg').read()
FAV = 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 1000 1000%22 role=%22img%22 aria-label=%22VAURE%22%3E%3Crect width=%221000%22 height=%221000%22 rx=%22220.0%22 fill=%22%231E1712%22/%3E%3Cg fill=%22%23FFFFFF%22%3E%3Crect x=%22389.6%22 y=%22270.0%22 width=%22257.6%22 height=%2264.2%22/%3E%3Crect x=%22389.6%22 y=%22467.9%22 width=%22180.3%22 height=%2264.2%22/%3E%3Crect x=%22389.6%22 y=%22665.8%22 width=%22257.6%22 height=%2264.2%22/%3E%3C/g%3E%3C/svg%3E'

EXTRA = '''
/* logo */
.logo .lg{display:block;height:20px;width:auto}
.ft .logo .lg{height:26px}
.ft{--logoE:#9CCBCE}
@media (max-width:900px){.logo .lg{height:16px}.home .hd{--logoE:#BFE0E2}}

/* commun pages intérieures */
.hd.so{position:sticky;top:0;background:var(--neige);color:var(--choco);border-bottom:1px solid var(--beige)}
.hd .ic a,.hd .ic button{background:none;border:0;color:inherit;font:inherit;letter-spacing:inherit;text-transform:inherit;cursor:pointer;display:flex}
.hd .ic .burg{display:none}
@media (max-width:900px){.hd .ic .burg{display:flex}}
.hd nav a{position:relative}
.hd nav a:after{content:"";position:absolute;left:0;right:100%;bottom:-6px;height:1px;background:currentColor;transition:right .35s}
.hd nav a:hover:after,.hd nav a.on:after{right:0}
.ph1{padding:90px 0 60px;text-align:center}
.ph1 h1{font-size:clamp(46px,6vw,84px)}
.ph1 p{max-width:34em;margin:20px auto 0;color:var(--doux);font-size:17px}
.fil{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--doux);padding:26px 0}
/* menu mobile */
.mm{position:fixed;inset:0;z-index:20;visibility:hidden}
.mm .vo2{position:absolute;inset:0;background:rgba(12,38,45,.35);opacity:0;transition:opacity .4s}
.mm .pn{position:absolute;top:0;left:0;bottom:0;width:min(88vw,420px);background:var(--neige);transform:translateX(-100%);transition:transform .45s cubic-bezier(.2,.7,.2,1);padding:24px 24px 30px;display:flex;flex-direction:column}
.mm.on{visibility:visible}.mm.on .vo2{opacity:1}.mm.on .pn{transform:none}
.mm .x{align-self:flex-end;background:none;border:0;font-size:28px;color:var(--choco);cursor:pointer;line-height:1}
.mm nav{display:flex;flex-direction:column;margin-top:20px}
.mm nav a{font-family:var(--serif);font-size:36px;color:var(--choco);padding:8px 0;opacity:0;transform:translateY(10px);transition:opacity .4s,transform .4s}
.mm.on nav a{opacity:1;transform:none}
.mm.on nav a:nth-child(2){transition-delay:.05s}.mm.on nav a:nth-child(3){transition-delay:.1s}.mm.on nav a:nth-child(4){transition-delay:.15s}
.mm .card{margin-top:auto;display:grid;grid-template-columns:90px 1fr;gap:14px;align-items:center;background:var(--creme);padding:12px}
.mm .card img{aspect-ratio:1;background:#FAFAFA}
.mm .card b{font-family:var(--serif);font-weight:400;font-size:20px;color:var(--choco);display:block}
.mm .card span{font-size:13px;color:var(--doux)}
.mm .pt{display:flex;gap:18px;font-size:13px;color:var(--doux);margin-top:18px}
/* panier latéral */
.pa{position:fixed;inset:0;z-index:20;visibility:hidden}
.pa .vo2{position:absolute;inset:0;background:rgba(12,38,45,.35);opacity:0;transition:opacity .4s}
.pa .pn{position:absolute;top:0;right:0;bottom:0;width:min(92vw,440px);background:var(--neige);transform:translateX(100%);transition:transform .45s cubic-bezier(.2,.7,.2,1);display:flex;flex-direction:column}
.pa.on{visibility:visible}.pa.on .vo2{opacity:1}.pa.on .pn{transform:none}
.pa header{display:flex;justify-content:space-between;align-items:center;padding:22px 24px;border-bottom:1px solid var(--beige)}
.pa header b{font-family:var(--serif);font-weight:400;font-size:28px;color:var(--choco)}
.pa .x{background:none;border:0;font-size:28px;color:var(--choco);cursor:pointer;line-height:1}
.pa .ok{background:var(--creme);color:var(--choco);font-size:14px;padding:12px 24px}
.pa .li{flex:1;overflow:auto;padding:8px 24px}
.pa .it{display:grid;grid-template-columns:84px 1fr auto;gap:14px;align-items:start;padding:16px 0;border-bottom:1px solid var(--beige)}
.pa .it img{aspect-ratio:1;background:#FAFAFA}
.pa .it b{font-family:var(--serif);font-weight:400;font-size:20px;color:var(--choco);display:block;line-height:1.1}
.pa .it small{display:block;color:var(--doux);font-size:13px;margin-top:2px}
.pa .it .lt{color:var(--choco);font-size:15px;white-space:nowrap}
.pa .bas2{display:flex;align-items:center;gap:16px;margin-top:10px}
.q2{display:inline-flex;align-items:center;border:1px solid var(--beige);font-size:14px}
.q2 button{background:none;border:0;width:32px;height:32px;color:var(--choco);font-size:16px;cursor:pointer}
.q2 span{min-width:22px;text-align:center}
.rm{background:none;border:0;color:var(--doux);font-size:13px;text-decoration:underline;text-underline-offset:3px;cursor:pointer;padding:0;font-family:inherit;font-weight:300}
.rm:hover{color:var(--choco)}
.pa .vide{flex:1;padding:40px 24px;color:var(--doux)}
.pa .vide p{margin-bottom:18px}
.pa footer{border-top:1px solid var(--beige);padding:20px 24px 24px}
.pa footer .tt{display:flex;justify-content:space-between;font-size:16px;color:var(--choco);margin-bottom:4px}
.pa footer small{display:block;color:var(--doux);font-size:13px;margin-bottom:16px}
.pa footer .btn{width:100%;justify-content:center}
.pa .rass{list-style:none;display:flex;flex-wrap:wrap;gap:4px 16px;margin-top:14px;font-size:12.5px;color:var(--doux)}
.pa .cnt{font-family:var(--sans);font-size:14px;color:var(--doux);margin-left:6px}
/* collection */
.flt{display:flex;justify-content:space-between;align-items:center;gap:20px;border-top:1px solid var(--beige);border-bottom:1px solid var(--beige);padding:14px 0;margin-bottom:40px}
.chips{display:flex;gap:8px;flex-wrap:wrap}
.chips button{background:none;border:1px solid var(--beige);font:inherit;font-size:13px;letter-spacing:.08em;padding:9px 16px;color:var(--choco);cursor:pointer;transition:background .3s,border-color .3s}
.chips button.on{background:var(--choco);border-color:var(--choco);color:var(--neige)}
.flt .nbp{font-size:13px;letter-spacing:.06em;color:var(--doux)}
.flt select{font:inherit;font-size:13px;color:var(--choco);border:0;background:none;letter-spacing:.06em}
.gui{background:var(--creme);padding:110px 0 120px}
.gui .gtp{display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap;margin-bottom:50px}
.gui .gtp p{color:var(--doux);max-width:30em}
.gui .g3{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.gui .c{background:var(--neige);padding:34px 30px 30px;display:flex;flex-direction:column;color:var(--txt)}
.gui .c h3{font-size:30px;margin-bottom:12px}
.gui .c p{color:var(--doux);font-size:15px;margin-bottom:24px}
.gui .c .im{display:flex;gap:10px;margin-top:auto;margin-bottom:22px}
.gui .c .im img{width:96px;height:96px;background:#FAFAFA}
.gui .c .lien{align-self:flex-start;color:var(--choco)}
.gui .gst{font-size:clamp(30px,3vw,42px);margin:90px 0 26px;scroll-margin-top:110px}
.gui .tab{background:var(--neige)}
.gui .tr{display:grid;grid-template-columns:1.2fr 1.6fr 1.5fr 1.1fr .7fr;gap:24px;align-items:center;padding:18px 24px;border-bottom:1px solid var(--beige);font-size:15px;color:var(--doux)}
.gui a.tr:hover{background:#FBFDFD}
.gui .th{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--doux);padding-top:20px;padding-bottom:16px}
.gui .nm{display:flex;align-items:center;gap:14px}
.gui .nm img{width:56px;height:56px;background:#FAFAFA;flex:none}
.gui .nm b{font-family:var(--serif);font-weight:400;font-size:21px;color:var(--choco);line-height:1.1}
.gui .px{color:var(--choco);white-space:nowrap}
.gui .rep{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 40px}
.gui .r{border-top:1px solid var(--beige);padding:24px 0 28px}
.gui .r b{display:block;font-family:var(--serif);font-weight:400;font-size:24px;color:var(--choco);margin-bottom:8px}
.gui .r p{color:var(--doux);font-size:15px;margin-bottom:12px}
.gui .r .lien{color:var(--choco)}
.cgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:28px 22px;padding-bottom:120px}
.cgrid .pc.hide{display:none}
.cgrid .pc .im{aspect-ratio:4/5}
.tg2{position:absolute;top:12px;left:12px;background:var(--neige);color:var(--choco);font-size:11px;letter-spacing:.14em;text-transform:uppercase;padding:6px 10px;z-index:2}
/* texte long */
.tx2{max-width:720px;margin:0 auto;padding:0 0 120px;font-size:17px}
.tx2 h2{font-size:34px;margin:50px 0 14px}
.tx2 h3{font-family:var(--sans);font-size:17px;font-weight:400;color:var(--choco);margin:26px 0 6px}
.tx2 p,.tx2 li{margin-bottom:12px}
.tx2 ol{padding-left:22px}
.tx2 a{border-bottom:1px solid var(--bois)}
.tx2 em{color:var(--doux)}
.tx2 .enc{background:var(--creme);padding:26px 28px;margin-top:40px;display:flex;justify-content:space-between;align-items:center;gap:20px}
.tx2 .enc b{font-family:var(--serif);font-weight:400;font-size:24px;color:var(--choco)}
/* FAQ */
.fq{max-width:820px;margin:0 auto;padding-bottom:120px}
.fq h2{font-size:30px;margin:46px 0 6px}
/* histoire */
.hi{padding-bottom:120px}
.hi .bl{display:grid;grid-template-columns:1fr 1fr;gap:80px;align-items:center;margin-bottom:110px}
.hi .bl:nth-child(even) .ph{order:2}
.hi .ph{aspect-ratio:4/5;overflow:hidden}
.hi h2{font-size:clamp(34px,3.6vw,50px);margin-bottom:20px}
.hi p{font-size:17px;max-width:30em;margin-bottom:14px}
.hi blockquote{font-family:var(--serif);font-size:clamp(28px,3vw,42px);line-height:1.2;color:var(--choco);text-align:center;max-width:22em;margin:0 auto 110px}
.hi blockquote cite{display:block;font-family:var(--sans);font-style:normal;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--doux);margin-top:20px}
.hi ul.pr2{list-style:none;border-top:1px solid var(--beige);max-width:30em}
.hi ul.pr2 li{padding:14px 0;border-bottom:1px solid var(--beige);font-size:16px}
/* journal */
.jl .une{display:grid;grid-template-columns:1.3fr 1fr;gap:60px;align-items:center;margin-bottom:80px}
.jl .une .ph{aspect-ratio:4/3;overflow:hidden}
.jl .une .ph img{object-position:center 75%}
.jl .une h2{font-size:clamp(34px,3.4vw,48px);margin:10px 0 16px}
.jl .une p{color:var(--doux);margin-bottom:24px}
.jl .gr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:30px;padding-bottom:120px}
.jl .ar2 .ph{aspect-ratio:4/3;overflow:hidden;margin-bottom:18px}
.jl .ar2 .ph img,.jl .une .ph img{transition:transform .8s}
.jl .ar2:hover .ph img,.jl .une:hover .ph img{transform:scale(1.04)}
.jl .ar2 h3{font-size:26px;margin:6px 0 8px}
.jl .ar2 p{color:var(--doux);font-size:15px}
.mt{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#287A80}
.art .cv{aspect-ratio:16/7;overflow:hidden;margin-bottom:60px}
/* panier page */
.cp2{display:grid;grid-template-columns:1.5fr 1fr;gap:60px;padding-bottom:120px;align-items:start}
.cp2 table{width:100%;border-collapse:collapse}
.cp2 th{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--doux);font-weight:300;text-align:left;padding-bottom:14px;border-bottom:1px solid var(--beige)}
.cp2 td{padding:24px 0;border-bottom:1px solid var(--beige);vertical-align:middle}
.cp2 .pr3{display:flex;gap:18px;align-items:center}
.cp2 .pr3 img{width:96px;height:96px;background:#FAFAFA}
.cp2 .pr3 b{font-family:var(--serif);font-weight:400;font-size:22px;color:var(--choco);display:block}
.cp2 .pr3 small{color:var(--doux)}
.cp2 .rs{background:var(--creme);padding:30px;position:sticky;top:110px}
.cp2 .rs .tt{display:flex;justify-content:space-between;font-size:17px;color:var(--choco);padding:10px 0}
.cp2 .rs small{display:block;color:var(--doux);font-size:13px;margin:4px 0 22px}
.cp2 .rs .btn{width:100%;justify-content:center}
.cp2 td.lt{text-align:right;color:var(--choco);white-space:nowrap}
.cp2 .pr3 small{display:block}
.cp2 .pr3 .rm{margin-top:8px}
.cp2 .q2 button{width:40px;height:44px}
.pvide{padding:10px 0 120px;color:var(--doux);font-size:17px}
.pvide p{margin-bottom:24px}
.ctok{background:var(--creme);padding:40px}.ctok h2{font-size:clamp(32px,3.4vw,44px);margin-bottom:14px}.ctok p{color:var(--doux)}
.sr input::-webkit-search-cancel-button{display:none}
.sr button{font-family:var(--sans);font-weight:400}
.sug2{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px;margin:-10px 0 26px}
.sug2 span{font-size:13px;color:var(--doux);margin-right:6px}
.sug2 button{background:none;border:1px solid var(--beige);color:var(--txt);padding:6px 14px;font-size:14px;border-radius:40px;cursor:pointer;font-family:inherit;font-weight:300}
.sug2 button:hover{border-color:var(--choco)}
.nbr{text-align:center;color:var(--doux);margin-bottom:40px}
.srv{text-align:center;color:var(--doux);padding:20px 0 100px}.srv a{color:var(--choco);text-decoration:underline}
.cp2 .rs ul{list-style:none;margin-top:22px;font-size:14px;color:var(--doux);display:grid;gap:6px}
.cp2 .rs li:before{content:"—";margin-right:10px;color:var(--bois)}
/* avis */
.av{padding:110px 0;border-top:1px solid var(--beige)}
.av .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:80px;align-items:start}
.av h2{font-size:clamp(34px,3.6vw,52px);margin:10px 0 16px}
.av .sc{display:flex;align-items:center;gap:14px;margin-top:8px;color:var(--doux);font-size:15px}
.av .st5{letter-spacing:4px;font-size:20px;color:var(--beige)}
.av .vide{background:var(--creme);padding:44px}
.av .vide h3{font-size:28px;margin-bottom:10px}
.av .vide p{color:var(--doux);font-size:15px;margin-bottom:22px}
.av details summary{list-style:none;cursor:pointer;display:inline-flex}
.av details summary::-webkit-details-marker{display:none}
.av details[open] summary{margin-bottom:26px}
.av .fm .not{display:flex;gap:6px}.av .fm .not button{font-size:24px;background:none;border:0;color:var(--beige);cursor:pointer;padding:0 2px}
.av .fm .not button.on{color:var(--choco)}
.av .ok{display:none;color:var(--choco);font-size:15px;margin-top:6px}
@media (max-width:900px){.av{padding:70px 0}.av .w{grid-template-columns:1fr;gap:30px}.av .vide{padding:28px 22px}}
.av .ex{display:inline-block;font-size:11px;letter-spacing:.12em;text-transform:uppercase;background:#E3EDEE;color:#174E5C;padding:5px 10px;margin-top:18px}
.av .ls{display:grid;gap:0;border-top:1px solid var(--beige)}
.av .rv1{padding:26px 0;border-bottom:1px solid var(--beige)}
.av .rv1 .h{display:flex;justify-content:space-between;gap:12px;align-items:baseline;flex-wrap:wrap}
.av .rv1 .n{color:var(--choco);font-size:15px}.av .rv1 .n small{color:var(--doux);margin-left:8px;font-size:13px}
.av .rv1 .e{color:var(--choco);letter-spacing:2px;font-size:15px}
.av .rv1 h3{font-size:22px;margin:10px 0 6px}
.av .rv1 p{color:var(--doux);font-size:15px;margin:0}
.av .dis{display:grid;gap:6px;margin:22px 0 26px;max-width:320px}
.av .dl{display:grid;grid-template-columns:34px 1fr 20px;gap:10px;align-items:center;font-size:13px;color:var(--doux)}
.av .dl i{height:6px;background:var(--beige);display:block}.av .dl i b{display:block;height:100%;background:var(--choco)}
.av .vrf{margin-top:34px;border-top:1px solid var(--beige);padding-top:22px}
.av .vrf .vt{font-family:var(--serif);font-size:22px;color:var(--choco);margin-bottom:10px}
.av .vrf ul{list-style:none;display:grid;gap:8px;font-size:14px;color:var(--doux)}
.av .vrf li{padding-left:22px;position:relative}.av .vrf li:before{content:"";position:absolute;left:0;top:9px;width:12px;height:1.5px;background:var(--bois)}
.av .ok2{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#287A80;margin-top:6px}
.av .ok2 svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:1.4}
.av .aide{display:block;font-size:12.5px;color:var(--doux);margin-top:6px}
.av .err{color:#5A3E2B;font-size:14px}
.av .ok3{background:var(--creme);color:var(--choco);padding:22px 24px;font-size:15px}
.av .ecr{margin-top:30px;scroll-margin-top:100px}

.cpt{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:60px;padding-bottom:120px;align-items:start}
.cpt .bx{background:var(--creme);padding:44px}
.cpt h2{font-size:clamp(30px,3vw,42px);margin:8px 0 14px}
.cpt .bx>p{color:var(--doux);font-size:15px}
.cpt .so2{display:grid;gap:12px;margin:26px 0 18px}
.cpt .so2 button{display:flex;align-items:center;justify-content:center;gap:12px;height:52px;border:1px solid var(--choco);background:#fff;color:var(--choco);font:inherit;font-size:15px;cursor:pointer}
.cpt .so2 button svg{width:20px;height:20px}
.cpt .ou{display:flex;align-items:center;gap:14px;color:var(--doux);font-size:13px;margin:8px 0 18px}.cpt .ou:before,.cpt .ou:after{content:"";flex:1;height:1px;background:var(--beige)}
.cpt .fm .btn{width:100%;justify-content:center}
.cpt small{display:block;color:var(--doux);font-size:13px;margin-top:14px}
.cpt .ex{display:inline-block;font-size:11px;letter-spacing:.12em;text-transform:uppercase;background:#E3EDEE;color:#174E5C;padding:5px 10px}
.cpt .cmd{border:1px solid var(--beige);padding:30px;margin-top:18px}
.cpt .cmd .h{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;color:var(--choco)}
.cpt .cmd .h small{margin:0}
.cpt .cmd .it{display:flex;gap:16px;align-items:center;margin:22px 0}
.cpt .cmd .it img{width:72px;height:72px;object-fit:cover}
.cpt .stp{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:10px 0 22px}
.cpt .stp span{border-top:3px solid var(--beige);padding-top:10px;font-size:13px;color:var(--doux)}
.cpt .stp span.on{border-color:var(--choco);color:var(--choco)}
.cpt .cmd .btn{width:100%;justify-content:center}
.cpt ul{list-style:none;margin-top:26px;display:grid;gap:10px;color:var(--doux);font-size:15px}.cpt li:before{content:"—";margin-right:10px;color:var(--bois)}
@media (max-width:900px){.cpt{grid-template-columns:1fr;gap:30px;padding-bottom:70px}.cpt .bx{padding:28px 22px}.cpt .cmd{padding:22px}.cpt .stp{grid-template-columns:repeat(2,minmax(0,1fr))}}
.bas .lgl{display:flex;gap:22px;flex-wrap:wrap}
/* contact */
.ct2{display:grid;grid-template-columns:1fr 1.2fr;gap:80px;padding-bottom:120px}
.ct2 .ph{aspect-ratio:4/5;overflow:hidden}
.ct2 .cph{aspect-ratio:5/4}.ct2 .cph img{width:100%;height:100%;object-fit:cover}.ct2 .cph+.ph0{align-self:auto}
.fm{display:grid;gap:18px}
.fm label{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--doux);display:grid;gap:8px}
.fm input,.fm textarea,.fm select{font:inherit;font-size:16px;color:var(--txt);border:0;border-bottom:1px solid var(--choco);background:transparent;padding:10px 2px;outline:none;letter-spacing:0;text-transform:none}
.fm textarea{min-height:130px;resize:vertical;border:1px solid var(--beige);padding:12px}
.fm .btn{justify-self:start;border:0;cursor:pointer;font-family:var(--sans)}
.ct2 .li2{margin-top:40px;border-top:1px solid var(--beige)}
.ct2 .li2 a{display:flex;justify-content:space-between;padding:16px 0;border-bottom:1px solid var(--beige);color:var(--choco)}
/* recherche / 404 */
.sr{max-width:640px;margin:0 auto 50px;display:flex;border-bottom:1px solid var(--choco)}
.sr input{flex:1;font:inherit;font-size:20px;border:0;background:none;padding:14px 2px;outline:none;color:var(--txt)}
.e404{min-height:70vh;display:grid;grid-template-columns:1fr 1fr}
.e404 .tx3{display:flex;flex-direction:column;justify-content:center;padding:60px max(40px,calc((100vw - 1320px)/2 + 40px))}
.e404 .tx3 .n{font-family:var(--serif);font-size:130px;line-height:1;color:var(--bois)}
.e404 .tx3 h1{font-size:52px;margin:10px 0 18px}
.e404 .tx3 p{color:var(--doux);margin-bottom:30px;max-width:24em}
.e404 .ph{overflow:hidden}

/* sans photo (une image n'apparaît qu'une fois sur le site) */
.ed.ed0 .w{grid-template-columns:1fr;text-align:center;max-width:760px}
.ed.ed0 p{margin:22px auto 0}
.hi .bl0{grid-template-columns:1fr;max-width:760px;margin-left:auto;margin-right:auto}
.ty0{background:var(--creme);display:flex;align-items:flex-end;padding:26px 30px;border-top:3px solid var(--choco)}
.ty0 span{font-family:var(--serif);font-size:110px;line-height:.8;color:var(--choco)}
.jl .une .ty0 span{font-size:200px}
.ph0{background:var(--creme);padding:50px;align-self:start}
.ph0 h2{font-size:clamp(34px,3.4vw,48px);margin-bottom:18px}
.ph0 p{color:var(--doux);font-size:16px}
.e404{grid-template-columns:1fr;text-align:center}
.e404 .tx3{align-items:center}.e404 .tx3 .btn{align-self:center!important}
@media (max-width:900px){.ph0{padding:30px 22px}.ty0 span{font-size:80px}.jl .une .ty0 span{font-size:130px}}
@media (max-width:900px){
  .ph1{padding:50px 0 34px}
  .flt{flex-direction:column;align-items:flex-start}
  .gui{padding:70px 0 80px}.gui .g3,.gui .rep{grid-template-columns:1fr}.gui .gst{margin-top:60px}
  .gui .th{display:none}.gui .tr{grid-template-columns:1fr;gap:6px;padding:20px}
  .gui .tr span[data-l]:before{content:attr(data-l)" : ";color:var(--txt)}
  .gui .nm{margin-bottom:6px}
  .cgrid{grid-template-columns:1fr 1fr;gap:22px 14px;padding-bottom:70px}
  .tx2{padding-bottom:70px;font-size:16px}
  .hi .bl{grid-template-columns:1fr;gap:28px;margin-bottom:64px}.hi .bl:nth-child(even) .ph{order:0}.hi .ph{aspect-ratio:4/3}
  .hi blockquote{margin-bottom:64px}
  .hi{padding-bottom:70px}
  .tx2 .enc{flex-direction:column;align-items:flex-start}
  .jl .une{grid-template-columns:1fr;gap:24px;margin-bottom:50px}.jl .gr{grid-template-columns:1fr;gap:40px;padding-bottom:70px}
  .art .cv{aspect-ratio:4/3;margin:0 -20px 36px}
  .cp2{grid-template-columns:1fr;gap:30px}.cp2 thead{display:none}.cp2 td{padding:0;border:0}.cp2 tr{display:grid;grid-template-columns:1fr auto;align-items:center;row-gap:14px;padding:20px 0;border-bottom:1px solid var(--beige)}.cp2 td:first-child{grid-column:1/-1}.cp2 .pr3 img{width:84px;height:84px}
  .ct2{grid-template-columns:1fr;gap:36px}.ct2 .ph{aspect-ratio:4/3}
  .e404{grid-template-columns:1fr}.e404 .ph{height:300px}.e404 .tx3{padding:50px 20px}
}
'''

PRODUITS = [
  dict(h='cercle', nom='Le cercle', ph='vaure-photo-piece-cercle.webp', d='38 cm, deux poignées', prix='39 €', type='acc',
       ey='Accessoire de Pilates au sol', lead="Un cercle avec une poignée de chaque côté, à serrer entre les mains, les genoux ou les chevilles.",
       car=[('Diamètre','38 cm'),('Poignées','2')]),
  dict(h='bandes', nom='Les 3 bandes', ph='vaure-photo-piece-bandes.webp', d='Légère, moyenne, forte', prix='32 €', type='acc',
       ey='Accessoire de Pilates au sol', lead="Trois bandes élastiques de résistances différentes. Vous commencez par la légère, puis vous passez à la suivante quand c'est le moment.",
       car=[('Contenu','Lot de 3'),('Résistances','Légère, moyenne, forte')]),
  dict(h='brique', nom='La brique', ph='vaure-photo-piece-brique.webp', d='22,8 × 15,2 × 7,2 cm, 180 g', prix='29 €', type='acc',
       ey='Accessoire de Pilates au sol', lead="Une brique légère pour vous caler et bien vous placer pendant les exercices, ou pour rendre un mouvement plus accessible.",
       car=[('Dimensions','22,8 × 15,2 × 7,2 cm'),('Poids','180 g')]),
  dict(h='ballon', nom='Le petit ballon', ph='vaure-photo-piece-ballon.webp', d='25 cm, tube de gonflage inclus', prix='25 €', type='acc',
       ey='Accessoire de Pilates au sol', lead="Un petit ballon à glisser sous le dos, entre les genoux ou sous les mains. Il est livré avec son tube de gonflage.",
       car=[('Diamètre','25 cm'),('Inclus','Tube de gonflage')]),
  dict(h='anneau', nom="L'anneau", ph='vaure-piece-anneau-5lb-grisvert.webp', d='5, 8, 10 ou 15 lb, trois coloris', prix='99 €', prix_carte='À partir de 99 €', type='acc', genre='il',
       ey='Accessoire de Pilates', lead="Un anneau à tenir à deux mains pendant les exercices. Quatre niveaux, de 5 à 15 lb, et trois coloris.",
       img='vaure-piece-anneau-{t}-{c}.webp', coloris=[('Gris-vert', '#B5D3CF', 'grisvert'), ('Beige', '#E4DDCB', 'beige'), ('Noir', '#1d1d1f', 'noir')], tailles=[('5 lb',99,'5lb'),('8 lb',109,'8lb'),('10 lb',129,'10lb'),('15 lb',149,'15lb')], tlab='Niveau', aide="Première fois avec un anneau de ce type ? Commencez par 5 lb.",
       car=[('Niveaux','5, 8, 10 ou 15 lb'),('Coloris','Noir, gris-vert, beige')]),
  dict(h='poids', nom='Les poids', ph='vaure-piece-poids-1kg-beige.webp', d='La paire, de 1 à 2,5 kg chacun', prix='49 €', prix_carte='À partir de 49 €', type='acc', genre='ils',
       ey='Accessoire de Pilates', lead="Deux poids de même valeur, de 1 à 2,5 kg chacun, à tenir en main pendant les exercices de bras.",
       img='vaure-piece-poids-{t}-{c}.webp', coloris=[('Beige', '#E4DDCB', 'beige'), ('Gris-vert', '#B5D3CF', 'grisvert'), ('Noir', '#1d1d1f', 'noir')], tailles=[('1 kg',49,'1kg'),('1,5 kg',55,'15kg'),('2 kg',65,'2kg'),('2,5 kg',75,'25kg')], tlab='Poids', aide="En Pilates, on reste léger : commencez par 1 kg, passez à 1,5 kg quand le geste devient facile.",
       car=[('Contenu','La paire'),('Poids','1 ; 1,5 ; 2 ou 2,5 kg chacun')]),
  dict(h='bracelets', nom='Les bracelets lestés', ph='vaure-piece-bracelets-blanc.webp', d='La paire, 450 g chacun', prix='59 €', type='acc', genre='ils',
       ey='Accessoire de Pilates', lead="Deux bracelets de 450 g à enrouler autour des poignets ou des chevilles. Vos mains restent libres.",
       img='vaure-piece-bracelets-{c}.webp', coloris=[('Blanc','#EEEAE2','blanc'),('Thé au lait','#A89482','thelait')],
       car=[('Contenu','La paire'),('Poids','450 g chacun'),('Coloris','Blanc, thé au lait')]),
  dict(h='barre', nom='La barre ondulée', ph='vaure-piece-barre-15kg-grisvert.webp', d='15 kg ou 25 kg, trois coloris', prix='159 €', prix_carte='À partir de 159 €', type='acc', genre='elle',
       ey='Accessoire de Pilates', lead="Une barre lestée à la forme ondulée, à tenir à deux mains. Deux poids, 15 kg et 25 kg, et trois coloris.",
       img='vaure-piece-barre-{t}-{c}.webp', coloris=[('Gris-vert', '#B5D3CF', 'grisvert'), ('Beige', '#E4DDCB', 'beige'), ('Noir', '#1d1d1f', 'noir')], tailles=[('15 kg',159,'15kg'),('25 kg',229,'25kg')], tlab='Poids',
       car=[('Poids','15 kg ou 25 kg'),('Coloris','Noir, gris-vert, beige')]),
  dict(h='tapis', nom='Le tapis', ph='vaure-piece-tapis-beige.webp', d="183 × 68 cm, 5 mm d'épaisseur", prix='89 €', type='acc', genre='il',
       ey='Accessoire de Pilates', lead="Un tapis de 183 × 68 cm et 5 mm d'épaisseur, pour les exercices au sol. Trois coloris.",
       img='vaure-piece-tapis-{c}.webp', coloris=[('Beige','#EDE4D8','beige'),('Blanc','#ECECEC','blanc'),('Bleu menthe','#94C1CB','menthe')],
       car=[('Dimensions','183 × 68 cm'),('Épaisseur','5 mm'),('Coloris','Beige, blanc, bleu menthe')]),
  dict(h='tapisepais', nom='Le tapis épais', ph='vaure-piece-tapisepais-brume.webp', d='183 × 61 cm, 6 ou 8 mm', prix='69 €', prix_carte='69 €', type='acc', genre='il',
       ey='Accessoire de Pilates', lead="Un tapis plus épais, 6 ou 8 mm : plus de confort sous les genoux et le dos. 183 × 61 cm, quatre coloris.",
       img='vaure-piece-tapisepais-{c}.webp', coloris=[('Bleu brume','#A1BBCB','brume'),('Bleu profond','#4E73A4','marine'),('Gris','#9C9C9C','gris'),('Noir','#474747','noir')],
       tailles=[('6 mm',69,'6mm'),('8 mm',69,'8mm')], tlab='Épaisseur', aide="Le 8 mm est plus moelleux sous les genoux. Le 6 mm est plus stable debout.",
       car=[('Dimensions','183 × 61 cm'),('Épaisseur','6 ou 8 mm'),('Matière','TPE'),('Coloris','Bleu brume, bleu profond, gris, noir')]),
  dict(h='rouleau', nom='Le rouleau', ph='vaure-piece-rouleau-bleu.webp', d='30 × 10 cm, mousse EVA', prix='39 €', type='acc', genre='il',
       ey='Accessoire de Pilates', lead="Un rouleau en mousse de 30 cm, à glisser sous le dos, les mollets ou les mains. Trois coloris.",
       img='vaure-piece-rouleau-{c}.webp', coloris=[('Bleu','#83A0BC','bleu'),('Noir','#232322','noir'),('Taupe','#AF9682','marron')],
       car=[('Dimensions','30 × 10 cm'),('Matière','Mousse EVA'),('Coloris','Bleu, noir, taupe')]),
  dict(h='kitmarron', nom='Le kit de Pilates marron', ph='vaure-piece-kitmarron-marron.webp', d='Sept accessoires, tout en marron', prix='229 €', type='acc', genre='il', lot=True,
       ey='Kit de Pilates', lead="Tout pour commencer, dans un seul coloris marron : le tapis, l'anneau, le petit ballon, la brique, les 3 bandes en tissu, les poids de cheville et les haltères.",
       img='vaure-piece-kitmarron-{c}.webp', coloris=[('Marron','#6E3A26','marron')],
       car=[('Contenu',"Tapis, anneau, petit ballon et sa paille de gonflage, brique, 3 bandes en tissu, poids de cheville, haltères en silicone"),('Coloris','Marron')]),
  dict(h='coffret', nom='Le coffret de Pilates', ph='vaure-piece-coffret-cafe.webp', d="L'anneau, le ballon et 4 autres pièces", prix='79 €', type='acc', genre='il', lot=True,
       ey='Coffret de Pilates', lead="Le prix de deux à trois séances en studio. Un coffret couleur café : l'anneau, le petit ballon, les chaussettes, la sangle, les 3 bandes et 5 fiches de postures.",
       img='vaure-piece-coffret-{c}.webp', coloris=[('Café','#7A5A48','cafe')],
       car=[('Contenu',"Anneau, petit ballon, chaussettes, sangle, 3 bandes, boîte, 5 fiches de postures"),('Coloris','Café')]),
]
_NACC=len([p for p in PRODUITS if not p.get('lot')])

# Ordre d'affichage : les pièces lestées, puis le tapis, puis les bases
_ORDRE=['anneau','poids','bracelets','barre','tapis','tapisepais','rouleau','cercle','bandes','brique','ballon','kitmarron','coffret']
PRODUITS.sort(key=lambda p: _ORDRE.index(p['h']) if p['h'] in _ORDRE else 99)
LEST=('anneau','poids','bracelets')

# Textes détaillés des fiches (usage général du Pilates, pas de caractéristique inventée)
INFOS = {
 'cercle': dict(
   desc=["Le cercle de Pilates, aussi appelé anneau, est un des accessoires les plus utilisés en cours au sol. Il offre une légère résistance quand on le serre, ce qui oblige les muscles à rester actifs pendant tout le mouvement.",
         "Ses deux poignées permettent de le tenir sans glisser, entre les mains, les genoux ou les chevilles. Il travaille surtout l'intérieur des cuisses, les bras, la poitrine et le centre du corps."],
   pour=["Débutantes qui veulent sentir les bons muscles travailler","Pratique à la maison, en complément ou à la place d'un cours","Séances courtes de 10 à 20 minutes"],
   ex=[("Serrage entre les genoux","Allongée sur le dos, genoux pliés, le cercle entre les genoux. Serrez doucement en expirant, relâchez en inspirant. 10 fois."),
       ("Pont avec le cercle","Même position, cercle entre les genoux. Montez le bassin en serrant le cercle, redescendez lentement. 8 à 10 fois."),
       ("Serrage des bras","Assise, dos droit, le cercle devant la poitrine entre les paumes. Serrez en expirant, sans lever les épaules. 10 fois.")]),
 'bandes': dict(
   desc=["Trois bandes élastiques en tissu, de trois résistances : légère, moyenne et forte. Elles se placent autour des cuisses, des chevilles ou des poignets et ajoutent une résistance aux mouvements.",
         "Vous commencez avec la légère pour apprendre le geste, puis vous passez à la suivante quand l'exercice devient facile. C'est une façon simple de progresser sans changer d'exercice."],
   pour=["Travailler les fessiers et les cuisses","Progresser petit à petit, en changeant de bande","Les emporter partout : elles tiennent dans un sac"],
   ex=[("Ouverture des genoux","Allongée sur le côté, bande au-dessus des genoux, genoux pliés. Ouvrez le genou du dessus sans bouger le bassin. 12 fois de chaque côté."),
       ("Pont avec bande","Sur le dos, bande au-dessus des genoux. Montez le bassin en poussant légèrement les genoux vers l'extérieur. 10 fois."),
       ("Pas chassés","Debout, genoux un peu pliés, bande autour des chevilles. Faites 10 petits pas sur le côté, puis revenez.")]),
 'brique': dict(
   desc=["La brique de Pilates est un bloc léger (180 g) de 22,8 × 15,2 × 7,2 cm. Elle sert d'appui : on la glisse sous le bassin, sous la tête ou sous les mains pour mieux se placer.",
         "Elle rend un mouvement plus accessible quand on manque encore de souplesse, ou au contraire plus précis quand on cherche le bon alignement. Ses trois hauteurs possibles (selon le côté posé) permettent d'ajuster."],
   pour=["Débuter quand on manque de souplesse","Mieux placer le bassin et le dos","Les étirements en fin de séance"],
   ex=[("Bassin surélevé","Sur le dos, genoux pliés, la brique sous le bas du dos (sur le sacrum). Respirez calmement 1 minute, le dos se détend."),
       ("Assise sur la brique","Asseyez-vous sur la brique, jambes croisées. Le bassin plus haut aide à garder le dos droit pour respirer et s'étirer."),
       ("Serrage entre les cuisses","Sur le dos, genoux pliés, la brique entre les cuisses. Serrez doucement en expirant. 10 fois.")]),
 'ballon': dict(
   desc=["Un petit ballon souple de 25 cm, livré avec son tube de gonflage. Vous le gonflez plus ou moins selon la fermeté que vous voulez.",
         "Glissé sous le dos, il ajoute un peu d'instabilité et oblige le centre du corps à travailler. Entre les genoux ou sous les mains, il aide à garder le bon placement pendant l'exercice."],
   pour=["Travailler le centre du corps en douceur","Soutenir le dos pendant les exercices","S'étirer en fin de séance"],
   ex=[("Enroulé avec le ballon","Assise, genoux pliés, le ballon dans le bas du dos. Descendez lentement vers le ballon en expirant, remontez. 8 fois."),
       ("Serrage entre les genoux","Sur le dos, genoux pliés, ballon entre les genoux. Serrez en expirant, relâchez en inspirant. 10 fois."),
       ("Étirement du dos","Allongée, ballon sous le haut du dos, bras ouverts. Respirez profondément pendant 1 minute.")]),
 'anneau': dict(
   desc=["Un anneau à tenir à deux mains, entre les genoux ou devant la poitrine selon l'exercice. Il existe en quatre niveaux, 5, 8, 10 et 15 lb, et en trois coloris : noir, gris-vert et beige.",
         "Il ajoute de l'effort à des mouvements que vous connaissez déjà. Les bras, les épaules et le centre du corps travaillent davantage, sans changer d'exercice."],
   pour=["Ajouter de l'effort aux bras et aux épaules","Varier les exercices que vous connaissez déjà","Pratiquer debout comme au sol"],
   ex=[("Cercles de bras","Debout, l'anneau tenu à deux mains devant la poitrine, bras presque tendus. Dessinez de petits cercles lents. 10 dans chaque sens."),
       ("Rotation du buste","Assise, jambes tendues, l'anneau devant vous. Tournez le buste d'un côté en expirant, revenez au centre. 8 fois de chaque côté."),
       ("Bras au-dessus de la tête","Debout, montez l'anneau au-dessus de la tête en expirant, redescendez à hauteur de poitrine. 10 fois.")]),
 'poids': dict(
   desc=["Deux poids de même valeur, 1 ; 1,5 ; 2 ou 2,5 kg chacun, de forme allongée et arrondie. Trois coloris : noir, gris-vert et beige.",
         "En Pilates, on les garde légers : le but est de tenir le geste longtemps et proprement, pas de soulever lourd. Commencez par 1 kg."],
   pour=["Travailler les bras pendant les exercices au sol","Débuter à 1 kg, passer à 1,5 kg ensuite","Les séances debout, courtes et régulières"],
   ex=[("Ouverture des bras","Allongée sur le dos, un poids dans chaque main, bras tendus au-dessus de la poitrine. Ouvrez les bras sur les côtés en inspirant, refermez en expirant. 10 fois."),
       ("Flexion des coudes","Debout, coudes près du corps. Montez les poids vers les épaules en expirant, redescendez lentement. 12 fois."),
       ("Pont, bras tendus","Sur le dos, genoux pliés, bras tendus vers le plafond, un poids dans chaque main. Montez le bassin sans bouger les bras. 8 fois.")]),
 'bracelets': dict(
   desc=["Deux bracelets de 450 g chacun, à enrouler autour des poignets ou des chevilles. Deux coloris : blanc ou thé au lait.",
         "Ils ajoutent un peu de poids à des mouvements que vous faites déjà, comme les levées de jambe ou les cercles de bras. Vos mains restent libres."],
   pour=["Les levées de jambe, allongée sur le côté","Garder les mains libres pendant l'exercice","Ajouter un peu de travail sans changer de mouvement"],
   ex=[("Levée de jambe sur le côté","Allongée sur le côté, un bracelet à chaque cheville. Montez la jambe du dessus en expirant, redescendez sans la poser. 12 fois de chaque côté."),
       ("Cercles de bras","Debout, un bracelet à chaque poignet, bras ouverts à hauteur d'épaules. Petits cercles vers l'avant, puis vers l'arrière. 15 fois dans chaque sens."),
       ("Pont, une jambe tendue","Sur le dos, genoux pliés, bracelets aux chevilles. Montez le bassin, tendez une jambe, reposez-la. 6 fois de chaque côté.")]),
 'barre': dict(
   desc=["Une barre lestée à la forme ondulée, en 15 kg ou 25 kg. Trois coloris : noir, gris-vert et beige.",
         "Les creux de la barre donnent plusieurs prises pour les mains, plus serrées ou plus écartées. Elle ajoute de la charge aux mouvements debout et au sol."],
   pour=["Ajouter de la charge aux exercices debout","Varier la prise des mains","Les pratiquantes déjà à l'aise avec les poids"],
   ex=[("Montée au-dessus de la tête","Debout, la barre tenue à deux mains devant les cuisses. Montez-la au-dessus de la tête en expirant, redescendez lentement. 8 fois."),
       ("Rotation du buste","Debout, la barre posée sur le haut du dos, mains écartées. Tournez le buste d'un côté puis de l'autre, le bassin reste face à vous. 8 fois de chaque côté."),
       ("Pont, barre sur le bassin","Sur le dos, genoux pliés, la barre posée sur le bassin et tenue à deux mains. Montez le bassin en expirant, redescendez. 10 fois.")]),
 'tapis': dict(
   desc=["Un tapis de 183 × 68 cm et 5 mm d'épaisseur, pour les exercices au sol. Trois coloris : beige, blanc et bleu menthe.",
         "Il est assez long pour s'allonger entièrement et assez large pour les exercices sur le côté. Il se roule pour se ranger."],
   pour=["Tous les exercices au sol","Un endroit à vous pour la séance, même dans un petit salon","Accompagner le cercle, la brique et les poids"],
   ex=[("Respiration allongée","Sur le dos, genoux pliés, mains sur les côtes. Inspirez par le nez, expirez longuement par la bouche. 1 minute."),
       ("Enroulé du dos","Assise, genoux pliés. Descendez le dos vers le tapis vertèbre par vertèbre en expirant, remontez. 6 fois."),
       ("Levée de jambe sur le côté","Allongée sur le côté, la tête sur le bras. Montez la jambe du dessus en expirant, redescendez. 12 fois de chaque côté.")]),
 'tapisepais': dict(
   desc=["Un tapis de 183 × 61 cm en TPE, en 6 ou 8 mm d'épaisseur. Quatre coloris : bleu brume, bleu profond, gris et noir.",
         "Plus épais que notre tapis de 5 mm, il amortit davantage sous les genoux, les poignets et le dos. Il se roule pour se ranger."],
   pour=["Plus de confort sous les genoux et le dos","Un sol dur, comme un parquet ou un carrelage","Les exercices à quatre pattes et à genoux"],
   ex=[("Chat et vache","À quatre pattes, mains sous les épaules. Arrondissez le dos en expirant, creusez-le doucement en inspirant. 8 fois."),
       ("Gainage sur les genoux","Avant-bras au sol, genoux posés sur le tapis, le corps droit des épaules aux genoux. Tenez 20 secondes, 3 fois."),
       ("Levée de jambe à quatre pattes","À quatre pattes, tendez une jambe en arrière à hauteur du bassin, reposez-la. 8 fois de chaque côté.")]),
 'rouleau': dict(
   desc=["Un rouleau de 30 cm de long et 10 cm de diamètre, en mousse EVA. Trois coloris : bleu, noir et taupe.",
         "Il se glisse sous le dos, sous les mollets ou sous les mains, pour soutenir ou pour ajouter un peu d'instabilité. Il est léger et tient dans un sac."],
   pour=["Détendre le dos après la séance","Ajouter un peu d'équilibre aux exercices","Les petits espaces : il se range partout"],
   ex=[("Ouverture de la poitrine","Sur le dos, le rouleau en travers sous le haut du dos, mains derrière la tête. Respirez lentement, 1 minute."),
       ("Pont, pieds sur le rouleau","Sur le dos, les talons posés sur le rouleau. Montez le bassin en expirant, redescendez. 8 fois."),
       ("Mollets sur le rouleau","Assise, le rouleau sous les mollets, mains au sol derrière vous. Roulez doucement des chevilles aux genoux. 1 minute.")]),
 'kitmarron': dict(
   desc=["Sept accessoires dans un seul coloris marron : un tapis, un anneau, un petit ballon avec sa paille de gonflage, une brique, 3 bandes en tissu, des poids de cheville et des haltères en silicone.",
         "C'est le kit pour tout avoir d'un coup, avec des couleurs qui vont ensemble. Il est livré entre 6 et 12 jours après la commande."],
   pour=["Commencer le Pilates avec tout le matériel","Offrir un cadeau complet","Un coin Pilates aux couleurs assorties"],
   ex=[("Le cent, avec le ballon","Sur le dos, le ballon entre les genoux, la tête et les épaules levées. Battez des bras en respirant. 5 fois 10 battements."),
       ("Serrer l'anneau","Assise, l'anneau entre les mains devant la poitrine. Serrez en expirant, relâchez doucement. 10 fois."),
       ("Pont avec la bande","Sur le dos, une bande autour des cuisses. Montez le bassin en écartant un peu les genoux, redescendez. 10 fois.")]),
 'coffret': dict(
   desc=["Un coffret couleur café avec l'anneau, le petit ballon, une paire de chaussettes, une sangle, 3 bandes de résistance et 5 fiches qui montrent des postures.",
         "Les fiches vous aident à savoir quoi faire dès la première séance. Le tout tient dans sa boîte."],
   pour=["Essayer le Pilates à la maison sans tout acheter","Un cadeau prêt à offrir","Suivre des postures simples avec les fiches"],
   ex=[("Serrer l'anneau entre les genoux","Sur le dos, pieds au sol, l'anneau entre les genoux. Serrez en expirant, relâchez. 10 fois."),
       ("Le ballon sous le bassin","Sur le dos, le ballon sous le bas du dos. Levez une jambe puis l'autre, lentement. 8 fois de chaque côté."),
       ("Étirement avec la sangle","Sur le dos, la sangle sous un pied, la jambe tendue vers le plafond. Tenez 30 secondes, puis changez de jambe.")]),
 'planche': dict(
   desc=["La planche 7 en 1 mesure 52 × 41 × 11,5 cm et existe en rose, violet ou noir. Les poignées se placent dans les encoches de la planche : selon l'endroit, vos mains sont plus serrées, plus écartées ou décalées.",
         "Changer la position des mains change les muscles qui travaillent le plus : bras, épaules, poitrine ou dos. Elle est livrée avec une corde de résistance pour ajouter des exercices de tirage."],
   pour=["Renforcer le haut du corps chez vous","Varier les exercices sans racheter de matériel","Les séances courtes : elle s'installe en quelques secondes"],
   ex=[("Pompes sur les genoux","Poignées en position large, genoux au sol. Descendez lentement la poitrine, remontez en expirant. 8 à 10 fois."),
       ("Gainage sur les poignées","Mains sur les poignées, bras tendus, corps aligné des épaules aux genoux ou aux pieds. Tenez 20 à 30 secondes."),
       ("Tirage avec la corde","Fixez la corde comme indiqué dans la notice, puis tirez les poignées vers vous en serrant les omoplates. 12 fois.")]),
}
EDPH = {
  'planche': ('vaure-photo-salon-soir.webp', 'Salon le soir, lumière douce derrière une plante'),
  'bandes': ('vaure-photo-bande-cheville.webp', 'Bande élastique tendue autour de la cheville'),
  'cercle': ('vaure-photo-fente-tapis.webp', 'Jambe en fente sur un tapis gris'),
  'ballon': ('vaure-photo-tapis-fauteuil.webp', 'Tapis roulé posé contre un fauteuil'),
  'brique': ('vaure-photo-assise-mur.webp', 'Femme assise au sol, main posée sur la jambe'),
}
def purl(p): return 'produit.html' if p['h']=='planche' else f"produit-{p['h']}.html"

def head(title, desc, extra_css=''):
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} – VAURE</title>
<link rel="icon" href="{FAV}">
<meta name="description" content="{html.escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
{MHEAD}<style>{BASE}{PROD}{EXTRA}{extra_css}{MCSS}</style>
</head>
<body>'''

def header(on=''):
    def a(href, txt, k): return f'<a href="{href}"{" class=on" if on==k else ""}>{txt}</a>'
    return f'''
<header class="hd so"><div class="w">
  <nav>{a("collection.html","Collection","col")}{a("histoire.html","Notre histoire","his")}{a("journal.html","Journal","jou")}</nav>
  <a class="logo" href="index.html">{LOGO}</a>
  <div class="ic">
    <a href="recherche.html" aria-label="Rechercher"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg></a>
    <a href="compte.html" aria-label="Mon compte"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg></a>
    <button class="t" data-open="pa">Panier (<span class="nb">0</span>)</button>
    <button class="burg" data-open="mm" aria-label="Menu"><svg viewBox="0 0 24 24"><path d="M3 8h18M3 16h18"/></svg></button>
  </div>
</div></header>
<div class="mm" id="mm"><div class="vo2" data-close></div><div class="pn">
  <button class="x" data-close aria-label="Fermer">×</button>
  <nav><a href="collection.html">La collection</a><a href="histoire.html">Notre histoire</a><a href="journal.html">Le journal</a><a href="contact.html">Contact</a></nav>
  <a class="card" href="collection.html"><img src="{A}vaure-photo-piece-cercle.webp" alt=""><div><b>La collection</b><span>Cercle, bandes, brique, ballon</span></div></a>
  <div class="pt"><a href="compte.html">Mon compte</a><a href="panier.html">Panier</a><a href="recherche.html">Rechercher</a><a href="faq.html">FAQ</a></div>
</div></div>
'''+PA_HTML+''''''

FOOTER = '''
<footer class="ft"><div class="w">
  <div class="g">
    <div><div class="logo">LOGO_SVG</div><p>Accessoires de Pilates pour pratiquer chez vous, vendus à l'unité.</p></div>
    <div><p class="fth">Boutique</p><ul><li><a href="collection.html">La collection</a></li><li><a href="collection.html#guide">Comparer les accessoires</a></li><li><a href="journal.html">Journal</a></li><li><a href="histoire.html">Notre histoire</a></li></ul></div>
    <div><p class="fth">Service client</p><ul><li><a href="contact.html">Contact</a></li><li><a href="mailto:contact@studio-vaure.com">contact@studio-vaure.com</a></li><li><a href="livraison.html">Livraison</a></li><li><a href="retours.html">Retours</a></li><li><a href="faq.html">FAQ</a></li></ul></div>
    <div><p class="fth">Suivre VAURE</p><ul><li>Instagram</li><li>TikTok</li></ul></div>
  </div>
  <div class="bas"><span>© 2026 VAURE</span><span class="lgl"><a href="mentions.html">Mentions légales</a><a href="cgv.html">CGV</a><a href="confidentialite.html">Confidentialité</a></span></div>
</div></footer>
'''

FOOTER = FOOTER.replace('LOGO_SVG', LOGO)
JS0 = '''
<script>
(function(){
function op(id){document.getElementById(id).classList.add('on');document.body.style.overflow='hidden'}
function cl(){document.querySelectorAll('.mm,.pa').forEach(function(e){e.classList.remove('on')});document.body.style.overflow=''}
document.querySelectorAll('[data-open]').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();op(b.dataset.open)})});
document.querySelectorAll('[data-close]').forEach(function(b){b.addEventListener('click',cl)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')cl()});
// panier de démonstration (garde le contenu d'une page à l'autre)
var A='__A__',K='vaure_panier',P=[];
function eur(n){return n+'\u00a0€'}
function lire(){try{P=JSON.parse(localStorage.getItem(K))||[]}catch(e){P=P||[]}}
function ecrire(){try{localStorage.setItem(K,JSON.stringify(P))}catch(e){}}
function nb(){return P.reduce(function(t,x){return t+x.q},0)}
function tot(){return P.reduce(function(t,x){return t+x.q*x.p},0)}
function ligne(x,i,grand){var img='<img src="'+x.i+'" alt="">',q='<div class="q2"><button type="button" data-d="-1" data-k="'+i+'" aria-label="Un de moins : '+x.n+'">−</button><span>'+x.q+'</span><button type="button" data-d="1" data-k="'+i+'" aria-label="Un de plus : '+x.n+'">+</button></div>',rm='<button type="button" class="rm" data-rm="'+i+'">Retirer</button>';
if(grand)return '<tr><td><div class="pr3">'+img+'<div><b>'+x.n+'</b><small>'+(x.c?x.c+', ':'')+eur(x.p)+'</small>'+rm+'</div></div></td><td>'+q+'</td><td class="lt">'+eur(x.p*x.q)+'</td></tr>';
return '<div class="it">'+img+'<div><b>'+x.n+'</b><small>'+(x.c||'')+'</small><div class="bas2">'+q+rm+'</div></div><span class="lt">'+eur(x.p*x.q)+'</span></div>'}
function rendu(){var n=nb(),t=tot();document.querySelectorAll('.nb').forEach(function(e){e.textContent=n});
document.querySelectorAll('[data-lignes]').forEach(function(e){e.innerHTML=P.map(function(x,i){return ligne(x,i,e.tagName==='TBODY')}).join('')});
document.querySelectorAll('[data-vide]').forEach(function(e){e.hidden=n>0});document.querySelectorAll('[data-pied],[data-plein]').forEach(function(e){e.hidden=n===0});
document.querySelectorAll('.st').forEach(function(e){e.textContent=eur(t)});document.querySelectorAll('.cnt').forEach(function(e){e.textContent=n?'('+n+')':''})}
document.addEventListener('click',function(e){var b=e.target.closest('[data-d],[data-rm]');if(!b)return;lire();
if(b.dataset.rm!==undefined)P.splice(+b.dataset.rm,1);else{var x=P[+b.dataset.k];if(x){x.q+=+b.dataset.d;if(x.q<1)P.splice(+b.dataset.k,1)}}
var ok=document.querySelector('.pa .ok');if(ok)ok.hidden=true;ecrire();rendu()});
window.vaureAjout=function(o,q){lire();var x=P.filter(function(y){return y.k===o.k})[0];
if(x)x.q+=q;else P.push({k:o.k,n:o.n,c:o.c,p:o.p,q:q,i:o.i});
ecrire();rendu();document.querySelector('.pa .ok').hidden=false;op('pa')};
lire();rendu();
var els=document.querySelectorAll('.rv');
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.12});
els.forEach(function(e,i){if(e.classList.contains('pc'))e.style.transitionDelay=(i%4)*70+'ms';io.observe(e)});}
setTimeout(function(){els.forEach(function(e){e.classList.add('on')})},4000);
})();
</script>
'''

JS = JS0.replace('__A__', A)

def page(fn, title, desc, body, on='', css=''):
    open(fn,'w').write(head(title,desc,css)+header(on)+body+FOOTER+JS+MJS+'</body>\n</html>\n')

def card(p, tag=True, cls='pc rv'):
    img = p.get('ph_grid', p['ph'])
    t = '<span class="tg2">Nouveau</span>' if (tag and p['h']=='planche') else ''
    prix = p.get('prix_carte', p['prix']) or '<span>Prix à venir</span>'
    alt=''
    if p.get('coloris') and len(p['coloris'])>1:
        _t0=p['tailles'][0][2] if p.get('tailles') else ''
        _f=[p['img'].format(t=_t0,c=k) for n,c,k in p['coloris']]
        _a=next((f for f in _f if f!=img),None)
        if _a: alt=f'<img class="alt" src="{A}{_a}" alt="" loading="lazy" aria-hidden="true">'
    return f'<a class="{cls}" data-type="{p["type"]}" href="{purl(p)}"><div class="im">{t}<img src="{A}{img}" alt="{p["nom"]}">{alt}<span class="vo">Voir</span></div><h3>{p["nom"]}</h3><p class="d">{p["d"]}</p><p class="pr">{prix}</p></a>'


SERT = {'cercle': 'Une légère résistance quand on le serre : cuisses, bras, centre du corps.', 'bandes': 'Ajouter de la résistance, en trois niveaux : fessiers et cuisses surtout.', 'brique': "Servir d'appui pour mieux se placer, avec trois hauteurs possibles.", 'ballon': "Un peu d'instabilité pour faire travailler le centre du corps.", 'planche': 'Varier la position des mains pour travailler bras, épaules, poitrine ou dos.', 'anneau': "Ajouter de l'effort aux bras, aux épaules et au centre du corps.", 'poids': 'Un peu de charge dans les mains pendant les exercices de bras.', 'bracelets': 'Un peu de charge aux poignets ou aux chevilles, mains libres.', 'barre': 'De la charge à deux mains, debout ou au sol.', 'tapis': 'Un endroit à vous pour tous les exercices au sol.', 'tapisepais': 'Plus de confort sous les genoux et le dos.', 'rouleau': 'Soutenir le dos ou les jambes, ou ajouter un peu d\'équilibre.', 'kitmarron': 'Tout avoir pour commencer, dans un seul coloris.', 'coffret': 'Essayer le Pilates avec l\'essentiel, dans sa boîte.'}
def gligne(p):
    prix = p.get('prix_carte', p['prix']) or 'Prix à venir'
    return f'<a class="tr rv" role="row" href="{purl(p)}"><span role="cell" class="nm"><img src="{A}{p["ph"]}" alt="" loading="lazy"><b>{p["nom"]}</b></span><span role="cell" data-l="À quoi il sert">{SERT[p["h"]]}</span><span role="cell" data-l="Idéal pour">{(INFOS[p["h"]]["pour"][1] if INFOS[p["h"]]["pour"][0]==SERT[p["h"]] or INFOS[p["h"]]["pour"][0].lower() in SERT[p["h"]].lower() else INFOS[p["h"]]["pour"][0])}</span><span role="cell" data-l="En bref">{p["d"]}</span><span role="cell" class="px">{prix}</span></a>'
GUIDE = '''
<section class="gui" id="guide"><div class="w">
  <div class="gtp rv"><h2>Comparer les accessoires</h2><p>À quoi sert chacun, et pour qui il est fait.</p></div>
  <div class="tab rv" role="table" aria-label="Comparatif des accessoires">
    <div class="tr th" role="row"><span role="columnheader">Accessoire</span><span role="columnheader">À quoi il sert</span><span role="columnheader">Idéal pour</span><span role="columnheader">En bref</span><span role="columnheader">Prix</span></div>
    {GLIGNES}
  </div>
</div></section>'''.replace('{A}', A).replace('{GLIGNES}', ''.join(gligne(p) for p in PRODUITS))

# ---------- collection
def _pxn(p): return int(''.join(ch for ch in p['prix'] if ch.isdigit()))
def vcard(p,t=None):
    nom=p['nom']+(' '+t[0] if t else '')
    prix=t[1] if t else _pxn(p)
    href=purl(p)+(f'?t={t[2]}' if t else '')
    cols=p.get('coloris') or []
    _tk=t[2] if t else (p['tailles'][0][2] if p.get('tailles') else '')
    fs=[p['img'].format(t=_tk,c=c) for n,h,c in cols] or [p['ph']]
    dots=''.join(f'<i class="{"on" if i==0 else ""}" style="--c:{h}" data-i="{i}" data-s="{A}{fs[i]}" title="{n}"></i>' for i,(n,h,c) in enumerate(cols)) if len(cols)>1 else ''
    return (f'<a class="pv rv" data-type="{p["type"]}" href="{href}"><div class="im"><img src="{A}{fs[0]}" alt="{nom}" loading="lazy"></div>'
            f'<div class="nf"><b>{nom}</b><span>{"" if t or not p.get("tailles") else "Dès "}{prix}&nbsp;€</span></div><div class="dt"'+(f' aria-label="{len(cols)} coloris">{dots}' if dots else '>')+'</div></a>')
VCARTES=[]
for _p in PRODUITS:
    if not _p.get('lot'): VCARTES.append(vcard(_p))  # une tuile par produit (les tailles se choisissent sur la fiche)
LCARTES=[vcard(_p) for _p in PRODUITS if _p.get('lot')]
_KP={p['h']:p for p in PRODUITS}
def _kitl(h):
    p=_KP[h]; t=p['tailles'][0] if p.get('tailles') else None
    return (p['nom']+(' '+t[0] if t else ''), t[1] if t else _pxn(p), h, t)
KIT=[_kitl(h) for h in ('tapis','anneau','poids','bracelets','barre','cercle','bandes','brique','ballon') if h in _KP]
KIT_PRIX=sum(x[1] for x in KIT)
KITBLOC=f'''<section class="kit rv"><a class="kit-im" href="produit-kit.html"><img src="{A}vaure-kit-beige.webp" alt="Les neuf pièces du kit, rangées à plat" loading="lazy"></a>
<div class="kit-tx"><h2>Le kit pour commencer</h2><p>Une pièce de chaque accessoire, pour tout avoir chez vous dès la première séance.</p><p class="kit-px">{KIT_PRIX}&nbsp;€</p><small>Neuf pièces, en beige ou en gris-vert.</small><a class="lx-lien" href="produit-kit.html">Voir le kit</a></div></section>'''
DOTJS="<script>document.querySelectorAll('.pv .dt i').forEach(function(d){var a=d.closest('.pv'),im=a.querySelector('.im img');d.addEventListener('mouseenter',function(){im.src=d.dataset.s;a.querySelectorAll('.dt i').forEach(function(x){x.classList.toggle('on',x===d)})});d.addEventListener('click',function(e){e.preventDefault();var h=a.getAttribute('href');location.href=h+(h.indexOf('?')<0?'?':'&')+'c='+d.dataset.i})})</script>"
cards = ''.join(VCARTES)
_PMIN=min(int(''.join(ch for ch in (p.get('prix_carte') or p['prix']).split('€')[0] if ch.isdigit())) for p in PRODUITS if p.get('prix') and p['h']!='planche')
page('collection.html','La collection','Les accessoires de Pilates VAURE, vendus à l\'unité.',f'''
<main>
<section class="ph1"><div class="w rv"><h1>La collection.<br><span class="ph-d">Dès {_PMIN} € la pièce.</span></h1><p>Chaque accessoire se vend seul. Prenez seulement ce qui vous manque.</p></div></section>
<div class="w">
  {KITBLOC}
  <div class="flt"><span class="nbp">{len(VCARTES)} accessoires, {len(LCARTES)} coffrets</span><a class="lien" href="#guide">Comparer</a></div>
  <h2 class="vh">Les accessoires</h2>
  <div class="cgrid">{cards}</div>
  <div class="s10-lt"><h2>Les coffrets</h2><p>Plusieurs pièces réunies, pour commencer d'un coup.</p></div>
  <div class="cgrid s10-l2">{''.join(LCARTES)}</div>{DOTJS}
</div>
{GUIDE}
</main>
<script>document.querySelectorAll('.chips button').forEach(function(b){{b.onclick=function(){{document.querySelectorAll('.chips button').forEach(function(x){{x.classList.toggle('on',x===b)}});var f=b.dataset.f;document.querySelectorAll('.cgrid .pc').forEach(function(c){{c.classList.toggle('hide',f!=='tout'&&c.dataset.type!==f)}})}}}})</script>
''', on='col')

# ---------- fiches produits
def fiche(p):
    _i=[q['h'] for q in PRODUITS].index(p['h']); autres = ''.join(vcard(PRODUITS[(_i+j)%len(PRODUITS)]) for j in range(1,5))
    dl = ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k,v in p['car'])
    if p['h']=='planche':
        imgs=[('Rose','vaure-photo-piece-planche-rose.webp','#E7B9C3'),('Violet','vaure-photo-piece-planche-violet.webp','#8E7CC3'),('Noir','vaure-photo-piece-planche-noir.webp','#1d1d1f'),('','vaure-photo-planche-salon.webp','')]
    elif p.get('coloris'):
        _t0=p['tailles'][0][2] if p.get('tailles') else ''
        imgs=[(n,p['img'].format(t=_t0,c=k),c) for n,c,k in p['coloris']]
    else:
        imgs=[('',p['ph'],'')]
    if p['h'] in ('tapisepais','kitmarron','barre','anneau'):
        imgs=imgs+[('',f"vaure-vente-{p['h']}.webp",'')]
    th = ''.join(f'<button class="{"on" if i==0 else ""}" data-i="{i}" aria-label="{n or p["nom"]+' en situation'}"><img src="{A}{f}" alt=""></button>' for i,(n,f,c) in enumerate(imgs)) if len(imgs)>1 else ''
    mn = ''.join(f'<img class="{"on" if i==0 else ""}" src="{A}{f}" alt="{p["nom"]} {n.lower() if n else ('présenté sur fond bleu' if 'vente' in f else 'sur fond blanc')}">' for i,(n,f,c) in enumerate(imgs))
    sw = ''
    if len(imgs)>1:
        sw = '<div class="lab">Coloris : <b id="cn">'+imgs[0][0]+'</b></div><div class="sw">'+''.join(f'<button class="{"on" if i==0 else ""}" data-i="{i}" data-n="{n}" style="background:{c}" aria-label="{n}"></button>' for i,(n,f,c) in enumerate(imgs) if c)+'</div>'
    if p.get('tailles'):
        sw = f'<div class="lab">{p["tlab"]} : <b id="tn">{p["tailles"][0][0]}</b></div><div class="tl">'+''.join(f'<button type="button" class="{"on" if i==0 else ""}" data-t="{k}" data-n="{n}" data-p="{v}"><b>{n}</b><span>{v}&nbsp;€</span></button>' for i,(n,v,k) in enumerate(p['tailles']))+'</div>'+(f'<p class="aide-t">{p["aide"]}</p>' if p.get('aide') else '')+sw
    if p['prix']:
        prix = f'<div class="px" id="pxv">{p["prix"]}</div>'
        ach = '<div class="ach" id="ach" data-h="'+p['h']+'" data-n="'+p['nom'].replace('"','&quot;')+'" data-p="'+str((p['tailles'][0][1]) if p.get('tailles') else int(''.join(ch for ch in p['prix'] if ch.isdigit())))+'"><div class="qt"><button type="button" data-q="-1">−</button><span id="q">1</span><button type="button" data-q="1">+</button></div><button class="btn" type="button" id="add">Ajouter au panier, '+p['prix'].replace(' ','&nbsp;')+'</button></div>'
    else:
        prix = '<div class="px" style="font-size:24px;color:var(--doux)">Prix à venir</div><small>Bientôt disponible.</small>'
        ach = '<div class="ach" id="ach" style="grid-template-columns:1fr"><a class="btn" href="contact.html" style="justify-content:center;background:var(--neige);color:var(--choco);border:1px solid var(--choco)">Me prévenir de sa sortie</a></div>'
    conseil = "Posez la planche sur un sol plat et stable. Changez la position des poignées entre deux exercices, jamais pendant." if p['h']=='planche' else "Commencez toujours par un échauffement. En cas de grossesse, de douleur ou de problème de dos, demandez l'avis d'un professionnel de santé avant de commencer."
    entretien = "Un chiffon humide suffit. Gardez le ballon loin des objets pointus et des sources de chaleur." if p['h']=='ballon' else "Un chiffon humide suffit."
    bar = f'<div class="bar" id="bar"><img id="bi" src="{A}{imgs[0][1]}" alt=""><div><b>{p["nom"]}</b><span id=bpr>{p["prix"] or "Prix à venir"}</span>{", <span id=bc>"+imgs[0][0]+"</span>" if len(imgs)>1 else ""}</div>' + (f'<a class="btn" href="#" id="add2">Ajouter, {p["prix"]}</a>' if p['prix'] else '<a class="btn" href="contact.html">Me prévenir</a>') + '</div>'
    _T={'cercle':(42,'38 cm de diamètre'),'brique':(26,'22,8 cm de long, 15,2 cm de large'),'ballon':(25,'25 cm de diamètre')}
    if p['h'] in _T:
        _cm,_txt=_T[p['h']]
        mtapis=f'<section class="mt rv" aria-label="Taille sur un tapis"><div class="mt-t" style="--w:{_cm/183*100:.2f}%;--wm:{_cm/91.5*100:.2f}%"><img src="{A}vaure-tapis-{p["h"]}.webp" alt="{p["nom"]} posé sur un tapis, à sa taille réelle"></div><p><b>{p["nom"]}, sur un tapis de 183 × 61 cm.</b><small>{_txt}. Dessiné à l\'échelle.</small></p></section>'
    else:
        mtapis=''
    _desc=list(INFOS[p["h"]]["desc"])
    if len(_desc)>1 and _desc[0][:28]==p["lead"][:28]: _desc=_desc[1:]
    faqp=f'''<section class="pp-q"><div class="pp-qw">
<div class="pp-qt"><h2>Avant de commander,<br><span class="pp-qd">ce qu'on nous demande.</span></h2><p>Une autre question ? Nous répondons à chaque message.</p><a class="pp-qb" href="contact.html">Nous écrire</a></div>
<div class="pp-ql">
<details open><summary>Quand vais-je la recevoir ?</summary><p>La commande est préparée en 1 à 3 jours ouvrés, puis confiée au transporteur. La date estimée pour votre adresse s'affiche avant le paiement, et le numéro de suivi arrive par e-mail.</p></details>
<details><summary>Et si elle ne me convient pas ?</summary><p>Vous avez 30 jours après réception pour la renvoyer. <a href="retours.html">Voir les retours</a></p></details>
<details><summary>Je débute, c'est pour moi ?</summary><p>Oui. Les accessoires servent aux mouvements de base du Pilates au sol. En cas de grossesse, de douleur ou de problème de dos, demandez d'abord l'avis d'un professionnel de santé.</p></details>
<details><summary>Comment l'entretenir ?</summary><p>{entretien}</p></details>
<details><summary>J'ai un petit appartement, j'ai la place ?</summary><p>La place d'un tapis suffit, et tout se range dans un placard.</p></details>
</div></div></section>'''
    body=f'''
<main class="w">
  <div class="fil"><a href="index.html">Accueil</a> / <a href="collection.html">La collection</a> / {p["nom"]}</div>
  <div class="fp">
    <div class="ga">{'<div class="th">'+th+'</div>' if th else ''}<div class="mn"{' style="grid-column:1/-1"' if not th else ''}>{mn}</div></div>
    <div class="in">
      
      <h1>{p["nom"]}.</h1>
      {prix}
      <p class="lead">{p["lead"]}</p>
      {(lambda L: '<dl class="spx">'+"".join("<div><dt>"+k+"</dt><dd>"+v+"</dd></div>" for k,v in L)+'</dl>' if L else '')([(k,v) for k,v in p["car"] if not (k=='Coloris' and p.get('coloris')) and not (p.get('tailles') and k in ('Niveaux','Poids'))])}
      {sw}
      {ach}
      <ul class="pp-ras"><li>Livraison suivie, en un seul colis</li><li>30 jours pour changer d'avis</li><li>Paiement sécurisé</li></ul>
      <div class="acc">
        <details open><summary>Description</summary><div class="ct">{"".join("<p>"+t+"</p>" for t in _desc)}</div></details>
        <details><summary>Caractéristiques</summary><div class="ct"><dl>{dl}</dl></div></details>
        <details><summary>Trois exercices pour commencer</summary><div class="ct"><ol class="ex1">{"".join("<li><b>"+a+"</b> "+b+"</li>" for a,b in INFOS[p["h"]]["ex"])}</ol><p>{conseil}</p></div></details>
        <details><summary>Entretien</summary><div class="ct">{entretien}</div></details>
        <details><summary>Livraison et retours</summary><div class="ct">Livraison suivie, en un seul colis. Vous avez 30 jours après réception pour changer d'avis. <a href="livraison.html" style="border-bottom:1px solid">En savoir plus</a></div></details>
      </div>
    </div>
  </div>
</main>
<section class="av" id="avis"><div class="w">
  <div class="rv"><h2>Vos avis <em>sur {p['nom'][0].lower()+p['nom'][1:]}.</em></h2>
    <p class="av0">Aucun avis sur cette pièce pour l'instant. Vous l'avez reçue ? Donnez le vôtre.</p>
    <div class="vrf"><p class="vt">Des avis vérifiés</p><ul>
      <li>Seules les clientes qui ont commandé peuvent publier un avis. Tous sont publiés, sans modification.</li></ul></div>
    </div>
  <div class="rv"><div class="ls"></div>
    <details class="ecr" id="ecrire"><summary class="btn">Ajouter un avis</summary>
    <form class="fm" id="avf" novalidate>
      <label>Votre note<span class="not" role="radiogroup" aria-label="Votre note">{''.join(f'<button type="button" data-n="{i}" aria-label="{i} sur 5">★</button>' for i in range(1,6))}</span></label>
      <label>Titre de votre avis<input type="text" name="titre" required maxlength="80"></label>
      <label>Votre avis<textarea name="avis" required minlength="20"></textarea></label>
      <label>Votre prénom<input type="text" name="prenom" autocomplete="given-name" required></label>
      <label>E-mail ou numéro de commande<input type="text" name="cmd" required><small class="aide">Il sert seulement à vérifier votre achat. Il n'est jamais affiché.</small></label>
      <label>Une photo (facultatif)<input type="file" name="photo" accept="image/*"></label>
      <p class="err" hidden>Choisissez une note et remplissez les champs.</p>
      <button class="btn" type="submit">Envoyer mon avis</button>
    </form>
    <p class="ok3" hidden role="status" tabindex="-1">Merci. Dans cet aperçu, rien n'est envoyé. Sur la boutique, votre avis sera publié une fois votre commande vérifiée.</p></details>
  </div>
</div></section>
<script>(function(){{var nt=0,bs=document.querySelectorAll('.av .not button');bs.forEach(function(b){{b.onclick=function(){{nt=+b.dataset.n;bs.forEach(function(x){{x.classList.toggle('on',+x.dataset.n<=nt)}})}}}});
var d=document.getElementById('ecrire');document.querySelectorAll('.ajav').forEach(function(a){{a.onclick=function(e){{e.preventDefault();d.open=true;d.scrollIntoView({{behavior:'smooth',block:'start'}})}}}});
var f=document.getElementById('avf');f.addEventListener('submit',function(e){{e.preventDefault();var er=f.querySelector('.err');if(!nt||!f.checkValidity()){{er.hidden=false;return}}er.hidden=true;f.hidden=true;var ok=d.querySelector('.ok3');ok.hidden=false;ok.focus()}})}})();</script>
{faqp}
<section class="cp col"><div class="w">
  <div class="top rv"><div><h2>Vous aimerez aussi</h2></div></div>
  <div class="cgrid">{autres}</div>
</div></section>
{bar}
<script>
(function(){{
var imgs=document.querySelectorAll('.mn img'),th=document.querySelectorAll('.th button'),sw=document.querySelectorAll('.sw button');
function go(i){{imgs.forEach(function(e,k){{e.classList.toggle('on',k==i)}});th.forEach(function(e,k){{e.classList.toggle('on',k==i)}});sw.forEach(function(e,k){{e.classList.toggle('on',k==i)}});
if(sw[i]){{var n=sw[i].dataset.n;document.getElementById('cn').textContent=n;var bc=document.getElementById('bc');if(bc)bc.textContent=n;document.getElementById('bi').src=imgs[i].src}}}}
th.forEach(function(b){{b.onclick=function(){{go(+b.dataset.i)}}}});sw.forEach(function(b){{b.onclick=function(){{go(+b.dataset.i)}}}});
var q=1;document.querySelectorAll('[data-q]').forEach(function(b){{b.onclick=function(){{q=Math.max(1,q+(+b.dataset.q));document.getElementById('q').textContent=q}}}});
var T=null,tl=document.querySelectorAll('.tl button');
tl.forEach(function(b,i){{if(i===0)T=b.dataset.t;b.onclick=function(){{var o=T;T=b.dataset.t;tl.forEach(function(x){{x.classList.toggle('on',x===b)}});
document.getElementById('tn').textContent=b.dataset.n;document.querySelectorAll('.mn img').forEach(function(im){{im.setAttribute('src',im.getAttribute('src').replace('-'+o+'-','-'+T+'-'))}});
var bi=document.getElementById('bi');bi.setAttribute('src',bi.getAttribute('src').replace('-'+o+'-','-'+T+'-'));var pr=b.dataset.p+'\u00a0€';document.getElementById('pxv').textContent=pr;
document.getElementById('ach').dataset.p=b.dataset.p;var ad=document.getElementById('add');if(ad)ad.textContent='Ajouter au panier, '+pr;var a2=document.getElementById('add2');if(a2)a2.textContent='Ajouter, '+pr;
var bp=document.getElementById('bpr');if(bp)bp.textContent=pr}}}});
function add(e){{e&&e.preventDefault();var c=document.getElementById('cn'),t=document.getElementById('tn'),d=document.getElementById('ach').dataset,im=document.querySelector('.mn img.on')||document.querySelector('.mn img');
var cc=[c?c.textContent:'',t?t.textContent:''].filter(Boolean).join(', ');window.vaureAjout({{k:d.h+'-'+cc,n:d.n,c:cc,p:+d.p,i:im.getAttribute('src')}},q)}}
var a=document.getElementById('add');if(a)a.onclick=add;var a2=document.getElementById('add2');if(a2)a2.onclick=add;
var bar=document.getElementById('bar'),ach=document.getElementById('ach');
new IntersectionObserver(function(es){{bar.classList.toggle('on',!es[0].isIntersecting&&es[0].boundingClientRect.top<0)}}).observe(ach);
}})();
</script>
'''
    body+="<script>(function(){var u=new URLSearchParams(location.search),t=u.get('t'),c=u.get('c');if(t){var b=document.querySelector('.tl button[data-t=\\''+t+'\\']');if(b)b.click()}if(c){var w=document.querySelector('.sw button[data-i=\\''+c+'\\']');if(w)w.click()}})()</script>"
    page(purl(p), p['nom'], p['lead'], body, on='col')
for p in PRODUITS: fiche(p)

# ---------- le kit pour commencer : une pièce de chaque
_KC={'beige':{'tapis':'beige','anneau':'beige','poids':'beige','bracelets':'thelait','barre':'beige'},
     'grisvert':{'tapis':'menthe','anneau':'grisvert','poids':'grisvert','bracelets':'blanc','barre':'grisvert'}}
def _kimg(h,t,amb):
    p=_KP[h]
    if not p.get('img'): return p['ph']
    return p['img'].format(t=(t[2] if t else ''),c=_KC[amb][h])
def _kcol(h,amb):
    p=_KP[h]
    if not p.get('coloris'): return ''
    return next(n for n,x,k in p['coloris'] if k==_KC[amb][h])
_klignes=''.join(f'<li><img src="{A}{_kimg(h,t,"beige")}" data-beige="{A}{_kimg(h,t,"beige")}" data-grisvert="{A}{_kimg(h,t,"grisvert")}" alt=""><div><b>{n}</b><small data-beige="{_kcol(h,"beige")}" data-grisvert="{_kcol(h,"grisvert")}">{_kcol(h,"beige")}</small></div><a href="{purl(_KP[h])}{"?t="+t[2] if t else ""}">{v}&nbsp;€</a></li>' for n,v,h,t in KIT)
_kbody=f'''
<main class="w">
  <div class="fil"><a href="index.html">Accueil</a> / <a href="collection.html">La collection</a> / Le kit pour commencer</div>
  <div class="fp kitp">
    <div class="ga"><div class="mn" style="grid-column:1/-1"><img class="on" src="{A}vaure-kit-beige.webp" alt="Les neuf pièces du kit en beige, rangées à plat"><img src="{A}vaure-kit-grisvert.webp" alt="Les neuf pièces du kit en gris-vert, rangées à plat"></div></div>
    <div class="in">
      <h1>Le kit pour commencer</h1>
      <div class="px" id="pxv">{KIT_PRIX}&nbsp;€</div><small>Un seul paiement, pas d'abonnement.</small>
      <p class="lead">Une pièce de chaque accessoire. Vous avez tout chez vous dès la première séance, et vous ajoutez de la charge quand vous êtes prête.</p>
      <div class="lab">Coloris : <b id="cn">Beige</b></div><div class="sw"><button class="on" data-i="0" data-k="beige" data-n="Beige" style="background:#E4DDCB" aria-label="Beige"></button><button data-i="1" data-k="grisvert" data-n="Gris-vert" style="background:#B5D3CF" aria-label="Gris-vert"></button></div>
      <div class="ach" id="ach"><div class="qt"><button type="button" data-q="-1">−</button><span id="q">1</span><button type="button" data-q="1">+</button></div><button class="btn" type="button" id="add">Ajouter au panier, {KIT_PRIX}&nbsp;€</button></div>
      <ul class="ras"><li>Livraison suivie, en un seul colis</li><li>30 jours pour changer d'avis</li><li>Paiement sécurisé, en une fois</li></ul>
      <h2 class="kt">Dans le kit</h2>
      <ul class="kl">{_klignes}</ul>
      <p class="ktot"><span>Neuf pièces</span><b>{KIT_PRIX}&nbsp;€</b></p>
    </div>
  </div>
</main>
<script>(function(){{var imgs=document.querySelectorAll('.mn img'),sw=document.querySelectorAll('.sw button'),q=1,amb='beige';
sw.forEach(function(b,i){{b.onclick=function(){{amb=b.dataset.k;sw.forEach(function(x){{x.classList.toggle('on',x===b)}});imgs.forEach(function(e,k){{e.classList.toggle('on',k===i)}});document.getElementById('cn').textContent=b.dataset.n;
document.querySelectorAll('.kl [data-beige]').forEach(function(e){{var v=e.getAttribute('data-'+amb);if(e.tagName==='IMG')e.src=v;else e.textContent=v}})}}}});
document.querySelectorAll('[data-q]').forEach(function(b){{b.onclick=function(){{q=Math.max(1,q+(+b.dataset.q));document.getElementById('q').textContent=q}}}});
document.getElementById('add').onclick=function(){{var c=document.getElementById('cn').textContent,im=document.querySelector('.mn img.on');window.vaureAjout({{k:'kit-'+amb,n:'Le kit pour commencer',c:c,p:{KIT_PRIX},i:im.getAttribute('src')}},q)}};
var u=new URLSearchParams(location.search).get('c');if(u&&sw[+u])sw[+u].click()}})()</script>
'''
page('produit-kit.html','Le kit pour commencer',f'Une pièce de chaque accessoire de Pilates VAURE : {KIT_PRIX} €.',_kbody,on='col')


# ---------- sources des chiffres de l'accueil : page cachée (aucun lien, non indexée)
page('sources.html','Sources',"Les sources des chiffres cités sur VAURE.",'''
<main>
<section class="ph1"><div class="w rv"><h1>Sources</h1><p>D'où viennent les chiffres de la page d'accueil.</p></div></section>
<div class="w src-l">
  <div class="rv"><h2>61 %</h2><p>Part des Français de 15 ans et plus qui pratiquent une activité physique ou sportive au moins une fois par semaine.</p><p class="src-n">INJEP, Baromètre national des pratiques sportives 2025, enquête menée en juin et juillet 2025 auprès de 4&nbsp;019 personnes.</p></div>
  <div class="rv"><h2>4 ans</h2><p>Le Pilates est le cours le plus réservé au monde sur ClassPass pour la quatrième année de suite.</p><p class="src-n">ClassPass, Look Back Report 2026 (bilan annuel des réservations).</p></div>
  <div class="rv"><h2>95 %</h2><p>Part des adultes de 18 à 64 ans, en France, dont l'activité physique est insuffisante pour protéger leur santé. Seuls 5 % atteignent un niveau suffisant.</p><p class="src-n">Anses, avis du 15 février 2022 sur l'activité physique et la sédentarité, à partir de l'étude INCA 3 (2014-2015).</p></div>
  <div class="rv"><h2>31 %</h2><p>Part des adultes dans le monde qui n'atteignent pas le niveau d'activité physique recommandé, soit près de 1,8 milliard de personnes.</p><p class="src-n">Organisation mondiale de la santé, communiqué du 26 juin 2024 (données 2022, publiées dans The Lancet Global Health).</p></div>
  <div class="rv"><h2>150 min</h2><p>Durée minimale d'activité physique d'intensité modérée conseillée chaque semaine aux adultes.</p><p class="src-n">Organisation mondiale de la santé, Lignes directrices sur l'activité physique et la sédentarité, 2020.</p></div>
  <div class="rv"><h2>25 à 35 €</h2><p>Prix d'une séance de Pilates en studio, relevé lors de l'étude de marché de VAURE. Les calculs du site prennent 30 € par séance.</p></div>
</div>
</main>
<style>.src-l{max-width:820px;padding-bottom:120px}.src-l>div{border-top:1px solid var(--lx-trait);padding:34px 0}.src-l h2{font:300 44px/1 'Jost',sans-serif;letter-spacing:-.02em;margin:0 0 14px}.src-l p{font:300 15.5px/1.7 'Jost',sans-serif;color:var(--lx-doux);margin:0 0 8px}.src-l .src-n{font-size:13px;color:#8A989B}</style>
''', on='')
# ---------- histoire
page('histoire.html','Notre histoire',"Pourquoi VAURE existe, raconté par Léo, son fondateur.",f'''
<main>
<section class="ph1"><div class="w rv"><h1>VAURE, le Pilates <em>chez soi.</em></h1></div></section>
<div class="w hi">
  <div class="bl"><div class="ph rv"><img src="{A}vaure-photo-debardeur-studio.webp" alt="Femme en débardeur noir, genou levé, en plein effort"></div>
    <div class="rv"><h2>La régularité <em>avant tout.</em></h2><p>Le sport fait partie de ma vie. Je fais de la muscu depuis des années, et elle m'a appris une chose : ce qui change vraiment les choses, ce n'est pas une grosse séance de temps en temps.</p><p>C'est la régularité.</p></div></div>
  <div class="bl"><div class="ph rv"><img src="{A}vaure-photo-dos-studio.webp" alt="Femme allongée dans un studio, en brassière blanche"></div>
    <div class="rv"><h2>La découverte <em>du Pilates.</em></h2><p>En cherchant un sport complet à faire chez soi, je suis tombé sur le Pilates. Des mouvements précis et contrôlés, accessibles à tout le monde, qui travaillent le centre du corps et la posture.</p></div></div>
  <figure class="cit rv"><img src="{A}vaure-photo-cours-collectif-nb.webp" alt="Cours collectif en salle, en noir et blanc : une femme et des hommes accroupis, une barre au-dessus de la tête" loading="lazy"><blockquote>« En studio, une séance coûte entre 25 et 35 €, à des horaires qui ne collent pas toujours avec une vie bien remplie. »<cite>Ce qui bloquait</cite></blockquote></figure>
  <div class="bl"><div class="ph rv"><img src="{A}vaure-photo-repos-sol.webp" alt="Femme allongée sur le côté, au repos sur le sol"></div>
    <div class="rv"><h2>Pourquoi j'ai créé VAURE</h2><p>Pour ça : des accessoires de Pilates choisis un par un, que vous achetez seulement si vous en avez besoin. Quand le matériel est à portée de main, la séance est plus facile à lancer.</p>
    <ul class="pr2"><li>Pas de promesse de silhouette : le Pilates travaille le tonus et la posture.</li><li>Les avis viennent de clientes qui ont commandé, et aucun compte à rebours ne vous presse.</li><li>Quelqu'un de l'équipe répond à chacune de vos questions.</li></ul>
    <p style="margin-top:22px;font-family:var(--serif);font-size:22px;color:var(--choco)">Léo, fondateur de VAURE</p></div></div>
  <div class="rv" style="text-align:center"><h2>Commencez par <em>celui qui vous manque.</em></h2><p style="margin:16px auto 30px;color:var(--doux)">Les accessoires d'un cours de Pilates au sol, vendus à l'unité.</p><a class="btn" href="collection.html">Voir la collection</a></div>
</div>
</main>''', on='his')

# ---------- journal
ARTS=[('debuter-pilates-maison','Débuter le Pilates à la maison : le guide simple',"Pas besoin d'être souple ni sportive. Voici comment commencer, pas à pas, avec la place d'un tapis.",'vaure-photo-etirement-brun.webp',4),
('accessoires-pilates','Les accessoires du Pilates, et à quoi ils servent',"Cercle, ballon, bandes, brique : le rôle de chacun, expliqué simplement.",'vaure-photo-tapis-ombre.webp',5),
('15-minutes-par-jour',"Pourquoi 15 minutes par jour valent mieux qu'une heure de temps en temps","La régularité compte plus que l'intensité. Ce que disent les recommandations, et comment tenir.",'vaure-photo-jambes-air.webp',4)]
u=ARTS[0]
gr=''.join(f'<a class="ar2 rv" href="article.html"><div class="ph"><img src="{A}{i}" alt="" loading="lazy"></div><span class="mt">{m} min de lecture</span><h3>{t}</h3><p>{r}</p></a>' for k,(h,t,r,i,m) in enumerate(ARTS[1:]))
page('journal.html','Le journal','Des conseils simples pour pratiquer le Pilates chez vous.',f'''
<main>
<section class="ph1"><div class="w rv"><h1>Lire, puis <em>pratiquer.</em></h1><p>Des conseils simples pour pratiquer le Pilates chez vous : bien commencer, comprendre le matériel, tenir sur la durée.</p></div></section>
<div class="w jl">
  <a class="une rv" href="article.html"><div class="ph"><img src="{A}{u[3]}" alt="Femme en étirement sur un tapis, lumière douce"></div><div><span class="mt">À lire en premier, {u[4]} min</span><h2>{u[1]}</h2><p>{u[2]}</p><span class="lien">Lire l'article</span></div></a>
  <div class="gr">{gr}</div>
</div>
</main>''', on='jou')

page('article.html',u[1],u[2],f'''
<main>
<section class="ph1"><div class="w rv"><h1 style="font-size:clamp(40px,5vw,68px);max-width:14em;margin:0 auto">Débuter le Pilates <em>à la maison.</em></h1><p>{u[2]}</p></div></section>
<div class="w art"><div class="cv rv"><img src="{A}vaure-photo-bande-tapis-vert.webp" alt="Bande élastique, casque et boisson posés sur un tapis au soleil"></div>
<article class="tx2">
<p>Le Pilates a une réputation : il faudrait être souple, déjà sportive, ou aller en studio. Ce n'est pas vrai. C'est justement une méthode faite pour commencer doucement.</p>
<h2>1. Choisissez un endroit et une heure</h2><p>La place d'un tapis suffit : un coin du salon, de la chambre. Le plus important, c'est l'heure. Le matin avant le café, à midi, ou le soir avant le dîner : choisissez le moment que vous pouvez tenir tous les jours.</p>
<h2>2. Commencez court</h2><p>15 minutes suffisent pour commencer. Une séance courte que vous faites vraiment vaut mieux qu'une heure que vous repoussez.</p>
<h2>3. Apprenez d'abord les bases</h2><p>Respiration, position du bassin, centre du corps : ces trois gestes reviennent dans presque tous les exercices. Prenez le temps de les apprendre, le reste viendra plus facilement.</p>
<h2>4. Allez lentement</h2><p>En Pilates, on ne cherche pas la vitesse. Un mouvement lent et contrôlé fait davantage travailler qu'un mouvement rapide. Si c'est trop dur, prenez la version plus facile : c'est fait pour ça.</p>
<h2>5. Cochez vos jours</h2><p>Notez chaque séance faite. Voir les jours cochés s'aligner donne envie de continuer. Vous en ratez une ? Vous reprenez le lendemain, sans culpabiliser.</p>
<p><em>En cas de grossesse, de douleur ou de problème de dos, demandez l'avis d'un professionnel de santé avant de commencer.</em></p>
<div class="enc"><div><b>La collection VAURE</b><p style="margin:4px 0 0;color:var(--doux);font-size:15px">Tous les accessoires, vendus à l'unité.</p></div><a class="btn" href="collection.html">Voir</a></div>
</article></div>
</main>''', on='jou')

# ---------- panier
page('panier.html','Panier','Votre panier VAURE.',f'''
<main class="w">
<section class="ph1" style="text-align:left;padding-bottom:40px"><h1>Votre <em>panier.</em></h1></section>
<div class="cp2" data-plein hidden>
  <table><thead><tr><th>Article</th><th>Quantité</th><th style="text-align:right">Total</th></tr></thead><tbody data-lignes></tbody></table>
  <aside class="rs"><div class="tt"><span>Sous-total</span><span class="st">0 €</span></div><small>Livraison calculée à l'étape suivante, selon votre adresse.</small>
  <a class="btn" href="commande.html">Passer commande</a>
  <ul><li>Livraison suivie</li><li>30 jours pour changer d'avis</li><li>Paiement en une fois, pas d'abonnement</li></ul></aside>
</div>
<div class="pvide" data-vide><p>Votre panier est vide pour le moment.</p><a class="btn" href="collection.html">Voir la collection</a></div>
</main>
<section class="cp col"><div class="w"><div class="top rv"><div><h2>Les autres <em>essentiels.</em></h2></div></div>
<div class="cgrid">{''.join(vcard(q) for q in PRODUITS[:4])}</div></div></section>''')

# ---------- contact
page('compte.html','Mon compte','Connectez-vous pour suivre vos commandes et vos colis.',f'''
<main>
<section class="ph1"><div class="w rv"><h1>Vos commandes, <em>en un coup d'œil.</em></h1><p>Connectez-vous pour retrouver vos commandes et suivre votre colis, sans mot de passe à retenir.</p></div></section>
<div class="w cpt">
  <div class="bx rv"><h2>Se connecter</h2><p>Avec votre compte Google, Apple, ou simplement votre e-mail.</p>
    <div class="so2"><button type="button"><svg viewBox="0 0 24 24"><path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.4h6.5a5.6 5.6 0 0 1-2.4 3.7v3h3.9c2.3-2.1 3.5-5.2 3.5-8.8z"/><path fill="#34A853" d="M12 24c3.2 0 6-1.1 8-2.9l-3.9-3c-1.1.7-2.5 1.2-4.1 1.2-3.1 0-5.8-2.1-6.7-5H1.3v3.1A12 12 0 0 0 12 24z"/><path fill="#FBBC05" d="M5.3 14.3a7.2 7.2 0 0 1 0-4.6V6.6h-4a12 12 0 0 0 0 10.8l4-3.1z"/><path fill="#EA4335" d="M12 4.8c1.8 0 3.3.6 4.6 1.8l3.4-3.4A12 12 0 0 0 1.3 6.6l4 3.1c.9-2.9 3.6-4.9 6.7-4.9z"/></svg> Continuer avec Google</button><button type="button"><svg viewBox="0 0 24 24"><path fill="currentColor" d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9a4.8 4.8 0 0 0-3.8-2c-1.6-.2-3.1.9-3.9.9s-2-.9-3.4-.9a5 5 0 0 0-4.2 2.6c-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6s1.8-.8 3.3-.8 2 .8 3.4.8 2.2-1.3 3.1-2.5a10.6 10.6 0 0 0 1.4-2.9 4.4 4.4 0 0 1-2.6-4.1zM13.9 5c.7-.9 1.2-2.1 1.1-3.3-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.2 1.2.1 2.3-.6 3-1.5z"/></svg> Continuer avec Apple</button></div>
    <div class="ou">ou</div>
    <form class="fm" onsubmit="return false"><label>Votre e-mail<input type="email" autocomplete="email"></label><button class="btn" type="submit">Recevoir un code</button></form>
    <small>Vous recevez un code à 6 chiffres par e-mail. Pas de compte à créer : il est créé à votre première connexion.</small>
  </div>
  <div class="rv"><span class="ex">Exemple : ce que vous verrez une fois connectée</span>
    <div class="cmd"><div class="h"><b>Commande n° 1001</b><small>Passée le 12 janvier</small></div>
      <div class="it"><img src="{A}vaure-photo-piece-cercle.webp" alt=""><div><b style="color:var(--choco)">Le cercle</b><br><small style="margin:0">Quantité 1</small></div></div>
      <div class="stp"><span class="on">Confirmée</span><span class="on">Expédiée</span><span class="on">En cours de livraison</span><span>Livrée</span></div>
      <a class="btn" href="#">Suivre mon colis</a>
    </div>
    <ul><li>Toutes vos commandes et leurs factures</li><li>Le suivi du colis dès l'expédition</li><li>Vos adresses enregistrées pour aller plus vite</li><li>Une demande de retour en quelques clics</li></ul>
  </div>
</div>
</main>''', on='')

page('contact.html','Contact','Une question avant ou après votre commande ? Écrivez-nous.',f'''
<main>
<section class="ph1"><div class="w rv"><h1>Une <em>question ?</em></h1><p>Sur un accessoire, une commande ou un retour : écrivez-nous, quelqu'un de l'équipe vous répond.</p></div></section>
<div class="w ct2">
  <div class="rv"><div class="ph cph"><img src="{A}vaure-photo-tapis-roule-brun.webp" alt="Tapis que l'on déroule avant la séance"></div><div class="ph0"><h2>Une vraie personne <em>vous répond.</em></h2><p>Pas de robot ni de réponse toute faite. Donnez-nous votre numéro de commande si vous en avez un, ça nous aide à aller plus vite.</p></div></div>
  <div class="rv"><p class="ctm">Écrivez-nous directement à <a href="mailto:contact@studio-vaure.com">contact@studio-vaure.com</a>, ou remplissez ce formulaire : votre messagerie s'ouvrira avec le message prêt à partir.</p><form class="fm" id="ctf">
    <label>Votre prénom<input type="text" name="prenom" autocomplete="given-name" required></label>
    <label>Votre e-mail<input type="email" name="email" autocomplete="email" required></label>
    <label>Sujet<select name="sujet"><option>Une question sur un accessoire</option><option>Ma commande</option><option>Un retour</option><option>Autre</option></select></label>
    <label>Numéro de commande (si vous en avez un)<input type="text" name="cmd"></label>
    <label>Votre message<textarea name="message" required minlength="10"></textarea></label>
    <button class="btn">Préparer mon message</button>
  </form>
  <div class="ctok" id="ctok" hidden role="status" tabindex="-1"><h2>Votre messagerie <em>s'est ouverte.</em></h2><p>Le message est prêt, adressé à <a href="mailto:contact@studio-vaure.com">contact@studio-vaure.com</a>. Il ne reste qu'à l'envoyer. Si rien ne s'est ouvert, écrivez-nous directement à cette adresse.</p></div>
  <script>(function(){{var f=document.getElementById('ctf'),ok=document.getElementById('ctok');f.addEventListener('submit',function(e){{e.preventDefault();if(!f.checkValidity()){{f.reportValidity();return}}var d=new FormData(f),s=(d.get('sujet')||'Question')+(d.get('cmd')?' (commande '+d.get('cmd')+')':''),b=(d.get('message')||'')+'\\n\\n'+(d.get('prenom')||'')+'\\n'+(d.get('email')||'');location.href='mailto:contact@studio-vaure.com?subject='+encodeURIComponent(s)+'&body='+encodeURIComponent(b);f.hidden=true;ok.hidden=false;ok.focus()}})}})();</script>
  <div class="li2"><a href="faq.html">Questions fréquentes</a><a href="livraison.html">Livraison</a><a href="retours.html">Retours et remboursements</a></div></div>
</div>
</main>''')

# ---------- livraison / retours
def txt(fn,ey,t1,t2,intro,inner):
    page(fn,ey,intro,f'''<main><section class="ph1"><div class="w rv"><h1>{t1} <em>{t2}</em></h1><p>{intro}</p></div></section>
<div class="w"><article class="tx2 rv">{inner}
<div class="enc"><div><b>Une autre question ?</b></div><a class="btn" href="contact.html">Nous écrire</a></div></article></div></main>''')
txt('livraison.html','Livraison','Livraison','suivie.',"Votre commande est livrée avec suivi, en un seul colis.",
'''<h2>Délais</h2><p>Préparation : 1 à 3 jours ouvrés, puis transport. La date de livraison estimée pour votre adresse est indiquée avant le paiement, et votre numéro de suivi vous est envoyé par e-mail dès l'expédition.</p>
<h2>Frais</h2><p>Les frais de livraison sont calculés selon votre adresse et affichés clairement avant la validation de la commande. Aucun frais caché.</p><p>Hors Union européenne, des droits de douane ou des taxes locales peuvent être demandés à la livraison par le transporteur.</p>
<h2>Suivi</h2><p>Vous pouvez suivre votre colis à tout moment sur la page Suivre ma commande, avec votre numéro de commande et votre e-mail.</p>''')
txt('retours.html','Retours et remboursements','30 jours pour','changer d\'avis.',"Vous avez 30 jours après réception pour changer d'avis (la loi en impose 14).",
'''<h2>Comment faire</h2><ol><li>Écrivez-nous à <a href="mailto:contact@studio-vaure.com">contact@studio-vaure.com</a> ou via le <a href="contact.html">formulaire de contact</a> avec votre numéro de commande.</li><li>Nous vous envoyons l'adresse de retour.</li><li>Renvoyez l'article non utilisé, dans son emballage d'origine.</li></ol>
<h2>Remboursement</h2><p>Sous 14 jours après réception du retour, sur le moyen de paiement utilisé.</p>
<h2>Article abîmé ou manquant</h2><p>Envoyez-nous une photo à <a href="mailto:contact@studio-vaure.com">contact@studio-vaure.com</a> ou via le <a href="contact.html">formulaire de contact</a> : nous trouvons une solution rapidement.</p>''')

# ---------- pages légales (texte à fournir par l'entreprise : aucune donnée personnelle dans le dépôt)
_LEG="<p>Cette page sera remplie avec les informations de l'entreprise avant l'ouverture de la boutique.</p>"
txt('mentions.html','Mentions légales','Mentions','légales.',"Les informations sur l'éditeur du site et son hébergeur.",'<h2>Éditeur</h2>'+_LEG+"<h2>Nous contacter</h2><p>Par e-mail : <a href='mailto:contact@studio-vaure.com'>contact@studio-vaure.com</a>.</p><h2>Hébergement</h2><p>La boutique est hébergée par Shopify.</p>")
txt('cgv.html','Conditions générales de vente','Conditions','de vente.',"Les règles de la commande, du paiement, de la livraison et des retours.","<h2>Commande et paiement</h2><p>Les prix sont affichés en euros. Le paiement se fait en une fois, sans abonnement.</p><h2>Livraison</h2><p>Voir la page <a href=\"livraison.html\">Livraison</a>.</p><h2>Retours</h2><p>Vous avez 30 jours après réception pour changer d'avis. Voir la page <a href=\"retours.html\">Retours</a>.</p><h2>Le reste</h2>"+_LEG)
txt('confidentialite.html','Confidentialité','Vos','données.',"Ce que nous faisons de vos informations.","<p>Vos informations servent à préparer et livrer votre commande, et à vous écrire si vous vous inscrivez aux nouvelles. Elles ne sont jamais vendues.</p>"+_LEG)

# ---------- commande : aperçu du tunnel d'achat (le vrai paiement se fait sur Shopify)
page('commande.html','Commande',"Finaliser votre commande VAURE.",'''
<main class="w cmd">
<section class="ph1" style="text-align:left;padding-bottom:30px"><h1>Votre commande</h1></section>
<div class="cmd-g" data-plein hidden>
  <form class="cmd-f" novalidate>
    <ol class="cmd-et" aria-label="Étapes"><li class="on">Coordonnées</li><li>Livraison</li><li>Paiement</li></ol>
    <fieldset data-e="0"><legend>Vos coordonnées</legend>
      <label>E-mail<input type="email" name="email" autocomplete="email" required></label>
      <div class="cmd-2"><label>Prénom<input name="prenom" autocomplete="given-name" required></label><label>Nom<input name="nom" autocomplete="family-name" required></label></div>
      <label>Téléphone (pour le transporteur)<input type="tel" name="tel" autocomplete="tel"></label>
      <button class="btn" type="button" data-suiv>Continuer</button></fieldset>
    <fieldset data-e="1" hidden><legend>Adresse de livraison</legend>
      <label>Adresse<input name="adr" autocomplete="address-line1" required></label>
      <label>Complément (facultatif)<input name="adr2" autocomplete="address-line2"></label>
      <div class="cmd-2"><label>Code postal<input name="cp" autocomplete="postal-code" required></label><label>Ville<input name="ville" autocomplete="address-level2" required></label></div>
      <label>Pays<select name="pays" autocomplete="country-name"><option>France</option><option>Belgique</option><option>Suisse</option><option>Luxembourg</option></select></label>
      <p class="cmd-n">Livraison suivie, en un seul colis. Les frais sont calculés selon votre adresse, à l'étape du paiement.</p>
      <div class="cmd-b"><button class="lien" type="button" data-prec>Retour</button><button class="btn" type="button" data-suiv>Continuer</button></div></fieldset>
    <fieldset data-e="2" hidden><legend>Paiement</legend>
      <p>Le paiement se fait sur la page de paiement sécurisé de Shopify.</p>
      <p class="cmd-av" role="note">Ceci est un aperçu du site. Aucune commande n'est créée et aucun paiement n'est demandé ici.</p>
      <div class="cmd-b"><button class="lien" type="button" data-prec>Retour</button><button class="btn" type="button" disabled>Payer sur Shopify</button></div></fieldset>
  </form>
  <aside class="cmd-r"><p class="cmd-h">Récapitulatif</p><div data-recap></div>
    <div class="tt"><span>Sous-total</span><span class="st">0 €</span></div>
    <div class="tt cmd-lv"><span>Livraison</span><span>Calculée au paiement</span></div>
    <a class="lien" href="panier.html">Modifier le panier</a></aside>
</div>
<div class="pvide" data-vide><p>Votre panier est vide pour le moment.</p><a class="btn" href="collection.html">Voir la collection</a></div>
</main>
<script>(function(){var f=document.querySelector('.cmd-f');if(!f)return;var fs=f.querySelectorAll('fieldset'),et=f.querySelectorAll('.cmd-et li'),e=0;
function va(n){fs.forEach(function(x,i){x.hidden=i!==n});et.forEach(function(x,i){x.classList.toggle('on',i===n);x.classList.toggle('fait',i<n)});e=n;var l=fs[n].querySelector('input,select');if(l)l.focus();window.scrollTo({top:0,behavior:'smooth'})}
f.addEventListener('click',function(ev){var b=ev.target.closest('[data-suiv],[data-prec]');if(!b)return;
if(b.hasAttribute('data-prec')){va(e-1);return}
var bad=[].filter.call(fs[e].querySelectorAll('[required]'),function(i){return !i.checkValidity()});if(bad.length){bad[0].reportValidity();bad[0].focus();return}va(e+1)});
var P=[];try{P=JSON.parse(localStorage.getItem('vaure_panier'))||[]}catch(x){}
document.querySelector('[data-recap]').innerHTML=P.map(function(x){return '<div class="cmd-l"><span class="cmd-i"><img src="'+x.i+'" alt=""><i>'+x.q+'</i></span><div><b>'+x.n+'</b><small>'+(x.c||'')+'</small></div><span>'+(x.p*x.q)+'\u00a0€</span></div>'}).join('')})();</script>''')

# ---------- FAQ
FAQ=[('Les accessoires',[
 ("Comment sont vendus les accessoires ?","À l'unité, sans abonnement : vous prenez seulement ce qui vous manque. Il existe aussi un kit, avec une pièce de chaque, à 580 €."),
 ("Combien coûtent-ils ?","Le petit ballon coûte 25 €, la brique 29 €, les 3 bandes 32 €, le cercle 39 €. Les bracelets lestés coûtent 59 € la paire. Les poids, la paire : 49 € (1 kg), 55 € (1,5 kg), 65 € (2 kg), 75 € (2,5 kg). L'anneau : 99 € (5 lb), 109 € (8 lb), 129 € (10 lb), 149 € (15 lb). Le tapis coûte 89 €, la barre ondulée 159 € (15 kg) ou 229 € (25 kg). Vous payez une fois, sans abonnement."),
 ("J'ai un petit appartement, j'ai la place ?","Oui : la place d'un tapis suffit, et tout se range dans un placard."),
 ("On trouve des accessoires moins chers ailleurs. Pourquoi VAURE ?","C'est vrai. Nous vendons peu de pièces, dans des coloris sobres qui restent dans un salon sans détonner, et nous répondons à vos questions avant et après l'achat. Si une pièce ne vous convient pas, vous avez 30 jours pour la renvoyer.")]),
('Le Pilates à la maison',[
 ("Je suis débutante, c'est pour moi ?","Oui. Le cercle, la brique et le ballon servent aux mouvements de base du Pilates au sol, faits pour débuter chez soi."),
 ("Est-ce que ça remplace un cours en studio ?","Non, ce n'est pas le but. VAURE vous permet de pratiquer chez vous entre deux cours, ou quand le studio n'est pas possible.")]),
('Sécurité',[("Y a-t-il des contre-indications ?","Commencez toujours par un échauffement. En cas de grossesse, de douleur ou de problème de dos, demandez l'avis d'un professionnel de santé avant de commencer. VAURE parle de tonus, de posture et de bien-être, jamais de promesse médicale.")]),
('Commande',[("Quels sont les délais de livraison ?",'La date estimée pour votre adresse est affichée avant le paiement. Tous les détails sont sur la page <a href="livraison.html">Livraison</a>.'),
 ("Et si un accessoire ne me convient pas ?",'Vous avez 30 jours après réception pour le retourner. Voir <a href="retours.html">Retours et remboursements</a>.')])]
fq=''.join(f'<h2 class="rv">{g}</h2><div class="acc rv">'+''.join(f'<details><summary>{q}</summary><div class="ct">{r}</div></details>' for q,r in it)+'</div>' for g,it in FAQ)
page('faq.html','Questions fréquentes','Les réponses aux questions que l\'on se pose avant de commander chez VAURE.',f'''<main><section class="ph1"><div class="w rv"><h1>Questions <em>fréquentes.</em></h1></div></section>
<div class="w"><div class="fq">{fq}<div class="tx2" style="padding:40px 0 0;max-width:none"><div class="enc"><div><b>Vous ne trouvez pas votre réponse ?</b></div><a class="btn" href="contact.html">Nous écrire</a></div></div></div></div></main>''')

# ---------- recherche
page('recherche.html','Recherche','Rechercher sur VAURE.',f'''<main><section class="ph1"><div class="w rv"><h1>Que <em>cherchez-vous ?</em></h1></div></section>
<div class="w"><form class="sr" id="srf" action="recherche.html" role="search"><input type="search" name="q" id="srq" placeholder="Cercle, bandes, brique…" autocomplete="off" aria-label="Rechercher un accessoire"><button class="lien" style="background:none;border:0;color:var(--choco);cursor:pointer">Rechercher</button></form>
<div class="sug2"><span>Suggestions</span><button type="button">Cercle</button><button type="button">Bandes</button><button type="button">Brique</button><button type="button">Ballon</button><button type="button">Débuter</button></div>
<p class="nbr" id="srn" role="status">Tous les accessoires VAURE</p>
<h2 class="vh">Résultats</h2><div class="cgrid" id="srg">{''.join(card(p) for p in PRODUITS)}</div>
<div class="srv" id="srv" hidden><p>Aucun accessoire ne correspond. Essayez un autre mot, ou <a href="contact.html">écrivez-nous</a> : quelqu'un de l'équipe vous répond.</p></div></div></main>
<script>
(function(){{var K={{'cercle':'anneau magic circle debuter','bandes':'elastique elastiques resistance debuter','brique':'bloc yoga debuter','ballon':'balle debuter','anneau':'ring cercle lb poids','poids':'haltere halteres kg lest','bracelets':'lest lestes cheville poignet poids','barre':'bar ondulee lestee kg poids','tapis':'mat sol yoga','tapisepais':'tapis mat sol yoga epais confort tpe','rouleau':'foam roller mousse massage','kitmarron':'kit lot pack marron complet cadeau','coffret':'pack coffret boite cadeau chaussettes sangle','planche':'board reformer resistance corde rose violet noir'}};
var q=document.getElementById('srq'),n=document.getElementById('srn'),v=document.getElementById('srv'),cs=[].slice.call(document.querySelectorAll('#srg .pc'));
function nm(t){{return t.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')}}
function kw(c){{var h=c.getAttribute('href');for(var k in K)if(h.indexOf(k)>=0||(k==='planche'&&h==='produit.html'))return K[k];return ''}}
function f(){{var t=nm(q.value.trim()),k=0;cs.forEach(function(c){{var ok=!t||nm(kw(c)+' '+c.textContent).indexOf(t)>=0;c.hidden=!ok;if(ok)k++}});
n.textContent=t?(k+(k>1?' résultats':' résultat')+' pour « '+q.value.trim()+' »'):'Tous les accessoires VAURE';v.hidden=k>0;n.hidden=k===0}}
var p=new URLSearchParams(location.search).get('q');if(p)q.value=p;f();
q.addEventListener('input',f);document.getElementById('srf').addEventListener('submit',function(e){{e.preventDefault();f()}});
document.querySelectorAll('.sug2 button').forEach(function(b){{b.onclick=function(){{q.value=b.textContent;f();q.focus()}}}});}})();
</script>''')

# ---------- 404
page('404.html','Page introuvable','Cette page n\'existe pas.',f'''<main class="e404"><div class="tx3 rv"><span class="n">404</span><h1>Cette page <em>n'existe pas.</em></h1><p>Le lien est peut-être ancien. La collection, elle, est toujours là.</p><a class="btn" href="collection.html" style="align-self:flex-start">Voir la collection</a></div>
</main>''')
# ---------- accueil : liens, menu mobile, panier latéral, pied de page communs
s=open('index.html').read()
if 'id="mm"' not in s:
    h0=s.index('<header');h1=s.index('</header>')+9
    hd=header()
    hd=hd.replace('<header class="hd so">','<header class="hd">')
    s=s[:h0]+hd.strip()+s[h1:]
    f0=s.index('<footer');f1=s.index('</footer>')+9
    s=s[:f0]+FOOTER.strip()+s[f1:]
    s=s.replace('</body>',JS+'</body>')
    s=s.replace('href="produit.html"','href="produit.html"')
    s=s.replace('<style>','<style>'+EXTRA.split('/* collection */')[0].replace('.hd.so{position:sticky;top:0;background:var(--neige);color:var(--choco);border-bottom:1px solid var(--beige)}',''),1)
    # cartes produits de l'accueil vers leurs fiches
    for p in PRODUITS:
        s=s.replace(f'<a class="pc rv" href="#"><div class="im"><img src="../shopify/assets/{p.get("ph_grid",p["ph"])}"',f'<a class="pc rv" href="{purl(p)}"><div class="im"><img src="../shopify/assets/{p.get("ph_grid",p["ph"])}"')
    s=s.replace('<a class="lien" href="#">Notre histoire</a>','<a class="lien" href="histoire.html">Notre histoire</a>')
    open('index.html','w').write(s)
print('ok')

# ---------- accueil : remet à jour le panier latéral, son style et le script commun
s=open('index.html').read()
a=s.index('<div class="pa" id="pa"');b=s.index('</div></div>',s.index('</footer>',a))+len('</div></div>')
s=s[:a]+PA_HTML.strip()+s[b:]
a=s.index('<script>\n(function(){\nfunction op(id)');b=s.index('})();\n</script>',a)+len('})();\n</script>')
s=s[:a]+JS.strip()+s[b:]
a=s.index('.pa .li{');b=s.index('}',s.index('.pa footer .btn{',a))+1
nc=EXTRA[EXTRA.index('.pa .li{'):EXTRA.index('}',EXTRA.index('.pa .cnt{'))+1]
s=s[:a]+nc+s[b:]
open('index.html','w').write(s)
print('ok')

# ---------- accueil : couche d'animation
s=open('index.html').read()
import re as _re
s=_re.sub(r'<script>document.documentElement.classList.add\("mo"\)</script>','',s)
s=_re.sub(r'<style id="motion">.*?</style>','',s,flags=_re.S)
s=_re.sub(r'<script id="motionjs">.*?</script>\n?','',s,flags=_re.S)
s=s.replace('</head>',MHEAD+'<style id="motion">'+MCSS+'</style>\n</head>',1)
s=s.replace('</body>',MJS.replace('<script>','<script id="motionjs">',1)+'</body>',1)
open('index.html','w').write(s)
print('motion ok')

# ---------- typographie française : espace fine insécable avant ? ! ; : » et après «
import glob as _g, re as _re
def _typo(t):
    t=_re.sub(r'(?<=\S)[  ](?=[?!;:»])',' ',t).replace('&nbsp;?',' ?').replace('&nbsp;!',' !').replace('&nbsp;:',' :')
    t=_re.sub(r'«[  ]','« ',t)
    return t
for _f in _g.glob('*.html'):
    if _f.startswith('rendu'): continue
    s=open(_f).read()
    parts=_re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)',s,flags=_re.S)
    s=''.join(p if (i%2) else _typo(p) for i,p in enumerate(parts))
    open(_f,'w').write(s)
print('typo ok')

# ---------- accueil : carte en verre sur la vidéo
s=open('index.html').read()
s=_re.sub(r'<style id="verre">.*?</style>','',s,flags=_re.S)
s=_re.sub(r'<script id="verrejs">.*?</script>\n?','',s,flags=_re.S)
s=_re.sub(r'\s*<div class="vr".*?<!--/vr-->','',s,flags=_re.S)
s=s.replace('</head>','<style id="verre">'+open('verre.css').read()+'</style>\n</head>',1)
# (16/12) plus de vidéo ni de carte en verre dans l'accueil : voir le bloc « une »
open('index.html','w').write(s)
print('verre ok')

# ---------- couche épurée (en dernier, sur toutes les pages)
EPURE=open('epure.css').read()
for _f in _g.glob('*.html'):
    if _f.startswith('rendu'): continue
    s=open(_f).read()
    s=_re.sub(r'<style id="epure">.*?</style>\n?','',s,flags=_re.S)
    s=s.replace('family=Jost:wght@300;400;500&display','family=Jost:wght@300;400;500&display')
    s=s.replace('</head>','<style id="epure">'+EPURE+'</style>\n</head>',1)
    open(_f,'w').write(s)
print('epure ok')

# ---------- accueil : la collection posée sur un tapis, à l'échelle
s=open('index.html').read()
s=_re.sub(r'<style id="tapis">.*?</style>\n?','',s,flags=_re.S)
s=_re.sub(r'<script id="tapisjs">.*?</script>\n?','',s,flags=_re.S)
s=_re.sub(r'<!--tapis-->.*?<!--/tapis-->','<!--TAPIS-->',s,flags=_re.S)
_c=s.index('id="collection"');_g=s.find('<div class="grid">',_c)
if _g>=0 and '<!--TAPIS-->' not in s:
    _e=s.index('</div>\n</div></section>',_g)
    s=s[:_g]+'<!--TAPIS-->'+s[_e+len('</div>'):]
s=s.replace('<!--TAPIS-->',open('tapis.html').read().strip())
s=s.replace('<style id="epure">','<style id="tapis">'+open('tapis.css').read()+'</style>\n<style id="epure">',1)
s=s.replace('</body>','<script id="tapisjs">'+open('tapis.js').read()+'</script>\n</body>',1)
open('index.html','w').write(s)
print('tapis ok')

# ---------- phrase illustrée, FAQ sombre, nom géant dans le pied
NUIT=open('nuit.css').read()
import glob as _gl
for _f in _gl.glob('*.html'):
    if _f.startswith('rendu') or _f in ('phrase.html','tapis.html','verre.html'): continue
    s=open(_f).read()
    s=_re.sub(r'<style id="nuit">.*?</style>\n?','',s,flags=_re.S)
    s=_re.sub(r'<div class="geant".*?<!--/geant-->','',s,flags=_re.S)
    s=s.replace('</head>','<style id="nuit">'+NUIT+'</style>\n</head>',1)
    _m=_re.search(r'<svg class="lg".*?</svg>',s,flags=_re.S)
    if _m and '<div class="bas">' in s:
        _svg=_m.group(0).replace('class="lg"','aria-hidden="true"').replace(' role="img" aria-label="VAURE"','').replace('var(--logoE,#3FA3A9)','#5FB3B8')
        s=s.replace('<div class="bas">','<div class="geant" aria-hidden="true">'+_svg+'</div><!--/geant-->\n  <div class="bas">',1)
    if _f=='index.html':
        s=_re.sub(r'<!--phr-->.*?<!--/phr-->\n?','',s,flags=_re.S)
        _b=s.index('<section class="ess"')
        s=s[:_b]+'<!--phr-->'+open('phrase.html').read().strip()+'<!--/phr-->\n'+s[_b:]
        _nl=_re.search(r'<section class="nl">.*?</section>\n*',s,flags=_re.S)
        if _nl and s.index('<section class="fq">')<_nl.start():
            blk=_nl.group(0); s=s[:_nl.start()]+s[_nl.end():]
            _q=s.index('<section class="fq">'); s=s[:_q]+blk+s[_q:]
    open(_f,'w').write(s)
print('nuit ok')

# ---------- accueil : rangée « Toute la collection » (suit PRODUITS) + étiquette en verre
s=open('index.html').read()
s=_re.sub(r'<!--car-->.*?<!--/car-->\n?','',s,flags=_re.S)
_ch='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M15 5l-7 7 7 7"/></svg>'
_car=('<!--car--><div class="car rv"><div class="car-h"><h3>Toute la <em>collection.</em></h3><div class="car-n">'
  '<button type="button" aria-label="Accessoires précédents" data-c="-1">'+_ch+'</button>'
  '<button type="button" aria-label="Accessoires suivants" data-c="1" style="transform:scaleX(-1)">'+_ch+'</button>'
  '<a class="lien" href="collection.html">Tout voir</a></div></div>'
  '<div class="car-r" id="carr">'+''.join(card(p,cls='pc') for p in PRODUITS)+'</div></div><!--/car-->')
s=s.replace('<!--/tapis-->','<!--/tapis-->\n'+_car,1)
s=_re.sub(r'<span class="chip">.*?</span>','',s)
_i=s.index('vaure-photo-allongee-blanc.webp'); _j=s.index('</div>',_i)
s=s[:_j]+'<span class="chip">La place d\'un tapis suffit.</span>'+s[_j:]
s=_re.sub(r'<script id="carjs">.*?</script>\n?','',s,flags=_re.S)
s=s.replace('</body>','<script id="carjs">'+open('car.js').read()+'</script>\n</body>',1)
open('index.html','w').write(s)
print('car ok')

import html as _html
# ---------- accueil : la gamme lestée, vitrine du plus léger au plus exigeant
import json as _json
s=open('index.html').read()
s=_re.sub(r'<!--lst-->.*?<!--/lst-->\n?','',s,flags=_re.S)
s=_re.sub(r'<style id="lest">.*?</style>','',s,flags=_re.S)
s=_re.sub(r'<script id="rwjs">.*?</script>\n?','',s,flags=_re.S)
_C3=[['Gris-vert','#B5D3CF','grisvert'],['Beige','#E4DDCB','beige'],['Noir','#1d1d1f','noir']]
_RW=[dict(h='bracelets',n='Les bracelets lestés',kg='450 g chacun',big='450<i> g</i>',d="À enrouler autour des chevilles ou des poignets. Vos mains restent libres. Vendus par paire.",p=59,pl='59 €',t='',u='produit-bracelets.html',img='vaure-detoure-bracelets-{c}.webp',th='vaure-piece-bracelets-{c}.webp',col=[['Thé au lait','#A89482','thelait'],['Blanc','#EEEAE2','blanc']]),
     dict(h='poids',n='Les poids',kg='1 kg chacun',big='1<i> kg</i>',d="Un dans chaque main pendant les exercices de bras. Vendus par paire.",p=49,pl='49 €',t='1 kg',u='produit-poids.html',img='vaure-detoure-poids-1kg-{c}.webp',th='vaure-piece-poids-1kg-{c}.webp',col=_C3),
     dict(h='poids',n='Les poids',kg='1,5 kg chacun',big='1,5<i> kg</i>',d="Le cran au-dessus, même forme. Quand 1 kg devient facile. Vendus par paire.",p=55,pl='55 €',t='1,5 kg',u='produit-poids.html',img='vaure-detoure-poids-15kg-{c}.webp',th='vaure-piece-poids-15kg-{c}.webp',col=[_C3[1],_C3[0],_C3[2]]),
     dict(h='anneau',n="L'anneau",kg='5 lb ou 8 lb',big='5<i> lb</i>',d="Tenu à deux mains, debout ou au sol. Le niveau 8 lb se choisit sur sa fiche.",p=99,pl='99 €',t='5 lb',u='produit-anneau.html',img='vaure-detoure-anneau-5lb-{c}.webp',th='vaure-piece-anneau-5lb-{c}.webp',col=[_C3[2],_C3[0],_C3[1]])]
_ch='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M15 5l-7 7 7 7"/></svg>'
_lst=('<!--lst--><section class="lst" aria-labelledby="lst-t"><div class="w"><div class="lt-h rv"><h2 id="lst-t">Un peu plus lourd, <em>quand vous êtes prête.</em></h2>'
  '<p>Les mêmes exercices, avec un peu de charge en plus. On commence par 450 g aux chevilles, on passe aux poids, puis à l\'anneau.</p></div>'
  '<div class="rw rv" id="rw" tabindex="-1" data-a="'+A+'" data-items="'+_html.escape(_json.dumps(_RW,ensure_ascii=False))+'">'
  '<div class="rw-sc"><div class="rw-big" aria-hidden="true"></div><div class="rw-big fr" aria-hidden="true"></div>'
  +''.join(f'<div class="rw-it"><img src="{A}{d["img"].replace("{c}",d["col"][0][2])}" alt="{d["n"]}, {d["kg"]}" loading="lazy"></div>' for d in _RW)
  +'</div><div class="rw-pn" aria-live="polite"><div class="kg"></div><h3></h3><p></p><div class="lab">Coloris : <span class="cn"></span></div><div class="rw-sw"></div>'
  '<div class="rw-ac"><span class="px"></span><a class="btn" href="#">Ajouter au panier</a></div><a class="lien" href="#">Voir la fiche</a></div>'
  '</div><div class="rw-nav rv"><button type="button" data-c="-1" aria-label="Plus léger">'+_ch+'</button>'
  '<div class="rw-r" role="group" aria-label="Du plus léger au plus exigeant"><i></i>'+''.join(f'<button type="button">{d["kg"].replace(" chacun","").replace("5 lb ou 8 lb","5 ou 8 lb")}</button>' for d in _RW)+'</div>'
  '<button type="button" data-c="1" aria-label="Plus exigeant" style="transform:scaleX(-1)">'+_ch+'</button></div>'
  '</div></section><!--/lst-->\n')
s=s.replace('<section class="ess"',_lst+'<section class="ess"',1)
s=s.replace('</head>','<style id="lest">'+open('lest.css').read()+'</style>\n</head>',1)
s=s.replace('</body>','<script id="rwjs">'+open('rw.js').read()+'</script>\n</body>',1)
open('index.html','w').write(s)
print('lest ok')

# ---------- moins « modèle » : titres sans fin en italique ni point final (sauf l'accroche), feuille humain.css
import glob as _gl2
for _f in _gl2.glob('*.html'):
    if _f in ('verre.html','tapis.html','phrase.html'): continue
    _s=open(_f).read()
    def _tt(m):
        t=m.group(0)
        if 'Voici le reste' in t: return t
        t=t.replace('<em>','').replace('</em>','')
        t=_re.sub(r'(?<!\.)\.(\s*</h[123]>)$',r'\1',t)
        return t
    _s=_re.sub(r'<h([123])\b[^>]*>(?:(?!</h\1>).)*</h\1>',_tt,_s,flags=_re.S)
    _s=_re.sub(r'<style id="humain">.*?</style>','',_s,flags=_re.S)
    _s=_s.replace('</head>','<style id="humain">'+open('humain.css').read()+'</style>\n</head>',1)
    open(_f,'w').write(_s)
print('humain ok')

# ---------- accueil : ouverture photo + anneau, vidéo déplacée dans « La séance commence » (une.css, une.js)
s=open('index.html').read()
s=_re.sub(r'<style id="une">.*?</style>\n?','',s,flags=_re.S)
s=_re.sub(r'<script id="unejs">.*?</script>\n?','',s,flags=_re.S)
s=s.replace('</head>','<style id="une">'+open('une.css').read()+'</style>\n</head>',1)
s=s.replace('</body>','<script id="unejs">'+open('une.js').read()+'</script>\n</body>',1)
open('index.html','w').write(s)
print('une ok')

# ---------- accueil épuré « luxe » (16/12) : remplace toutes les sections de l'accueil, garde en-tête, menus, panier, pied
# La version complète d'avant est gardée dans accueil.base.htm ; elle sert de point de départ au prochain lancement.
_sh.copyfile('index.html','accueil.base.htm')
s=open('index.html').read()
for _id in ('lest','une','tapis'):
    s=_re.sub(r'<style id="'+_id+r'">.*?</style>\n?','',s,flags=_re.S)
for _id in ('tapisjs','carjs','rwjs','unejs'):
    s=_re.sub(r'<script id="'+_id+r'">.*?</script>\n?','',s,flags=_re.S)
_P={p['h']:p for p in PRODUITS}
_PETIT={'anneau':'5, 8, 10 ou 15 lb','poids':'La paire, de 1 à 2,5 kg','bracelets':'La paire, 450 g chacun','barre':'15 kg ou 25 kg',
        'tapis':'183 × 68 cm, 5 mm','tapisepais':'183 × 61 cm, 6 ou 8 mm','rouleau':'30 × 10 cm','cercle':'38 cm, deux poignées','bandes':'Légère, moyenne et forte','brique':'22,8 × 15,2 cm','ballon':'25 cm de diamètre','kitmarron':'Sept accessoires','coffret':'Six pièces et sa boîte'}
def _tuile(p,k):
    a=p['ph']; b=''
    if p.get('coloris') and len(p['coloris'])>1:
        _t0=p['tailles'][0][2] if p.get('tailles') else ''
        _f=[p['img'].format(t=_t0,c=c) for n,h,c in p['coloris']]
        _x=next((f for f in _f if f!=a),None)
        if _x: b=f'<img class="b" src="{A}{_x}" alt="" loading="lazy" aria-hidden="true">'
    prix=p.get('prix_carte',p['prix']) or 'Prix à venir'
    prix=prix.replace('À partir de','Dès')
    return (f'<a class="lx-t lx-r" style="--d:{k*.08:.2f}s" href="{purl(p)}"><div class="im"><img class="a" src="{A}{a}" alt="{p["nom"]}" loading="lazy">{b}</div>'
            f'<div class="nf"><b>{p["nom"]}</b><span>{prix}</span></div></a>')
def _slide(k,nom,img,lead,info,prix,href,aj=''):
    _ah='' if k==0 else ' aria-hidden="true"'
    return (f'<div class="ac-sl{" on" if k==0 else ""}" role="group" aria-roledescription="diapositive" aria-label="{nom}"{_ah}>'
            f'<div class="ac-sa"><h3>{nom}</h3><p>{info}</p></div>'
            f'<a class="ac-sm" href="{href}" tabindex="{0 if k==0 else -1}"><img src="{A}{img}" alt="" loading="lazy"></a>'
            f'<div class="ac-sb"><p>{lead}</p><b>{prix}</b><div class="vh-ab">{aj}<a class="ac-pill ac-f" href="{href}" tabindex="{0 if k==0 else -1}">{"Voir la fiche" if not aj else "Détails"}</a></div></div></div>')
_SLD=[_slide(0,'Le kit pour commencer','vaure-kit-beige.webp',"Une pièce de chaque accessoire, pour tout avoir dès la première séance.",'Neuf pièces, en beige ou en gris-vert',f'{KIT_PRIX}&nbsp;€','produit-kit.html')]
for _h in tuple(_ORDRE):
    if _h in _P:
        _p=_P[_h]; _pr=(_p.get('prix_carte',_p['prix']) or '').replace('À partir de','Dès')
        _aj=''
        if not _p.get('coloris') and not _p.get('tailles') and _p.get('prix'):
            _pv=''.join(ch for ch in _p['prix'] if ch.isdigit())
            _aj=f'<button class="ac-pill vh-aj" type="button" data-h="{_h}" data-n="{_p["nom"]}" data-p="{_pv}" data-i="{A}{_p["ph"]}" tabindex="{0 if len(_SLD)==0 else -1}">Ajouter au panier</button>'
        _SLD.append(_slide(len(_SLD),_p['nom'],_p['ph'],_p['lead'],_PETIT.get(_h,''),_pr.replace(' ','&nbsp;'),purl(_p),_aj))
ACSLIDES=''.join(_SLD)
_tous=[_P[h] for h in tuple(_ORDRE) if h in _P]
_n={3:'Trois',4:'Quatre',5:'Cinq',6:'Six',7:'Sept',8:'Huit',9:'Neuf',10:'Dix',11:'Onze',12:'Douze'}.get(_NACC,str(_NACC))
_FQ=[q for _,l in FAQ for q in l]
_FQ=[q for q in _FQ if q[0].startswith(('Comment sont vendus','J\'ai un petit','Je suis débutante','Et si un accessoire'))][:4]
def _ic(f,alt=''): return f'<span class="v3-in"><img src="{A}{f}" alt="{alt}"></span>'
def _rc(nom,img,info,prix,href,aj=''):
    btn=aj or f'<a class="v3-pl" href="{href}" aria-label="Choisir : {nom}"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></a>'
    return (f'<article class="v3-rc"><a class="v3-ri" href="{href}" tabindex="-1"><img src="{A}{img}" alt="{nom}" loading="lazy"></a>'
            f'<div class="v3-rt"><div><h3><a href="{href}">{nom}</a></h3><p>{info}</p></div><div class="v3-rp"><b>{prix}</b>{btn}</div></div></article>')
_RC=[_rc('Le kit pour commencer','vaure-kit-beige.webp','Neuf pièces, beige ou gris-vert',f'{KIT_PRIX}&nbsp;€','produit-kit.html')]
for _h in tuple(_ORDRE):
    if _h in _P:
        _p=_P[_h]; _pr=(_p.get('prix_carte',_p['prix']) or '').replace('À partir de','Dès').replace(' ','&nbsp;')
        _aj=''
        if not _p.get('coloris') and not _p.get('tailles') and _p.get('prix'):
            _pv=''.join(ch for ch in _p['prix'] if ch.isdigit())
            _aj=f'<button class="v3-pl vh-aj" type="button" data-h="{_h}" data-n="{_p["nom"]}" data-p="{_pv}" data-i="{A}{_p["ph"]}" aria-label="Ajouter au panier : {_p["nom"]}"><svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg></button>'
        _RC.append(_rc(_p['nom'],_p['ph'],_PETIT.get(_h,''),_pr,purl(_p),_aj))
RAIL=''.join(_RC)
LUXE=f'''<section class="hero lx-h v3-h" aria-label="Accueil">
  <div class="lx-hm"><img src="{A}vaure-photo-dos-etire.webp" alt="Femme de dos en body blanc, les bras tendus au-dessus de la tête" fetchpriority="high"></div>
  <div class="lx-ht v3-ht">
    <h1><span class="lx-l"><span><em>Le Pilates,</em></span></span><span class="lx-l"><span>chez vous</span></span></h1>
  </div>
  <p class="v3-sub lx-ex">Tout le matériel d'un cours de Pilates au sol, pour le faire à la maison.</p>
  <ul class="v3-ch">
    <li><b>{_NACC}</b><span>accessoires à l'unité</span></li>
    <li><b>30 j</b><span>pour changer d'avis</span></li>
    <li><b>0</b><span>abonnement</span></li>
  </ul>
  <a class="v3-dec" href="collection.html">Découvrir la collection<i aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></i></a>
</section>

<section class="v3-int" aria-label="VAURE en bref"><div class="lx-w">
  <p class="v3-big lx-r">Un tapis {_ic('vaure-piece-tapis-menthe.webp')} qu'on déroule, un anneau {_ic('vaure-piece-anneau-5lb-grisvert.webp')} qu'on serre entre les genoux, et le cours peut commencer.</p>
  <ul class="v3-st">
    <li class="lx-r"><b>{_NACC}</b><span>Accessoires</span><small>Tapis, anneau, poids, bracelets, barre, cercle, bandes, brique, ballon.</small></li>
    <li class="lx-r" style="--d:.08s"><b>{KIT_PRIX}&nbsp;€</b><span>Le kit complet</span><small>Une pièce de chaque, beige ou gris-vert.</small></li>
    <li class="lx-r" style="--d:.16s"><b>30 jours</b><span>Pour changer d'avis</span><small>À compter de la réception, sur toutes les pièces.</small></li>
  </ul>
</div></section>

<section class="v3-pq" aria-labelledby="v3-pq-t"><div class="lx-w">
  <div class="v3-hd lx-r"><h2 id="v3-pq-t">Pourquoi VAURE</h2><p>Le cours se fait chez vous. Nous envoyons ce qu'il faut.</p></div>
  <div class="v3-g3">
    <figure class="lx-r"><div class="v3-im"><img data-px src="{A}vaure-photo-allongee-blanc.webp" alt="Femme allongée sur un tapis, en tenue blanche" loading="lazy"></div><figcaption><b>À votre heure</b><span>Le matin avant le travail, ou le soir quand la maison dort.</span></figcaption></figure>
    <figure class="lx-r" style="--d:.08s"><div class="v3-im v3-pr"><img src="{A}vaure-kit-grisvert.webp" alt="Les accessoires VAURE rangés à plat, en gris-vert" loading="lazy"></div><figcaption><b>Les vraies pièces</b><span>Celles qu'une professeure sort pour un cours au sol.</span></figcaption></figure>
    <figure class="lx-r" style="--d:.16s"><div class="v3-im"><img data-px src="{A}vaure-photo-studio-coach.webp" alt="Une professeure corrige la posture d'une élève sur un reformer" loading="lazy"></div><figcaption><b>Un seul paiement</b><span>Vous payez une fois. Rien ne se renouvelle chaque mois.</span></figcaption></figure>
  </div>
</div></section>

<section class="v3-pr2" id="collection" aria-labelledby="v3-pr-t"><div class="lx-w">
  <div class="v3-hd lx-r"><div><h2 id="v3-pr-t">Nos produits</h2><p>Prenez seulement ce qui vous manque. Ou le kit, avec une pièce de chaque.</p></div>
    <div class="v3-nav"><button type="button" class="v3-ar" data-r="-1" aria-label="Produits précédents"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><button type="button" class="v3-ar" data-r="1" aria-label="Produits suivants"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button><a class="ac-pill v3-dk" href="collection.html">Tout voir</a></div></div>
  <div class="v3-rail lx-r" id="v3rail">{RAIL}</div>
</div></section>

<section class="v3-cm" aria-labelledby="v3-cm-t"><div class="lx-w">
  <div class="v3-hd v3-c lx-r"><h2 id="v3-cm-t">De la commande à la séance</h2><p>Du panier au tapis, sans détour.</p></div>
  <div class="v3-zz">
    <div class="v3-sp lx-r"><div class="v3-tx"><h3>Vous choisissez</h3><p>Le poids, la couleur. Une pièce ou le kit.</p></div><div class="v3-si"><img src="{A}vaure-piece-anneau-8lb-beige.webp" alt="" loading="lazy"></div></div>
    <div class="v3-sp lx-r"><div class="v3-tx"><h3>Vous recevez</h3><p>Un seul colis, suivi jusqu'à votre porte. Vous avez 30 jours pour changer d'avis.</p></div><div class="v3-si"><img src="{A}vaure-photo-piece-cercle.webp" alt="" loading="lazy"></div></div>
    <div class="v3-sp lx-r"><div class="v3-tx"><h3>Vous déroulez le tapis</h3><p>Et vous commencez. Ce soir, ou demain matin.</p></div><div class="v3-si"><img src="{A}vaure-piece-tapis-menthe.webp" alt="" loading="lazy"></div></div>
  </div>
  <p class="v3-c lx-r"><a class="ac-pill v3-dk" href="collection.html">Voir la collection</a></p>
</div></section>

<section class="v3-ex" aria-labelledby="v3-ex-t"><div class="lx-w">
  <h2 id="v3-ex-t" class="lx-r">L'expérience VAURE</h2>
  <div class="v3-cards">
    <article class="lx-r"><img src="{A}vaure-photo-gainage-lateral.webp" alt="Femme en gainage latéral sur un tapis" loading="lazy"><div><h3>Mouvement</h3><p>Des gestes lents et précis. L'anneau et les bandes résistent un peu sous vos mains.</p></div></article>
    <article class="lx-r" style="--d:.08s"><img src="{A}vaure-photo-tapis-roule-sac.webp" alt="Femme souriante, un tapis roulé sous le bras" loading="lazy"><div><h3>Équilibre</h3><p>La brique se glisse sous la main, le petit ballon sous le dos. Ils vous aident à bien vous placer.</p></div></article>
    <article class="lx-r" style="--d:.16s"><img src="{A}vaure-photo-tapis-roules.webp" alt="Tapis roulés les uns contre les autres" loading="lazy"><div><h3>Bien-être</h3><p>Un moment pour vous, sur votre tapis. Personne à attendre, nulle part où aller.</p></div></article>
  </div>
  <div class="v3-fq">
    <div class="v3-fq-h lx-r"><h2>Vos questions</h2><a class="ac-pill v3-cl" href="faq.html">Toutes les réponses</a></div>
    <div class="v3-fq-l lx-r">{''.join(f'<details><summary>{q}</summary><p>{r}</p></details>' for q,r in _FQ)}</div>
  </div>
  <p class="v3-av lx-r">Les avis arriveront avec les premières commandes. Ils seront tous affichés ici, sans tri ni retouche.</p>
</div></section>

<section class="lx-nl v3-nl" aria-labelledby="lx-nl-t"><div class="lx-w">
  <h2 id="lx-nl-t" class="lx-r">Une idée de séance, de temps en temps</h2>
  <p class="lx-r">Un exercice à faire sur le tapis, et les nouvelles pièces quand elles arrivent.</p>
  <form class="lx-r" novalidate><input type="email" required placeholder="Votre adresse e-mail" aria-label="Votre adresse e-mail"><button type="submit">S'inscrire</button></form>
  <p class="ok" tabindex="-1">Merci. Dans cet aperçu, rien n'est envoyé : l'inscription fonctionnera à l'ouverture de la boutique.</p>
  <small>Désinscription en un clic, à tout moment.</small>
</div></section>

'''
# ---------- accueil a3 (16/12) : structure Aiheal adaptée (ciel bleu clair, objet flottant, verre, cartes arrondies, bloc nuit en bas)
def _a3c(nom,img,info,prix,href,k):
    return (f'<a class="a3-c v3-rc lx-r" style="--d:{min(k,4)*.07:.2f}s" href="{href}"><span class="im"><img src="{A}{img}" alt="{nom}" loading="lazy"></span>'
            f'<span class="nf"><b>{nom}</b><small>{info}</small><span>{prix}</span></span></a>')
_A3=[]
for _h in tuple(_ORDRE):
    if _h in _P:
        _p=_P[_h]; _pr=(_p.get('prix_carte',_p['prix']) or '').replace('À partir de','Dès').replace(' ','&nbsp;')
        _A3.append(_a3c(_p['nom'],_p['ph'],_PETIT.get(_h,''),_pr,purl(_p),len(_A3)))
A3RAIL=''.join(_A3)
def _pz(h):
    p=_P.get(h);return (p.get('prix_carte',p['prix']) or '').replace('À partir de','dès').replace(' ','&nbsp;') if p else ''
def _ph(img,t,l,alt):
    return f'<figure class="a3-ph"><img src="{A}{img}" alt="{alt}" loading="lazy"><figcaption><b>{t}</b><span>{l}</span></figcaption></figure>'
LUXE=f'''<section class="hero lx-h a3-h" aria-label="Accueil">
  <div class="a3-sky" aria-hidden="true"></div>
  <img class="a3-obj" src="{A}vaure-cercle-detoure.webp" alt="Le cercle de Pilates VAURE, noir, avec deux poignées" fetchpriority="high">
  <h1 class="a3-t"><span class="lx-l"><span>Le Pilates,</span></span><span class="lx-l"><span>chez vous</span></span></h1>
  <aside class="a3-gl" aria-label="Quelques prix">
    <ul><li><span>Tapis</span><b>{_pz('tapis')}</b></li><li><span>Anneau</span><b>{_pz('anneau')}</b></li><li><span>Poids</span><b>{_pz('poids')}</b></li><li><span>Cercle</span><b>{_pz('cercle')}</b></li></ul>
    <p>Le matériel d'un cours au sol, vendu à l'unité.</p>
  </aside>
  <a class="a3-pill" href="collection.html">Découvrir la collection</a>
</section>

<section class="a3-s1" aria-labelledby="a3-s1-t">
  <h2 id="a3-s1-t" class="a3-h2 lx-r">Le Pilates au sol,<br>à la maison</h2>
  <div class="a3-car" id="a3car">
    {_ph('vaure-photo-allongee-blanc.webp','À votre heure','Le matin avant le travail, ou le soir quand la maison dort.','Femme allongée sur un tapis, en tenue blanche')}
    {_ph('vaure-photo-gainage-lateral.webp','Des gestes lents et précis','L\'anneau et les bandes résistent un peu sous vos mains.','Femme en gainage latéral sur un tapis')}
    {_ph('vaure-photo-tapis-roule-sac.webp','Le tapis sous le bras','183 × 68 cm, il se roule et se range.','Femme souriante, un tapis roulé sous le bras')}
    {_ph('vaure-photo-studio-coach.webp','Les pièces des cours','Celles qu\'une professeure sort pour un cours au sol.','Une professeure corrige la posture d\'une élève')}
    {_ph('vaure-photo-tapis-roules.webp','Un seul paiement','Rien ne se renouvelle chaque mois.','Tapis roulés les uns contre les autres')}
  </div>
</section>

<section class="a3-s2" aria-label="VAURE en bref"><div class="lx-w">
  <p class="a3-big v3-big">Un <a class="a3-lk" href="{purl(_P['tapis'])}">tapis</a> qu'on déroule, un <a class="a3-lk" href="{purl(_P['anneau'])}">anneau</a> qu'on serre entre les genoux, et le cours peut commencer.</p>
  <ul class="a3-st">
    <li class="lx-r"><b>{_NACC}</b><span>Accessoires</span><small>Tapis, anneau, poids, bracelets, barre, cercle, bandes, brique, ballon.</small></li>
    <li class="lx-r" style="--d:.08s"><b>{KIT_PRIX}&nbsp;€</b><span>Le kit complet</span><small>Une pièce de chaque, beige ou gris-vert.</small></li>
    <li class="lx-r" style="--d:.16s"><b>30 jours</b><span>Pour changer d'avis</span><small>À compter de la réception, sur toutes les pièces.</small></li>
  </ul>
</div></section>

<section class="a3-band" aria-labelledby="a3-kit-t">
  <h2 id="a3-kit-t" class="lx-r">Le kit<br>pour commencer</h2>
  <div class="a3-kim lx-r"><img src="{A}vaure-kit-grisvert.webp" alt="Les neuf accessoires VAURE en gris-vert" loading="lazy"><span class="a3-kb"><b>9</b>pièces</span></div>
  <div class="a3-ktx lx-r"><p>Une pièce de chaque accessoire, en beige ou en gris-vert. Le prix est la somme des pièces.</p><b>{KIT_PRIX}&nbsp;€</b><a class="a3-pill s" href="produit-kit.html">Voir le kit</a></div>
</section>

<section class="a3-s3" aria-labelledby="a3-s3-t"><div class="lx-w">
  <h2 id="a3-s3-t" class="a3-h2 lx-r">Comment ça se passe</h2>
  <div class="a3-how">
    <article class="lx-r"><div><h3>Vous choisissez</h3><p>Le poids, la couleur. Une pièce ou le kit.</p><a class="a3-pill d" href="collection.html">Voir la collection</a></div><img src="{A}vaure-piece-anneau-8lb-beige.webp" alt="" loading="lazy"></article>
    <article class="lx-r" style="--d:.08s"><div><h3>Vous recevez</h3><p>Un seul colis, suivi jusqu'à votre porte.</p></div><img src="{A}vaure-piece-bracelets-thelait.webp" alt="" loading="lazy"></article>
    <article class="lx-r" style="--d:.16s"><div><h3>Vous déroulez le tapis</h3><p>Et vous commencez. Ce soir, ou demain matin.</p></div><img src="{A}vaure-piece-tapis-beige.webp" alt="" loading="lazy"></article>
  </div>
</div></section>

<section class="a3-s4" id="collection" aria-labelledby="a3-s4-t"><div class="lx-w">
  <div class="a3-hd lx-r"><h2 id="a3-s4-t" class="a3-h2">La collection</h2>
    <div class="a3-nv"><button type="button" class="v3-ar" data-r="-1" aria-label="Pièces précédentes"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><button type="button" class="v3-ar" data-r="1" aria-label="Pièces suivantes"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button></div></div>
  <div class="a3-rail" id="v3rail">{A3RAIL}</div>
</div></section>

<section class="lx-nl a3-nl" aria-labelledby="lx-nl-t"><div class="lx-w">
  <h2 id="lx-nl-t" class="a3-h2 lx-r">La lettre VAURE</h2>
  <p class="lx-r">Un exercice à faire sur le tapis, et les nouvelles pièces quand elles arrivent.</p>
  <form class="lx-r" novalidate><input type="email" required placeholder="Votre adresse e-mail" aria-label="Votre adresse e-mail"><button type="submit">S'inscrire</button></form>
  <p class="ok" tabindex="-1">Merci. Dans cet aperçu, rien n'est envoyé : l'inscription fonctionnera à l'ouverture de la boutique.</p>
</div></section>

<section class="a3-nuit" aria-labelledby="a3-fq-t"><div class="lx-w">
  <div class="a3-av lx-r"><h2>Vos avis</h2><p>Les avis arriveront avec les premières commandes. Ils seront tous affichés ici, sans tri ni retouche.</p></div>
  <div class="a3-fq">
    <div class="lx-r"><h2 id="a3-fq-t">Vos<br>questions</h2><a class="a3-pill" href="faq.html">Toutes les réponses</a></div>
    <div class="a3-fl lx-r">{''.join(f'<details><summary>{q}</summary><p>{r}</p></details>' for q,r in _FQ)}</div>
  </div>
</div></section>

'''
_LETTRES={1:'une',2:'deux',3:'trois',4:'quatre',5:'cinq',6:'six',7:'sept',8:'huit',9:'neuf',10:'dix',11:'onze',12:'douze',13:'treize',14:'quatorze',15:'quinze',16:'seize',17:'dix-sept',18:'dix-huit',19:'dix-neuf',20:'vingt'}
def _LET(n): return _LETTRES.get(n,str(n))
# ---------- accueil a4 (16/12) : une pièce vedette, une promesse (structure « un produit » type Aerly), faits réels seulement
_T=_P['tapis']; _TP=int(''.join(ch for ch in _T['prix'] if ch.isdigit()))
_ESS=[('tapis',None),('cercle',None),('bandes',None),('ballon',None)]
_ESSP=sum(int(''.join(ch for ch in _P[h]['prix'] if ch.isdigit())) for h,_ in _ESS)
def _sw(n):
    return ''.join(f'<button type="button" class="a4-sw{" on" if i==0 else ""}" data-c="{c}" data-f="{f}" aria-pressed="{"true" if i==0 else "false"}" style="--c:{h}"><span class="vh">{c}</span></button>' for i,(c,h,f) in enumerate(_T['coloris']))
_ESSJ=';'.join(f"{h}|{_P[h]['nom']}|{''.join(ch for ch in _P[h]['prix'] if ch.isdigit())}|{A}{_P[h]['ph']}" for h,_ in _ESS if h!='tapis')
LUXE=f'''<section class="hero lx-h a4-h0" aria-label="Accueil">
  <div class="lx-hm"><img src="{A}vaure-photo-dos-etire.webp" alt="Femme de dos en body blanc, les bras tendus au-dessus de la tête" fetchpriority="high"></div>
  <div class="a4-h0t">
    <h1><span class="lx-l"><span>Le studio.</span></span><span class="lx-l"><span><em>Chez vous.</em></span></span></h1>
    <p>Le matériel des cours de Pilates au sol, pour pratiquer à la maison.</p>
    <a class="a4-btn" href="#le-tapis">Découvrir</a>
  </div>
</section>

<section class="a4-prod" id="le-tapis" aria-label="Le tapis VAURE">
  <div class="a4-in lx-w">
    <div class="a4-tx">
      <h2 class="lx-r">Le tapis</h2>
      <p class="a4-sub">183 × 68 cm, 5 mm d'épaisseur, en beige, blanc ou bleu menthe. Assez long pour s'allonger dessus de tout son long.</p>
      <div class="a4-buy" data-coul>
        <b class="a4-px">{_TP}&nbsp;€</b>
        <div class="a4-sws" role="group" aria-label="Couleur du tapis">{_sw('h')}</div>
        <span class="a4-cn">Beige</span>
      </div>
      <div class="a4-ct"><button type="button" class="a4-btn" data-add="tapis" data-p="{_TP}">Ajouter au panier</button><a class="a4-lk" href="{purl(_T)}">Voir le tapis</a></div>
      <p class="a4-rs"><span>Livraison suivie</span><span>Retours 30 jours</span><span>Garantie légale 2 ans</span></p>
    </div>
    <div class="a4-trio" aria-label="Le tapis, les bandes et le petit ballon">
      <img class="a4-t1" src="{A}vaure-piece-tapis-beige.webp" alt="Le tapis VAURE roulé" data-tapis loading="lazy">
      <img class="a4-t2" src="{A}{_P['bandes']['ph']}" alt="Les trois bandes">
      <img class="a4-t3" src="{A}{_P['ballon']['ph']}" alt="Le petit ballon">
    </div>
  </div>
</section>

<section class="a4-spec" aria-labelledby="a4-spec-t"><div class="lx-w">
  <h2 id="a4-spec-t" class="lx-r">Le tapis, en détail</h2>
  <dl class="lx-r">
    <div><dt>Longueur</dt><dd>183 cm</dd></div>
    <div><dt>Largeur</dt><dd>68 cm</dd></div>
    <div><dt>Épaisseur</dt><dd>5 mm</dd></div>
    <div><dt>Coloris</dt><dd>Beige, blanc, bleu menthe</dd></div>
    <div><dt>Prix</dt><dd>{_TP}&nbsp;€</dd></div>
    <div><dt>Retours</dt><dd>30 jours après réception</dd></div>
  </dl>
</div></section>

<section class="a4-cmp" aria-labelledby="a4-cmp-t"><div class="lx-w">
  <h2 id="a4-cmp-t" class="lx-r">Le prix d'une séance</h2>
  <dl class="a4-carte lx-r">
    <div><dt>Une séance de Pilates en studio</dt><dd>25 à 35&nbsp;€</dd></div>
    <div><dt>Une séance chez vous, avec votre matériel</dt><dd>0&nbsp;€</dd></div>
  </dl>
  <ul class="a4-eq">
    <li class="lx-r"><span>Le tapis</span><b>{_TP}&nbsp;€</b><em>soit {_LET(round(_TP/30))} séances</em></li>
    <li class="lx-r" style="--d:.08s"><span>L'essentiel</span><b>{_ESSP}&nbsp;€</b><em>soit {_LET(round(_ESSP/30))} séances</em></li>
    <li class="lx-r" style="--d:.16s"><span>Le kit complet</span><b>{KIT_PRIX}&nbsp;€</b><em>soit {_LET(round(KIT_PRIX/30))} séances</em></li>
  </ul>
  <div class="a4-an lx-r" data-kit="{KIT_PRIX}">
    <div class="a4-fr" role="group" aria-label="Séances par semaine"><button type="button" data-n="1" aria-pressed="false">une</button><button type="button" data-n="2" class="on" aria-pressed="true">deux</button><button type="button" data-n="3" aria-pressed="false">trois</button><small>séances par semaine</small></div>
    <p class="a4-ph"><span class="a4-nb">Deux séances</span> par semaine en studio, c'est <b class="v-st">3&nbsp;120&nbsp;€</b> sur une année. Le kit, {KIT_PRIX}&nbsp;€, une seule fois.</p>
    <div class="a4-bar"><i class="b-st"></i></div>
    <div class="a4-bar"><i class="b-kt"></i></div>
    <p class="a4-nt">Calcul fait avec 30&nbsp;€ la séance et 52 semaines. Le matériel ne remplace pas un professeur&nbsp;: il vous permet de pratiquer entre deux cours, ou seule quand vous connaissez les mouvements.</p>
  </div>
</div></section>

<section class="a4-full" aria-label="Le tapis d'abord">
  <img data-px src="{A}vaure-photo-gainage-lateral.webp" alt="Femme en gainage latéral sur un tapis" loading="lazy">
  <p class="lx-r">On commence par le tapis.<br>Le cercle, les bandes et le ballon viennent après, si vous en avez envie.</p>
</section>

<section class="a4-pq" aria-labelledby="a4-pq-t"><div class="lx-w">
  <div class="im lx-r"><img data-px src="{A}vaure-photo-tapis-roule-sac.webp" alt="Femme souriante, un tapis roulé sous le bras" loading="lazy"></div>
  <div class="tx lx-r" style="--d:.1s"><h2 id="a4-pq-t">Pour celles qui reviennent sur le tapis.</h2>
    <p>Trois couleurs douces, choisies pour un salon. Le tapis se roule et se range. Ou il reste au sol, parce qu'il est joli.</p>
    <p>Le reste du matériel des cours au sol existe aussi : le cercle, les bandes, le ballon, la brique, et des pièces lestées.</p>
    <a class="a4-lk" href="collection.html">Voir les {_NACC} accessoires</a></div>
</div></section>

<section class="a4-how" aria-labelledby="a4-how-t"><div class="lx-w">
  <h2 id="a4-how-t" class="a3-h2 lx-r">Comment ça marche</h2>
  <div class="a4-tl"><span class="a4-ln" aria-hidden="true"><i></i></span>
  <ol>
    <li class="lx-r"><b>Vous commandez</b><span>Le tapis seul, ou avec les accessoires.</span></li>
    <li class="lx-r" style="--d:.08s"><b>Vous recevez</b><span>Un colis suivi jusqu'à votre porte.</span></li>
    <li class="lx-r" style="--d:.16s"><b>Vous déroulez</b><span>Et la séance commence, à l'heure qui vous va.</span></li>
  </ol></div>
</div></section>

<section class="a4-off" id="collection" aria-labelledby="a4-off-t"><div class="lx-w">
  <h2 id="a4-off-t" class="a3-h2 lx-r">Trois façons de commencer</h2>
  <div class="a4-cl lx-r" data-coul><span>Couleur du tapis</span><div class="a4-sws" role="group" aria-label="Couleur du tapis">{_sw('o')}</div><span class="a4-cn">Beige</span></div>
  <div class="a4-g">
    <article class="lx-r"><h3>Le tapis</h3><b class="pr">{_TP}&nbsp;€</b><p>Le tapis seul, dans la couleur de votre choix.</p><ul><li>Tapis 183 × 68 cm, 5 mm</li></ul><button type="button" class="a4-btn l" data-add="tapis" data-p="{_TP}">Ajouter au panier</button></article>
    <article class="lx-r mid" style="--d:.08s"><span class="tag">Pour commencer</span><h3>L'essentiel</h3><b class="pr">{_ESSP}&nbsp;€</b><p>Quatre pièces. Le prix est la somme des quatre, sans remise.</p><ul><li>Le tapis</li><li>Le cercle</li><li>Les 3 bandes</li><li>Le petit ballon</li></ul><button type="button" class="a4-btn" data-add="ess" data-ess="{_ESSJ}">Ajouter les 4 pièces</button></article>
    <article class="lx-r" style="--d:.16s"><h3>Le kit</h3><b class="pr">{KIT_PRIX}&nbsp;€</b><p>Les neuf accessoires, en beige ou en gris-vert.</p><ul><li>Tapis, cercle, bandes, ballon, brique</li><li>Anneau, poids, bracelets, barre</li></ul><a class="a4-btn l" href="produit-kit.html">Voir le kit</a></article>
  </div>
</div></section>

<section class="a3-nuit" aria-labelledby="a3-fq-t"><div class="lx-w">
  <div class="a3-av lx-r"><h2>Avis</h2><p>Les avis arriveront avec les premières commandes. Ils seront tous affichés ici, sans tri ni retouche.</p></div>
  <div class="a3-fq">
    <div class="lx-r"><h2 id="a3-fq-t">Vos<br>questions</h2><a class="a3-pill" href="faq.html">Toutes les réponses</a></div>
    <div class="a3-fl lx-r">{''.join(f'<details><summary>{q}</summary><p>{r}</p></details>' for q,r in _FQ)}</div>
  </div>
  <ul class="a4-rs2"><li>Livraison suivie</li><li>Retours sous 30 jours</li><li>Garantie légale de 2 ans</li><li>Paiement sécurisé par Shopify</li></ul>
</div></section>

'''
# ---------- accueil a5 (16/12) : moins de blocs, fond blanc, photos bord à bord, gros titres ; noir pour le prix d'une séance et le pied
_cmp=LUXE[LUXE.index('<section class="a4-cmp"'):LUXE.index('<section class="a4-full"')]
_off=LUXE[LUXE.index('<section class="a4-off"'):LUXE.index('<section class="a3-nuit"')]
LUXE=f'''<section class="hero lx-h a5-h" aria-label="Accueil">
  <img class="a5-hi" src="{A}vaure-photo-gainage-lateral.webp" alt="Femme en gainage latéral sur un tapis, un bras tendu vers le haut" fetchpriority="high">
  <div class="a5-ht">
    <h1><span class="lx-l"><span>Le studio.</span></span><span class="lx-l"><span>Chez vous.</span></span></h1>
    <div class="a5-hb"><p>Le matériel des cours de Pilates au sol, pour pratiquer à la maison.</p><a class="a5-btn" href="#le-tapis">Découvrir</a></div>
  </div>
</section>

<section class="a5-mot" aria-label="VAURE"><div class="lx-w">
  <p class="lx-r">Un tapis, un cercle, des bandes, un ballon. Ce qu'on trouve sur le sol d'un studio de Pilates, vendu pièce par pièce, pour le salon.</p>
</div></section>

<section class="a5-tp" id="le-tapis" aria-labelledby="a5-tp-t">
  <div class="a5-tpi lx-r"><img class="a4-t1" src="{A}vaure-piece-tapis-beige.webp" alt="Le tapis VAURE roulé" loading="lazy"></div>
  <div class="a5-tpt lx-r" style="--d:.1s">
    <h2 id="a5-tp-t">Le tapis</h2>
    <p>183 × 68 cm, 5 mm d'épaisseur. Assez long pour s'allonger dessus de tout son long.</p>
    <dl><div><dt>Prix</dt><dd>{_TP}&nbsp;€</dd></div><div><dt>Couleur</dt><dd class="a4-cn">Beige</dd></div></dl>
    <div class="a4-sws" role="group" aria-label="Couleur du tapis">{_sw('t')}</div>
    <div class="a5-ct"><button type="button" class="a5-btn n" data-add="tapis" data-p="{_TP}">Ajouter au panier</button><a class="a5-lk" href="{purl(_T)}">Voir le tapis</a></div>
    <small>Livraison suivie. Retours sous 30 jours. Garantie légale de 2 ans.</small>
  </div>
</section>

{_cmp}
<section class="a5-pq" aria-labelledby="a5-pq-t">
  <div class="a5-pqi"><img data-px src="{A}vaure-photo-tapis-roule-sac.webp" alt="Femme souriante, un tapis roulé sous le bras" loading="lazy"></div>
  <div class="a5-pqt lx-r"><h2 id="a5-pq-t">Il reste au sol, ou il part sous le bras.</h2>
    <p>Trois couleurs douces, choisies pour aller dans un salon. Le tapis se roule en quelques secondes.</p>
    <p>Le reste du matériel des cours au sol existe aussi&nbsp;: le cercle, les bandes, le ballon, la brique, et des pièces lestées.</p>
    <a class="a5-lk" href="collection.html">Voir les {_NACC} accessoires</a></div>
</section>

<section class="a5-rail" aria-labelledby="a5-rail-t"><div class="a5-rs-in">
  <div class="a5-rail-hd"><h2 id="a5-rail-t">Les {_NACC} accessoires</h2><p>Chacun se vend seul. Faites glisser.</p></div>
  <div class="a5-track">{''.join(f'<a class="a5-c" href="{purl(p)}"><span class="a5-ci"><img src="{A}{p['ph']}" alt="{p['nom']}" loading="lazy"></span><span class="a5-cn"><b>{p['nom']}</b><i>{p.get('prix_carte',p['prix']).replace('À partir de','Dès')}</i></span></a>' for p in PRODUITS if p['prix'])}</div>
</div></section>
{_off}
<section class="a5-fq" aria-labelledby="a5-fq-t"><div class="lx-w">
  <h2 id="a5-fq-t" class="lx-r">Vos questions</h2>
  <div class="a5-fl lx-r">{''.join(f'<details><summary>{q}</summary><p>{r}</p></details>' for q,r in _FQ)}</div>
  <a class="a5-lk lx-r" href="faq.html">Toutes les réponses</a>
  <ul class="a5-rs"><li>Livraison suivie</li><li>Retours sous 30 jours</li><li>Garantie légale de 2 ans</li><li>Paiement sécurisé par Shopify</li></ul>
</div></section>

'''
# ---------- accueil a7 (16/12) : même suite de blocs que la référence envoyée (ciel, verre, cartes arrondies, bloc sombre), couleurs et contenus VAURE
_TPm=_P['tapis']
_cartes7=''.join(f'<a class="a7-pc lx-r" style="--d:{i*.05:.2f}s" href="{purl(p)}"><img src="{A}{p["ph"]}" alt="" loading="lazy"><span class="a7-pl"><b>{p["nom"]}</b><i>{p.get("prix_carte",p["prix"]).replace("À partir de","Dès")}</i></span></a>' for i,p in enumerate(PRODUITS) if p['prix'])
_lien=lambda h,t: f'<a href="{purl(_P[h])}">{t}</a>'

def _lot9(h,txt):
    p=_P[h];pv=''.join(c for c in p['prix'] if c.isdigit())
    return (f'<article class="a9-lot lx-r"><a class="a9-lim" href="{purl(p)}" tabindex="-1"><img src="{A}{p["ph"]}" alt="{p["nom"]}" loading="lazy"></a>'
            f'<div class="a9-ltx"><h3><a href="{purl(p)}">{p["nom"]}</a></h3><p>{txt}</p>'
            f'<div class="a9-lb"><b>{p["prix"].replace(" ","&nbsp;")}</b><button type="button" class="a8-ad" data-a8="{h}" data-n="{p["nom"]}" data-p="{pv}" data-i="{A}{p["ph"]}">Ajouter</button></div></div></article>')
_LOTS9=_lot9('coffret',"Le matériel d'un cours, pour le prix de deux à trois séances en studio. L'anneau, le ballon, les 3 bandes, une sangle, des chaussettes et 5 fiches de postures.")+_lot9('kitmarron',"Sept accessoires en marron : le tapis, l'anneau, le ballon, la brique, les bandes, les poids de cheville et les haltères.")
LUXE=f'''<section class="hero lx-h a7-h" aria-label="Accueil">
  <div class="a7-ciel" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="a7-hw">
    <h1><span class="lx-l"><span>Le studio</span></span> <span class="lx-l"><span>de Pilates,</span></span> <span class="lx-l"><span>chez vous.</span></span></h1>
    <figure class="a7-hf"><img src="{A}vaure-photo-dos-etire.webp" alt="Femme de dos en body blanc, les bras tendus au-dessus de la tête" fetchpriority="high"><span class="a7-vitre" aria-hidden="true"></span></figure>
    <div class="a7-hd">
      <div class="a7-gl a7-mes">
        <div><span>Une séance en studio</span><b>25 à 35 €</b></div><p class="a7-seg on10"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></p>
        <div><span>Une séance chez vous</span><b>0 €</b></div><p class="a7-seg"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></p>
      </div>
      <p>Le matériel des cours de Pilates au sol&nbsp;: tapis, cercle, bandes, ballon. Pour pratiquer à la maison, à l'heure qui vous va.</p>
    </div>
  </div>
  <a class="a7-pill a7-gl" href="#a7-int"><span class="a7-pt" aria-hidden="true"></span>Découvrir</a>
</section>

<section class="a7-int" id="a7-int" aria-labelledby="a7-int-t">
  <h2 id="a7-int-t" class="lx-r">Le matériel du studio,<br>pour pratiquer chez vous.</h2>
  <div class="a7-car">
    <article class="a7-c a7-cs lx-r"><img src="{A}vaure-photo-tapis-roule-sac.webp" alt="Femme souriante, un tapis roulé sous le bras" loading="lazy"><div class="a7-ct"><h3>Il se roule</h3><p>Le tapis se range en quelques secondes, ou part sous le bras.</p></div></article>
    <article class="a7-c a7-cm lx-r" style="--d:.08s"><img src="{A}vaure-photo-gainage-lateral.webp" alt="Femme en gainage latéral sur un tapis" loading="lazy"><div class="a7-ct"><h3>Le tapis</h3><p>Assez long pour s'allonger dessus de tout son long. En beige, blanc ou bleu menthe.</p></div><div class="a7-gl a7-chif"><span>Longueur</span><b data-cpt="183">183</b><small>centimètres, pour 68 de large et 5 mm d'épaisseur</small></div></article>
    <article class="a7-c a7-cs a7-cb lx-r" style="--d:.16s"><img src="{A}vaure-cercle-detoure.webp" alt="Le cercle VAURE" loading="lazy"><div class="a7-ct"><h3>Le cercle</h3><p>38 cm, deux poignées. À serrer entre les mains ou les genoux.</p></div></article>
  </div>
</section>

<section class="a7-ph" aria-label="Les accessoires">
  <p class="lx-r">Un tapis pour s'allonger, un {_lien('cercle','cercle')}<span class="a9-pil" aria-hidden="true"><img src="{A}vaure-photo-piece-cercle.webp" alt=""></span> à serrer, des {_lien('bandes','bandes')}<span class="a9-pil" aria-hidden="true"><img src="{A}vaure-photo-piece-bandes.webp" alt=""></span> qui résistent, <span>un {_lien('ballon','ballon')}<span class="a9-pil" aria-hidden="true"><img src="{A}vaure-photo-piece-ballon.webp" alt=""></span> à glisser sous le dos. Et {_LET(_NACC-4)} autres pièces, vendues une par une.</span></p>
  <ul class="a7-fig">
    <li class="lx-r"><b><em data-cpt="61">61</em>&nbsp;%</b><span>Font du sport chaque semaine</span><small>Des Français de 15 ans et plus pratiquent une activité physique au moins une fois par semaine.</small></li>
    <li class="lx-r" style="--d:.08s"><b><em data-cpt="4">4</em>&nbsp;ans</b><span>Le Pilates en tête</span><small>Quatre années de suite, le Pilates est le cours le plus réservé au monde sur ClassPass.</small></li>
    <li class="lx-r" style="--d:.16s"><b><em data-cpt="150">150</em>&nbsp;min</b><span>Par semaine, au minimum</span><small>Le temps d'activité modérée que l'OMS conseille aux adultes.</small></li>
  </ul>
</section>

<section class="a7-bd" aria-labelledby="a7-bd-t">
  <img class="a7-bdi a8-bdi" data-a8py=".08" src="{A}vaure-photo-studio-reformers.webp" alt="" aria-hidden="true" loading="lazy">
  <div class="a8-bdg"><h2 id="a7-bd-t" class="lx-r">Le prix<br>d'une séance</h2><figure class="a8-bdf lx-r"><img src="{A}vaure-photo-reformer-detail.webp" alt="Détail d'un reformer de studio, ressorts et bois clair" loading="lazy"><figcaption>En studio, chaque cours se paie.</figcaption></figure></div>
  <div class="a7-rond a7-gl lx-r" data-n="19"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52"/><circle class="v" cx="60" cy="60" r="52"/></svg><b>19</b><span>séances</span></div>
  <div class="a7-bt lx-r"><p>En studio, une séance coûte 25 à 35&nbsp;€. Le kit complet coûte {KIT_PRIX}&nbsp;€, une seule fois. C'est à peu près le prix de dix-neuf séances, avec une séance à 30&nbsp;€.</p><a class="a7-btn" href="produit-kit.html">Voir le kit</a></div>
</section>

<section class="a7-eq" aria-labelledby="a7-eq-t">
  <h2 id="a7-eq-t" class="lx-r">Pièce par pièce</h2>
  <div class="a7-pcs">{_cartes7}</div>
</section>

<section class="a7-of" id="collection" aria-labelledby="a7-of-t">
  <h2 id="a7-of-t" class="lx-r">Pour commencer</h2>
  <div class="a7-og">
    <article class="lx-r"><h3>Le tapis</h3><p>Le tapis seul, dans la couleur de votre choix.</p>
      <img class="a4-t1" src="{A}vaure-piece-tapis-beige.webp" alt="Le tapis VAURE" loading="lazy">
      <div class="a4-sws" role="group" aria-label="Couleur du tapis">{_sw('o')}</div><span class="a4-cn">Beige</span>
      <div class="a7-n"><div><b>183</b><small>cm de long</small></div><div><b>{_TP}&nbsp;€</b><small>une seule fois</small></div></div>
      <button type="button" class="a7-btn n" data-add="tapis" data-p="{_TP}">Ajouter au panier</button></article>
    <article class="mid lx-r" style="--d:.08s"><h3>L'essentiel</h3><p>Le tapis, le cercle, les 3 bandes et le petit ballon. Le prix est la somme des quatre.</p>
      <div class="a7-n"><div><b>4</b><small>pièces</small></div><div><b>{_ESSP}&nbsp;€</b><small>une seule fois</small></div></div>
      <button type="button" class="a7-btn" data-add="ess" data-ess="{_ESSJ}">Ajouter les 4 pièces</button></article>
    <div class="a7-ol lx-r" style="--d:.16s"><h3>Dans chaque commande</h3><ul><li>Livraison suivie, en un seul colis</li><li>Retours sous 30 jours</li><li>Garantie légale de 2 ans</li><li>Paiement sécurisé par Shopify</li><li>Une vraie personne répond à vos questions</li></ul><a class="a7-lk" href="produit-kit.html">Ou le kit complet, {KIT_PRIX}&nbsp;€</a></div>
  </div>
  <div class="a9-lots">{_LOTS9}</div>
</section>

<section class="a7-nuit" aria-labelledby="a7-av-t">
  <h2 id="a7-av-t" class="lx-r">Vos avis</h2>
  <div class="a9-av"><p class="a9-avp lx-r">Les avis s'affichent ici, au fil des commandes. Chacun vient d'une cliente qui a reçu sa pièce.</p>
    <ul class="a9-avl">
      <li class="lx-r"><b>Tous publiés</b><span>Les bons comme les moins bons. Aucun avis n'est caché.</span></li>
      <li class="lx-r" style="--d:.08s"><b>Seulement des clientes</b><span>Pour écrire un avis, il faut avoir commandé la pièce.</span></li>
      <li class="lx-r" style="--d:.16s"><b>Sans retouche</b><span>Le texte reste tel que vous l'avez écrit, avec la date.</span></li>
    </ul></div>
  <div class="a7-fq">
    <div class="lx-r"><h2>Vos<br>questions</h2><a class="a7-btn" href="faq.html">Toutes les réponses</a></div>
    <div class="a7-fl lx-r">{''.join(f'<details><summary>{q}</summary><p>{r}</p></details>' for q,r in _FQ)}</div>
  </div>
</section>

'''
# ---------- accueil a8 (16/12) : brief « refonte premium », couleurs VAURE (bleus + noir) : cartes produits avec achat, l'expérience, les couleurs en grand
def _a8c(i,p):
    simple=not p.get('coloris') and not p.get('tailles')
    pv=''.join(ch for ch in p['prix'] if ch.isdigit())
    im2=''
    if p.get('coloris') and len(p['coloris'])>1:
        _t0=p['tailles'][0][2] if p.get('tailles') else ''
        _f=[p['img'].format(t=_t0,c=c) for n,h,c in p['coloris']]
        _x=next((f for f in _f if f!=p['ph']),None)
        if _x: im2=f'<img class="b" src="{A}{_x}" alt="" loading="lazy">'
    pts=''.join(f'<i style="background:{h}" title="{n}"></i>' for n,h,c in p.get('coloris',[]))
    pr=p.get('prix_carte',p['prix']).replace('À partir de','Dès').replace(' ','&nbsp;')
    btn=(f'<button type="button" class="a8-ad" data-a8="{p["h"]}" data-n="{p["nom"]}" data-p="{pv}" data-i="{A}{p["ph"]}">Ajouter</button>' if simple
         else f'<a class="a8-ad" href="{purl(p)}" aria-label="Choisir : {p["nom"]}">Choisir</a>')
    return (f'<article class="a8-pc lx-r" style="--d:{min(i,4)*.06:.2f}s"><a class="a8-pim" href="{purl(p)}" tabindex="-1"><img class="a" src="{A}{p["ph"]}" alt="{p["nom"]}" loading="lazy">{im2}</a>'
            f'<div class="a8-pt"><h3><a href="{purl(p)}">{p["nom"]}</a></h3><p>{p["d"]}</p>{"<div class=a8-pts>"+pts+"</div>" if pts else ""}'
            f'<div class="a8-pb"><b>{pr}</b>{btn}</div></div></article>')
_cartes8=''.join(_a8c(i,p) for i,p in enumerate([p for p in PRODUITS if p['prix']]))
_COUL8=[('vaure-piece-tapisepais-marine.webp','Le tapis épais','Bleu profond','#DCEAEC','tapisepais'),
        ('vaure-piece-tapis-menthe.webp','Le tapis','Bleu menthe','#BFDCDF','tapis'),
        ('vaure-piece-rouleau-noir.webp','Le rouleau','Noir','#CFE3E6','rouleau'),
        ('vaure-piece-anneau-5lb-grisvert.webp',"L'anneau",'Gris-vert','#BFDCDF','anneau'),
        ('vaure-piece-tapisepais-brume.webp','Le tapis épais','Bleu brume','#E4EFF0','tapisepais'),
        ('vaure-piece-barre-15kg-noir.webp','La barre ondulée','Noir','#EEF3F4','barre')]
_coul8=''.join(f'<a class="a8-cl{" d" if bg.startswith("#0") or bg.startswith("#1") else ""}" style="--bg:{bg}" href="{purl(_P[h])}"><img src="{A}{f}" alt="{n}, coloris {c}" loading="lazy"><span><b>{n}</b><i>{c}</i></span></a>' for f,n,c,bg,h in _COUL8)
_A8PROD=f'''<section class="a8-pr" aria-labelledby="a8-pr-t">
  <div class="a8-hd"><h2 id="a8-pr-t" class="lx-r">Nos pièces</h2><p class="lx-r">{_LET(_NACC).capitalize()} accessoires vendus un par un, et deux kits. Le prix est écrit sur chaque carte.</p>
    <div class="a8-nav"><button type="button" data-a8n="-1" aria-label="Précédent"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><button type="button" data-a8n="1" aria-label="Suivant"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button></div></div>
  <div class="a8-pcs" tabindex="0" aria-label="Les accessoires, à faire défiler">{_cartes8}</div>
  <a class="a8-tout lx-r" href="collection.html">Toute la collection</a>
</section>

<section class="a8-xp" aria-labelledby="a8-xp-t">
  <figure class="a8-xf lx-r"><img data-a8px src="{A}vaure-photo-contrejour-genou.webp" alt="Femme à genoux, un bras tendu vers le haut, à contre-jour sur fond bleu" loading="lazy"></figure>
  <div class="a8-xt">
    <h2 id="a8-xp-t" class="lx-r">Le Pilates,<br>à la maison</h2>
    <dl>
      <div class="lx-r"><dt>À votre heure</dt><dd>Le matin avant le café, ou le soir quand la maison dort. Pas de réservation, pas de trajet.</dd></div>
      <div class="lx-r" style="--d:.06s"><dt>La place d'un tapis</dt><dd>Un coin du salon suffit. Ensuite, tout se range dans un placard.</dd></div>
      <div class="lx-r" style="--d:.12s"><dt>Un seul paiement</dt><dd>Vous achetez le matériel une fois. Rien ne se renouvelle chaque mois.</dd></div>
      <div class="lx-r" style="--d:.18s"><dt>Une vraie personne</dt><dd>Une question sur un exercice ou sur une commande&nbsp;? Quelqu'un de l'équipe vous répond.</dd></div>
    </dl>
    <a class="a7-btn n lx-r" href="histoire.html">Notre histoire</a>
  </div>
</section>
'''
_A8IM=f'''<section class="a8-im" aria-labelledby="a8-im-t">
  <div class="a8-it"><h2 id="a8-im-t" class="lx-r">Le geste, lentement</h2><p class="lx-r">En Pilates, on bouge doucement et avec précision. Le matériel suit le geste.</p></div>
  <figure class="a8-i1 lx-r"><img data-a8py=".10" src="{A}vaure-photo-cambre-nuit.webp" alt="Femme cambrée, les bras au-dessus de la tête, dans la pénombre" loading="lazy"></figure>
  <figure class="a8-i2 lx-r" style="--d:.08s"><img data-a8py=".18" src="{A}vaure-photo-contrejour-jambe.webp" alt="Femme en équilibre, une jambe tenue en l'air, à contre-jour sur fond bleu" loading="lazy"></figure>
  <figure class="a8-i3 lx-r" style="--d:.16s"><img data-a8py=".06" src="{A}vaure-photo-poids-lumiere.webp" alt="Femme à genoux, un poids dans chaque main, dans un rayon de lumière" loading="lazy"></figure>
  <div class="a8-ig">
    <figure class="a8-i4 lx-r"><img data-a8py=".12" src="{A}vaure-photo-silhouettes-gris.webp" alt="Deux femmes en tenue de sport, de profil, en mouvement" loading="lazy"></figure>
    <figure class="a8-i5 lx-r" style="--d:.08s"><img data-a8py=".05" src="{A}vaure-photo-bracelets-poignets.webp" alt="Bracelets lestés crème autour des poignets" loading="lazy"></figure>
    <figure class="a8-i6 lx-r" style="--d:.16s"><img data-a8py=".16" src="{A}vaure-photo-ballon-chevilles.webp" alt="Femme en appui sur les mains, un petit ballon entre les jambes, des bracelets aux chevilles" loading="lazy"></figure>
  </div>
</section>
'''
_A8COUL=f'''<section class="a8-co" aria-labelledby="a8-co-t">
  <div class="a8-cs"><h2 id="a8-co-t">Les couleurs</h2><div class="a8-cr">{_coul8}</div></div>
</section>
'''
_x=LUXE.index('<section class="a7-eq"'); _y=LUXE.index('</section>',_x)+len('</section>')
_MO9=[('vaure-photo-studio-coach.webp',"Deux femmes autour d'un reformer, dans un studio lumineux",'En studio',"Un cours sur reformer, avec une coach. Entre 25 et 35&nbsp;€ la séance."),
      ('vaure-photo-allongee-blanc.webp',"Femme en blanc allongée sur le dos, les genoux pliés",'Sur le tapis',"Allongée, on prend le temps de respirer avant chaque geste."),
      ('vaure-photo-gainage-vert.webp',"Taille d'une femme en brassière vert clair, en plein mouvement",'Le centre du corps',"Le ventre et le dos travaillent ensemble, sans à-coups."),
      ('vaure-photo-objets-marques.webp',"L'anneau, les poids et les bracelets noirs posés sur un tapis VAURE",'Chez vous',"L'anneau, les poids et les bracelets, posés sur le tapis. Rien d'autre.")]
_A9MO=('<section class="a9-mo" aria-labelledby="a9-mo-t"><div class="a9-moh"><h2 id="a9-mo-t" class="lx-r">Du studio<br><em>à votre salon</em></h2>'
       '<p class="lx-r">Les mêmes gestes qu\'en cours. Seul le lieu change.</p></div><div class="a9-mor" tabindex="0" aria-label="Photos, à faire défiler">'
       +''.join(f'<figure class="a9-mc lx-r" style="--d:{k*.07:.2f}s"><img src="{A}{f}" alt="{a}" loading="lazy"><figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for k,(f,a,t,d) in enumerate(_MO9))
       +'</div></section>\n')
_BN9=[('Un corps plus tonique',"Le Pilates fait travailler les muscles profonds : le ventre, le dos, les fessiers. Doucement, sans sauter ni courir.",'poids','vaure-piece-poids-1kg-beige.webp'),
      ('Mieux se tenir',"Chaque exercice apprend à placer le dos, les épaules et le bassin. On le sent ensuite, assise ou debout.",'brique','vaure-piece-brique-detouree.webp'),
      ('Un moment pour vous',"Vingt minutes, le téléphone posé. Vous respirez, vous bougez lentement, la journée s'arrête un peu.",'tapis','vaure-piece-tapis-beige.webp'),
      ('À votre façon',"Vous choisissez l'heure, le niveau et la musique. Personne ne vous regarde, personne ne vous compare.",'coffret','vaure-piece-coffret-cafe.webp')]
def _bnp(h):
    p=_P[h];return p['nom'],p.get('prix_carte',p['prix']).replace('À partir de','Dès').replace(' ','&nbsp;'),purl(p)
_A9BN=('<section class="a9-bn" aria-labelledby="a9-bn-t"><div class="a9-bnh"><h2 id="a9-bn-t" class="lx-r">Ce que le Pilates<br><em>vous apporte</em></h2>'
       '<div class="a9-bnd lx-r"><p>Pas de promesse en trente jours. Des séances régulières, chez vous, et un corps que vous apprenez à connaître.</p><a class="a9-bnl" href="collection.html">Voir le matériel</a></div></div>'
       '<div class="a9-bnc"><ol class="a9-bnr">'
       +''.join((lambda n,pr,u: f'<li class="a9-bi{" on" if k==0 else ""}" data-k="{k}"><h3>{t}</h3><p>{d}</p><a class="a9-bia" href="{u}"><span class="a9-bit"><img src="{A}{im}" alt="" loading="lazy"></span><span>{n}<b>{pr}</b></span></a></li>')(*_bnp(h)) for k,(t,d,h,im) in enumerate(_BN9))
       +'</ol><div class="a9-bnv" aria-hidden="true"><div class="a9-bnf">'
       +''.join((lambda n,pr,u: f'<figure class="a9-bvi{" on" if k==0 else ""}" data-k="{k}"><img src="{A}{im}" alt="" loading="lazy"><figcaption><span>{n}</span><b>{pr}</b></figcaption></figure>')(*_bnp(h)) for k,(t,d,h,im) in enumerate(_BN9))
       +'</div></div></div></section>\n')
_A8PROD=_A9MO+_A9BN+_A8PROD
LUXE=LUXE[:_x]+_A8PROD+LUXE[_y:]
# a9.2 : section « Le geste, lentement » retirée de l'accueil, ses photos vont sur les fiches (_AMB)
# a9.1 : premier écran refait (photo à contre-jour, grand titre, accent bleu très clair) ; la photo de dos passe dans « à la maison »
_x=LUXE.index('<section class="hero lx-h a7-h"'); _y=LUXE.index('</section>',_x)+len('</section>')
LUXE=LUXE[:_x]+f'''<section class="hero lx-h a7-h a9-h" aria-label="Accueil">
  <figure class="a9-hp" aria-hidden="true"><img src="{A}vaure-photo-contrejour-genou.webp" alt="" fetchpriority="high"><span class="a9-lu"></span></figure>
  <div class="a9-hw">
    <h1 class="a9-t"><span class="a9-l"><span>Le studio</span></span> <span class="a9-l"><span>de Pilates,</span></span> <span class="a9-l"><span><em>chez vous.</em></span></span></h1>
    <p class="a9-p">Le matériel des cours de Pilates au sol, pour pratiquer à la maison, à l'heure qui vous va.</p>
    <div class="a9-ac"><a class="a7-btn a9-b1" href="collection.html">Voir la collection</a><a class="a9-b2" href="#a7-int">Découvrir</a></div>
  </div>
  <div class="a7-gl a7-mes a9-mes">
    <div><span>Une séance en studio</span><b>25 à 35 €</b></div><p class="a7-seg on10"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></p>
    <div><span>Une séance chez vous</span><b>0 €</b></div><p class="a7-seg"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></p>
  </div>
  <a class="a9-sc" href="#a7-int" aria-label="Faire défiler"><i></i></a>
</section>'''+LUXE[_y:]
LUXE=LUXE.replace('vaure-photo-contrejour-genou.webp" alt="Femme à genoux, un bras tendu vers le haut, à contre-jour sur fond bleu"','vaure-photo-dos-etire.webp" alt="Femme de dos en body blanc, les bras tendus au-dessus de la tête"',1)
# accents bleu très clair dans les titres
for _o,_n in [('Le Pilates,<br>à la maison','Le Pilates,<br><em>à la maison</em>'),('Le prix<br>d\'une séance','Le prix<br><em>d\'une séance</em>'),('Le matériel du studio,<br>pour pratiquer chez vous.','Le matériel du studio,<br><em>pour pratiquer chez vous.</em>'),('>Le geste, lentement<','>Le geste, <em>lentement</em><'),('>Vos<br>questions<','>Vos<br><em>questions</em><')]:
    LUXE=LUXE.replace(_o,_n,1)
# a9.3 : grande carte « Le tapis » : tapis détouré sur fond bleu nuit à la place du gainage sur fond gris (demande de la fondatrice)
LUXE=LUXE.replace('<img src="{A}vaure-photo-gainage-lateral.webp" alt="Femme en gainage latéral sur un tapis"'.replace('{A}',A),'<img class="a9-cmi" src="{A}vaure-tapis-menthe-detoure.webp" alt="Le tapis VAURE en bleu menthe, roulé à moitié"'.replace('{A}',A),1)
# a9 : la maison passe après les offres (ordre de la référence) ; « Les couleurs » retiré de l'accueil (les pastilles restent sur les cartes)
_x=LUXE.index('<section class="a8-xp"'); _y=LUXE.index('</section>',_x)+len('</section>'); _XP=LUXE[_x:_y]; LUXE=LUXE[:_x]+LUXE[_y:]
_x=LUXE.index('<section class="a7-nuit"'); LUXE=LUXE[:_x]+_XP+'\n'+LUXE[_x:]
# (bouton a8-hb retiré : le premier écran a9 a son propre bouton)
_a=s.index('<section class="hero">'); _b=s.index('<footer class="ft"',_a)
s=s[:_a]+LUXE+s[_b:]
s=s.replace('</head>','<style id="luxe">'+open('luxe.css').read()+open('ac2.css').read()+open('vh.css').read()+open('a3.css').read()+open('a4.css').read()+open('a5.css').read()+open('a7.css').read()+open('a8.css').read()+open('a9.css').read()+open('a9l.css').read()+'</style>\n</head>',1)
s=s.replace('</body>','<script id="luxejs">'+open('luxe.js').read()+open('ac2.js').read()+open('vh.js').read()+open('a3.js').read()+open('a4.js').read()+open('a5.js').read()+open('a7.js').read()+open('a8.js').read()+'</script>\n</body>',1)
open('index.html','w').write(s)
print('luxe ok')

# ---------- fin : pages intérieures alignées sur l'accueil (fin.css)
import glob as _gl3
for _f in _gl3.glob('*.html'):
    if _f in ('verre.html','tapis.html','phrase.html'): continue
    _s=open(_f).read()
    _s=_re.sub(r'<style id="fin">.*?</style>\n?','',_s,flags=_re.S)
    _s=_s.replace('>Le guide pour choisir<','>Comparer les accessoires<')
    _s=_s.replace('</head>','<style id="fin">'+open('fin.css').read()+open('mini.css').read()+'</style>\n</head>',1)
    open(_f,'w').write(_s)
print('fin ok')


# ---------- transitions de page, menu mobile animé, micro-interactions (toutes les pages)
for _f in _gl3.glob('*.html'):
    if _f in ('verre.html','tapis.html','phrase.html'): continue
    _s=open(_f).read()
    _s=_s.replace('<p class="fth">Aide</p>','<p class="fth">Service client</p>').replace('<span class="lgl"><span>Mentions légales</span><span>CGV</span><span>Confidentialité</span><span>Cookies</span></span>','<span class="lgl"><a href="mentions.html">Mentions légales</a><a href="cgv.html">CGV</a><a href="confidentialite.html">Confidentialité</a></span>')
    _s=_re.sub(r'<style id="trans">.*?</style>\n?','',_s,flags=_re.S); _s=_re.sub(r'<script id="transjs">.*?</script>\n?','',_s,flags=_re.S)
    _s=_s.replace('</head>','<style id="trans">'+open('trans.css').read()+'</style>\n</head>',1)
    _s=_s.replace('</body>','<script id="transjs">'+open('trans.js').read()+'</script>\n</body>',1)
    open(_f,'w').write(_s)
print('trans ok')

# palette chocolat désactivée le 15/12 à la demande : retour au bleu VAURE
if False:  # palette chocolat désactivée
    # ---------- palette chocolat (cahier des charges 15/12) : blanc neige, beige, crème, chocolat, bois clair
    # Les tons bleu-vert de l'interface deviennent chocolat / beige / bois ; les vraies couleurs des produits ne bougent pas.
    import colorsys as _cs, glob as _gl4
    _GARDE={'B5D3CF','94C1CB','E4DDCB','1D1D1F','EEEAE2','A89482','EDE4D8','ECECEC'}
    _FIXE={'F1F3F2':'F4EFE8','E9EEED':'EFE8DE','FAFAFA':'FAF8F5','3FA3A9':'C9A87C','5FB3B8':'C9A87C','9CCBCE':'D9C3A3','5E9EA3':'A8865F'}
    def _choco(r,g,b):
        h,l,s=_cs.rgb_to_hls(r/255,g/255,b/255)
        if not (0.44<h<0.58 and s>0.05): return None
        s2=min(s*1.15,0.34 if l<0.5 else 0.30)
        l2=l*0.92 if l<0.5 else l
        r2,g2,b2=_cs.hls_to_rgb(0.075,l2,s2)
        return round(r2*255),round(g2*255),round(b2*255)
    def _hex(m):
        x=m.group(1).upper()
        if x in _GARDE: return m.group(0)
        if x in _FIXE: return '#'+_FIXE[x]
        c=_choco(int(x[0:2],16),int(x[2:4],16),int(x[4:6],16))
        return m.group(0) if c is None else '#%02X%02X%02X'%c
    def _rgba(m):
        c=_choco(int(m.group(1)),int(m.group(2)),int(m.group(3)))
        return m.group(0) if c is None else 'rgba(%d,%d,%d,'%c
    for _f in _gl4.glob('*.html'):
        if _f in ('verre.html','tapis.html','phrase.html'): continue
        _s=open(_f).read()
        # ne pas toucher aux pastilles produit (style="background:#...") ni aux données
        _s=_re.sub(r'#([0-9A-Fa-f]{6})\b',_hex,_s)
        _s=_re.sub(r'rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,',_rgba,_s)
        open(_f,'w').write(_s)
    print('chocolat ok')
    

# ---------- fiches produits, version luxe (pp.css / pp.js) : fiche technique, exercices, prix d'une séance, bande noire
_AMB={'produit-poids.html':('vaure-photo-poids-lumiere.webp',"Femme à genoux, un poids dans chaque main, dans un rayon de lumière",'poids'),
 'produit-bracelets.html':('vaure-photo-bracelets-poignets.webp',"Bracelets lestés crème autour des poignets",'bracelets'),
 'produit-ballon.html':('vaure-photo-ballon-chevilles.webp',"Femme en appui sur les mains, un petit ballon entre les jambes",'ballon'),
 'produit-tapis.html':('vaure-photo-tapis-deroule.webp',"Femme en legging taupe qui déroule un tapis gris",'tapis'),
 'produit-cercle.html':('vaure-photo-cercle-mains.webp',"Femme en tenue crème qui tient un cercle de Pilates gris",'cercle'),
 'produit-kitmarron.html':('vaure-photo-tapis-soleil.webp',"Femme en fente sur un tapis, dans un rayon de soleil",'kitmarron'),
 'produit-bandes.html':('vaure-photo-jambe-ombre.webp',"Femme qui étire sa jambe en tenant son pied, à contre-jour",'bandes'),
 'produit-tapisepais.html':('vaure-photo-contrejour-jambe.webp',"Femme en équilibre, une jambe tenue en l'air, à contre-jour sur fond bleu",'tapisepais'),
 'produit-kit.html':('vaure-photo-silhouettes-gris.webp',"Deux femmes en tenue de sport, de profil, en mouvement",None)}
def _amb(fn,nom):
    if fn not in _AMB: return ''
    f,alt,h=_AMB[fn]
    pour=INFOS[h]['pour'] if h else ['Avoir tout le matériel dès la première séance','Pratiquer chez vous, à votre heure','Ajouter les pièces une à une, plus tard, si vous préférez']
    li=''.join(f'<li>{x}</li>' for x in pour)
    return f'<section class="pp-am"><div class="pp-aw"><div class="pp-at"><h2>{nom},<br><em>idéal pour</em></h2><ul>{li}</ul></div><figure><img data-ppy src="{A}{f}" alt="{alt}" loading="lazy"></figure></div></section>'
def _pp(fn, nom, prix, des, car, kit=False):
    _s=open(fn).read()
    _s=_re.sub(r'<style id="pp">.*?</style>\n?','',_s,flags=_re.S); _s=_re.sub(r'<script id="ppjs">.*?</script>\n?','',_s,flags=_re.S)
    _s=_re.sub(r'<!--pp-->.*?<!--/pp-->','',_s,flags=_re.S)
    _s=_s.replace('<body>','<body class="pp">',1)
    # les exercices sortent de l'accordéon et passent à plat
    ex=''
    m=_re.search(r'<details><summary>Trois exercices pour commencer</summary><div class="ct"><ol class="ex1">(.*?)</ol><p>(.*?)</p></div></details>\s*',_s,flags=_re.S)
    if m:
        _s=_s.replace(m.group(0),'',1)
        lis=''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in _re.findall(r'<li><b>(.*?)</b> (.*?)</li>',m.group(1)))
        ex=f'<section class="pp-ex"><div class="pp-w"><h2 class="pp-h2">Trois exercices pour commencer</h2><ol>{lis}</ol><p class="pp-nt">{m.group(2)}</p></div></section>'
    sp=''
    if car:
        sp='<section class="pp-spec"><div class="pp-w"><h2 class="pp-h2">'+nom+', en détail</h2><dl>'+''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in car)+f'<div><dt>Prix</dt><dd>{"Dès " if des else ""}{prix}&nbsp;€</dd></div><div><dt>Retours</dt><dd>30 jours après réception</dd></div></dl></div></section>'
    n=max(1,round(prix/30)); mot=_LET(n)
    sea='séance' if n==1 else 'séances'
    phr=(f'{"Dès " if des else ""}{prix}&nbsp;€, une seule fois. À peu près le prix {"d’" if mot=="une" else "de "}{mot} {sea} en studio.')
    autre='' if kit else f'<li><span>Le kit complet, neuf pièces</span><b>{KIT_PRIX}&nbsp;€</b></li>'
    cmp=f'''<section class="pp-cmp"><div class="pp-w"><div class="pp-cb">
<h2 class="pp-h2">Le prix d'une séance</h2>
<p class="pp-ph">{phr}</p>
<ul><li><span>Une séance de Pilates en studio</span><b>25 à 35&nbsp;€</b></li><li><span>{nom}</span><b>{"Dès " if des else ""}{prix}&nbsp;€</b></li>{autre}<li><span>Chaque séance chez vous, ensuite</span><b>0&nbsp;€</b></li></ul>
<p class="pp-nt">Calcul fait avec une séance à 30&nbsp;€. Le matériel ne remplace pas un professeur, il vous permet de pratiquer entre deux cours ou sans cours.</p>
</div></div></section>'''
    fin=(f'<section class="pp-fin"><div class="pp-w"><h2>Tout le matériel, en une fois.</h2><p>Le kit réunit une pièce de chaque accessoire, {KIT_PRIX}&nbsp;€.</p><a class="pp-btn" href="produit-kit.html">Voir le kit</a></div></section>'
         if not kit else '<section class="pp-fin"><div class="pp-w"><h2>Une seule pièce suffit pour commencer.</h2><p>Chaque accessoire se vend aussi seul.</p><a class="pp-btn" href="collection.html">Voir la collection</a></div></section>')
    _s=_s.replace('</main>','</main>\n<!--pp-->'+sp+_amb(fn,nom)+ex+cmp+'<!--/pp-->',1)
    i=_s.index('<footer class="ft"'); _s=_s[:i]+'<!--pp-->'+fin+'<!--/pp-->\n'+_s[i:]
    _s=_s.replace('</head>','<style id="pp">'+open('pp.css').read()+'</style>\n</head>',1)
    _s=_s.replace('</body>','<script id="ppjs">'+open('pp.js').read()+'</script>\n</body>',1)
    open(fn,'w').write(_s)
for _p in PRODUITS:
    if not _p['prix']: continue
    _px=min(t[1] for t in _p['tailles']) if _p.get('tailles') else int(''.join(ch for ch in _p['prix'] if ch.isdigit()))
    _pp(purl(_p), _p['nom'], _px, bool(_p.get('tailles')), [(k,v) for k,v in _p['car']])
_pp('produit-kit.html','Le kit',KIT_PRIX,False,[],kit=True)
print('pp ok')

# ---------- s5 : pages intérieures alignées sur l'accueil a5, et vivantes (s5.css / s5.js)
for _f in _gl3.glob('*.html'):
    if _f in ('index.html','verre.html','tapis.html','phrase.html'): continue
    _s=open(_f).read()
    _s=_re.sub(r'<style id="s5">.*?</style>\n?','',_s,flags=_re.S); _s=_re.sub(r'<script id="s5js">.*?</script>\n?','',_s,flags=_re.S)
    _s=_s.replace('</head>','<style id="s5">'+open('s5.css').read()+open('s10.css').read()+'</style>\n</head>',1)
    _s=_s.replace('</body>','<script id="s5js">'+open('s5.js').read()+'</script>\n</body>',1)
    open(_f,'w').write(_s)
print('s5 ok')

_s=open('sources.html').read()
if 'name="robots"' not in _s: _s=_s.replace('</title>','</title><meta name="robots" content="noindex, nofollow">',1)
open('sources.html','w').write(_s)

# ---------- ag : éléments repris de la référence (barre flottante, titre centré + objet, grille, bandeau, cartes photo)
def _ag_px(h):
    p=_P[h];return p.get('prix_carte',p['prix']).replace('À partir de','Dès').replace(' ','&nbsp;')
_AGH=f"""<section class="hero lx-h a7-h a9-h ag-h" aria-label="Accueil"><div class="ag-hp">
  <p class="ag-bd"><i></i>Pilates au sol, à la maison</p>
  <h1 class="ag-t">Le studio de Pilates,<br><span class="ag-nw"><em>chez vous</em><span class="ag-stk" aria-hidden="true"><img src="{A}vaure-piece-anneau-5lb-grisvert.webp" alt=""></span></span></h1>
  <p class="ag-p">Le matériel des cours de Pilates au sol, vendu pièce par pièce. Vous pratiquez à la maison, à l'heure qui vous va.</p>
  <div class="ag-ac"><a class="ag-b1" href="collection.html">Voir la collection</a><a class="ag-b2" href="produit-kit.html">Le kit complet, {_ag_px('kit') if 'kit' in _P else '580&nbsp;€'}</a></div>
  <img class="ag-obj" src="{A}vaure-piece-barre-15kg-grisvert.webp" alt="" aria-hidden="true">
  <p class="ag-cmp">Une séance en studio coûte 25 à 35&nbsp;€. Le matériel, vous le payez une fois.</p>
</div></section>"""
_AGB=f"""<section class="a7-int ag-b" id="ag-mat" aria-labelledby="a7-int-t">
  <h2 id="a7-int-t" class="lx-r">Le matériel du studio,<br><span>pour pratiquer chez vous.</span></h2>
  <div class="ag-bg">
    <article class="ag-bk lx-r"><img src="{A}vaure-photo-tapis-roule-sac.webp" alt="Femme souriante, un tapis roulé sous le bras" loading="lazy"><div><p>Livraison suivie, <em>en un seul colis</em></p><a class="ag-b1 ag-cl" href="collection.html">Voir la collection</a></div></article>
    <article class="ag-bn lx-r" style="--d:.08s"><p>Onze accessoires, vendus un par un. Le prix est écrit sur chaque fiche, livraison comprise au moment de payer.</p>
      <div class="ag-th">{''.join(f'<a href="{purl(_P[h])}" aria-label="{_P[h]["nom"]}"><img src="{A}{_P[h]["ph"]}" alt="" loading="lazy"></a>' for h in ('tapis','anneau','cercle','ballon') if h in _P)}</div><b aria-hidden="true">11</b></article>
    <article class="ag-bq lx-r" style="--d:.16s"><span class="ag-qi"><img src="{A}{_P['ballon']['ph']}" alt="" loading="lazy"></span><div><p>« Quand le matériel est à portée de main, la séance est plus facile à lancer. »</p><small>Léo, fondateur de VAURE</small></div></article>
  </div>
</section>
<section class="ag-s" aria-label="Avec chaque commande"><p>Avec chaque commande</p><div class="ag-sm"><ul><li>Livraison suivie</li><li>Retours sous 30 jours</li><li>Garantie légale de 2 ans</li><li>Paiement sécurisé par Shopify</li><li>Une vraie personne vous répond</li></ul><ul aria-hidden="true"><li>Livraison suivie</li><li>Retours sous 30 jours</li><li>Garantie légale de 2 ans</li><li>Paiement sécurisé par Shopify</li><li>Une vraie personne vous répond</li></ul></div></section>"""
_AGSC=f"""<section class="ag-sc" id="a7-int" aria-label="Le matériel, posé sur le tapis"><div class="ag-scs">
  <figure class="ag-scf"><img src="{A}vaure-photo-objets-marques.webp" alt="Le tapis VAURE noir, avec l'anneau, les poids et les bracelets posés dessus" loading="lazy"></figure>
  <div class="ag-sct"><p>Déroulez le tapis.<br><em>La séance commence.</em></p><a class="ag-b1 ag-cl" href="collection.html">Découvrir</a></div>
</div></section>"""
_AGP=[('vaure-photo-studio-coach.webp',"Deux femmes autour d'un reformer, dans un studio lumineux",'Studio','En studio','Sur reformer, avec une coach','25 à 35&nbsp;€ la séance','collection.html','Voir la collection'),
      ('vaure-photo-allongee-blanc.webp',"Femme en blanc allongée sur le dos, les genoux pliés",'Tapis','Sur le tapis','Allongée, les genoux pliés','Le tapis, '+_ag_px('tapis'),purl(_P['tapis']),'Voir le tapis'),
      ('vaure-photo-gainage-vert.webp',"Taille d'une femme en brassière vert clair, en plein mouvement",'Centre','Le centre du corps','Le ventre et le dos, ensemble','Le petit ballon, '+_ag_px('ballon'),purl(_P['ballon']),'Voir le ballon'),
      ('vaure-photo-cambre-nuit.webp',"Femme en tenue noire, le dos cambré, dans une pièce sombre",'Soir','Chez vous, le soir','Le dos en arc, sans se presser','Le tapis épais, '+_ag_px('tapisepais'),purl(_P['tapisepais']),'Voir le tapis épais')]
_AGC=[('vaure-photo-studio-coach.webp',"Deux femmes autour d'un reformer, dans un studio lumineux",'Studio',
        [('Le prix','25 à 35&nbsp;€, à chaque séance'),("L'horaire",'Celui du cours, à réserver'),('Le trajet','Aller, puis retour')],None),
       ('vaure-photo-allongee-blanc.webp',"Femme en blanc allongée sur le dos, les genoux pliés",'Salon',
        [('Le prix','Dès '+str(min(_pxn(p) for p in PRODUITS if not p.get('lot')))+'&nbsp;€ la pièce, payée une fois'),("L'horaire",'Celui qui vous va'),('Le trajet','Aucun')],('collection.html','Voir la collection'))]
_AGM=('<section class="a9-mo ag-p" aria-labelledby="a9-mo-t"><div class="a9-moh"><h2 id="a9-mo-t" class="lx-r">Du studio<br><span>à votre salon.</span></h2>'
      '<p class="lx-r">Les mêmes exercices qu\'en cours. Ce qui change, c\'est le prix, l\'heure et le trajet.</p></div><div class="ag-pg ag-cmpg">'
      +''.join(f'<article class="ag-pc lx-r{" ag-moi" if bt else ""}" style="--d:{k*.08:.2f}s"><figure><img src="{A}{f}" alt="{a}" loading="lazy"><span class="ag-w" aria-hidden="true">{w}</span>'
               +(f'<a class="ag-pl" href="{bt[0]}">{bt[1]}</a>' if bt else '')+'</figure><dl>'
               +''.join(f'<div><dt>{t}</dt><dd>{v}</dd></div>' for t,v in rows)+'</dl></article>' for k,(f,a,w,rows,bt) in enumerate(_AGC))
      +'</div></section>')
_si=open('index.html').read()
# haut de page ag retiré à la demande (l'ancien a9 est conservé)
_si=__import__('re').sub(r'<section class="a7-int".*?</section>',lambda m:_AGSC,_si,count=1,flags=__import__('re').S)
_si=__import__('re').sub(r'<section class="a9-mo".*?</section>',lambda m:_AGM+'\n'+_AGB,_si,count=1,flags=__import__('re').S)
_si=_si.replace('</body>','<script id="agjs">'+open('ag.js').read()+'</script>\n</body>',1)
_si=_si.replace('href="#a7-int"','href="#a7-int"')
_si=_si.replace('<li><a href="contact.html">Contact</a></li><li><a href="livraison.html">','<li><a href="contact.html">Contact</a></li><li><a href="mailto:contact@studio-vaure.com">contact@studio-vaure.com</a></li><li><a href="livraison.html">')
open('index.html','w').write(_si)

# ---------- ed : direction artistique « édition », chargée en dernier partout (ed.css)
import glob as _gle, re as _ree
for _f in _gle.glob('*.html'):
    if _f in ('verre.html','tapis.html','phrase.html'): continue
    _s=open(_f).read()
    _s=_ree.sub(r'<style id="ed">.*?</style>\n?','',_s,flags=_ree.S)
    _s=_s.replace('</head>','<style id="ed">'+open('ed.css').read()+open('ag.css').read()+'</style>\n</head>',1)
    open(_f,'w').write(_s)

# ---------- minimaliste : l'accueil garde l'essentiel (accroche, pièces, prix, avis)
def _ote(s,cls):
    import re as _r
    m=_r.search(r'<section class="'+_r.escape(cls)+r'[ "]',s)
    if not m: return s
    i=m.start(); d=0
    for t in _r.finditer(r'<section\b|</section>',s[i:]):
        d+=1 if t.group(0)=='<section' else -1
        if d==0: return s[:i]+s[i+t.end():]
    return s
_s=open('index.html').read()
for _c in ('a7-bd','a9-mo','a7-int','a9-bn','a8-xp'):
    _s=_ote(_s,_c)
def _otel(s,tag,cls):
    import re as _r
    m=_r.search('<'+tag+r' class="'+_r.escape(cls)+r'[ "]',s)
    if not m: return s
    i=m.start(); d=0
    for t in _r.finditer('<'+tag+r'\b|</'+tag+'>',s[i:]):
        d+=1 if not t.group(0).startswith('</') else -1
        if d==0: return s[:i]+s[i+t.end():]
    return s
_s=_ote(_s,'a7-of')
_s=_otel(_s,'div','a7-gl a7-mes')
_s=_otel(_s,'ul','a7-fig')
_s=_otel(_s,'ul','a9-avl')
_s=_s.replace('<a class="a9-b2" href="#a7-int">Découvrir</a>','')
_BN2='''<section class="bn2" aria-labelledby="bn2-t">
  <h2 id="bn2-t" class="lx-r">Ce qui change<br><span>à la maison.</span></h2>
  <ul>
    <li class="lx-r"><p>Le matériel d'un cours, pour le prix de deux ou trois séances en studio.</p><small>Vous payez une fois. Rien ne se renouvelle.</small></li>
    <li class="lx-r"><p>Votre séance à 22&nbsp;h, en pyjama, si l'envie vous prend.</p><small>Ensuite, tout se range dans un placard.</small></li>
    <li class="lx-r"><p>Des accessoires assortis, qui vont avec votre salon.</p><small>Le kit marron réunit sept pièces dans une seule couleur.</small></li>
    <li class="lx-r"><p>Les bases du Pilates, chez vous, sans personne pour regarder.</p><small>La brique et le ballon aident à bien se placer.</small></li>
  </ul>
</section>
'''
_s=_s.replace('<section class="a8-pr"',_BN2+'<section class="a8-pr"',1)
open('index.html','w').write(_s)
print('mini ok')

# ---------- ton : phrases réécrites (ton.py)
import ton as _ton; _ton.passe(); print('ton ok')

# ---------- idées Framer : phrase qui s'écrit au défilement + grand logo en pied
import glob as _g, re as _re
_WS='''<section class="ws" aria-label="Le moment">
  <p class="ws-p">Le salon est calme. La brique est à portée de main, le ballon aussi, et pendant un moment, personne n'a besoin de vous.</p>
</section>
<script>(function(){var p=document.querySelector('.ws-p');if(!p||p.dataset.ok)return;p.dataset.ok=1;
var w=p.textContent.trim().split(/\\s+/);p.innerHTML=w.map(function(x){return '<span>'+x+'</span> '}).join('');
var s=p.querySelectorAll('span');if(matchMedia('(prefers-reduced-motion: reduce)').matches){p.classList.add('on');return}
function f(){var r=p.getBoundingClientRect(),h=innerHeight,k=(h*.85-r.top)/(r.height+h*.35);k=Math.max(0,Math.min(1,k));
var n=Math.round(k*s.length);for(var i=0;i<s.length;i++)s[i].classList.toggle('v',i<n)}
addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f()})();</script>
'''
_s=open('index.html').read()
if 'class="ws"' not in _s:
    _s=_s.replace('<section class="bn2"',_WS+'<section class="bn2"',1)
    open('index.html','w').write(_s)
print('framer ok')

# ---------- fiche produit immersive (ag.11)
_IMJ='''<script id="ppim">(function(){var g=document.querySelector('.fp .ga'),h=document.querySelector('.fp h1');if(!g||g.dataset.im)return;g.dataset.im=1;
var b=document.createElement('span');b.className='pp-big';b.setAttribute('aria-hidden','true');b.textContent=h?h.textContent.trim().replace(/^(L['’]|Les \\d+ |Le |La |Les )/i,'').split(/\\s+/)[0]:'';g.insertBefore(b,g.firstChild);
var a=document.querySelector('.pp-am'),R=matchMedia('(prefers-reduced-motion: reduce)').matches;
function f(){var y=scrollY,H=innerHeight;g.style.setProperty('--s',Math.min(y/H,1).toFixed(3));
if(a){var r=a.getBoundingClientRect(),k=1-Math.max(0,Math.min(1,(r.top+H*.1)/(H*.9)));a.style.setProperty('--k',k.toFixed(3));
var t=Math.max(0,Math.min(1,-r.top/(r.height-H)));a.style.setProperty('--t',t.toFixed(3))}}
if(!R){addEventListener('scroll',f,{passive:true});addEventListener('resize',f)}f()})();</script>'''
for _f in _g.glob('produit-*.html'):
    _t=open(_f).read()
    _t=_ote(_t,'pp-fin')
    if 'id="ppim"' not in _t: _t=_t.replace('</body>',_IMJ+'</body>',1)
    open(_f,'w').write(_t)
print('pp im ok')


# ---------- accueil : Nos pièces + choix de couleur (ag.13)
import json as _json, re as _re2
_A2='../shopify/assets/'
_COL={'produit-anneau.html':{c:f'vaure-piece-anneau-5lb-{c}.webp' for c in ('beige','grisvert','noir')},
 'produit-poids.html':{c:f'vaure-piece-poids-1kg-{c}.webp' for c in ('beige','grisvert','noir')},
 'produit-barre.html':{c:f'vaure-piece-barre-15kg-{c}.webp' for c in ('beige','grisvert','noir')},
 'produit-tapis.html':{'beige':'vaure-piece-tapis-beige.webp'},
 'produit-tapisepais.html':{'noir':'vaure-piece-tapisepais-noir.webp'},
 'produit-rouleau.html':{'noir':'vaure-piece-rouleau-noir.webp'}}
_s=open('index.html').read()
_i=_s.find('<section class="a8-pr"');_j=_s.find('</section>',_i)
_sec=_s[_i:_j]
def _card(m):
    t=m.group(0);h=_re2.search(r'class="a8-pim" href="([^"]+)"',t).group(1)
    d=_COL.get(h,{})
    return t.replace('<article class="a8-pc','<article data-co=\''+_json.dumps({k:_A2+v for k,v in d.items()})+'\' class="a8-pc',1)
_sec=_re2.sub(r'<article class="a8-pc.*?</article>',_card,_sec,flags=_re2.S)
_sec=_sec.replace('aria-label="Choisir : ','aria-label="Découvrir : ').replace('>Choisir</a>','>Découvrir</a>')
_sec=_re2.sub(r'(<h2 id="a8-pr-t" class="lx-r">)Nos pièces(</h2>)',r'\1Nos pièces,<br><span>dans votre couleur.</span>\2',_sec)
_sec=_re2.sub(r'(<div class="a8-hd">.*?<p class="lx-r">).*?(</p>)',r"\1Touchez une couleur : chaque pièce qui existe dans ce coloris s'y affiche.\2",_sec,count=1,flags=_re2.S)
_pick='<div class="co-pick" role="radiogroup" aria-label="Coloris"><button type="button" role="radio" aria-checked="true" data-c="" class="co-all">Toutes</button><button type="button" role="radio" aria-checked="false" data-c="beige" class="co-dot co-beige" aria-label="Beige"></button><button type="button" role="radio" aria-checked="false" data-c="grisvert" class="co-dot co-grisvert" aria-label="Gris-vert"></button><button type="button" role="radio" aria-checked="false" data-c="noir" class="co-dot co-noir" aria-label="Noir"></button><span class="co-n" aria-live="polite"></span></div>'
_sec=_sec.replace('<div class="a8-pcs"',_pick+'<div class="a8-pcs"',1)
_js=open('co.js').read()
_s=_s[:_i]+_sec+_s[_j:_j+10]+'<script>'+_js+'</script>'+_s[_j+10:]
open('index.html','w').write(_s)
print('co ok')

# ---------- produit retiré : le tapis 5 mm (handle tapis)
import glob as _g3, re as _re3
for _f in _g3.glob('*.html'):
    _t=open(_f).read();_o=_t
    _t=_re3.sub(r'<article(?:(?!</article>).)*?href="produit-tapis\.html".*?</article>','',_t,flags=_re3.S)
    _t=_re3.sub(r'<a class="(?:pv|tr|pc)\b[^"]*"[^>]*href="produit-tapis\.html"[^>]*>.*?</a>','',_t,flags=_re3.S)
    _t=_re3.sub(r'<a href="produit-tapis\.html">(.*?)</a>',r'\1',_t,flags=_re3.S)
    if _t!=_o: open(_f,'w').write(_t)
print('tapis retiré')

# --- ag.15 : coffret mis en avant sur l'accueil ---
import pathlib as _p15
_d15=_p15.Path(__file__).parent
_h15=_d15/'index.html'; _t15=_h15.read_text()
_CF='''<section class="cf" aria-labelledby="cf-t">
  <div class="cf-t">
    <p class="cf-e">Le coffret de Pilates</p>
    <h2 id="cf-t">Tout pour commencer,<br><em>dans une boîte.</em></h2>
    <p class="cf-p">Le matériel d'un cours, pour le prix de deux à trois séances en studio.</p>
    <ul class="cf-l"><li data-k="an">L'anneau</li><li data-k="ba">Le petit ballon</li><li data-k="ch">Les chaussettes</li><li data-k="sa">La sangle</li><li data-k="bd">Les 3 bandes</li><li>5 fiches de postures</li></ul>
    <div class="cf-b"><span class="cf-px">79 €</span><button type="button" class="cf-ad" data-a8="coffret" data-n="Le coffret de Pilates" data-p="79" data-i="../shopify/assets/vaure-piece-coffret-cafe.webp">Ajouter au panier</button><a class="cf-d" href="produit-coffret.html">Découvrir</a></div>
  </div>
  <figure class="cf-f"><img src="../shopify/assets/vaure-piece-coffret-cafe.webp" alt="Le coffret de Pilates : anneau, petit ballon, chaussettes, bandes et sangle" loading="lazy"><button type="button" class="cf-h" data-k="an" style="left:71%;top:23.5%" aria-label="L'anneau"><span>L'anneau</span></button><button type="button" class="cf-h" data-k="ba" style="left:40%;top:55%" aria-label="Le petit ballon"><span>Le petit ballon</span></button><button type="button" class="cf-h" data-k="ch" style="left:21%;top:74%" aria-label="Les chaussettes"><span>Les chaussettes</span></button><button type="button" class="cf-h" data-k="bd" style="left:55%;top:76%" aria-label="Les bandes"><span>Les 3 bandes</span></button><button type="button" class="cf-h" data-k="sa" style="left:85%;top:70%" aria-label="La sangle"><span>La sangle</span></button></figure>
</section>
'''
if 'class="cf"' not in _t15 and '<section class="a8-pr"' in _t15:
    _t15=_t15.replace('<section class="a8-pr"',_CF+'<section class="a8-pr"',1)
    _t15=_t15.replace('</head>','<style id="cf-css">'+(_d15/'cf.css').read_text()+'</style></head>',1)
    _t15=_t15.replace('</body>','<script>'+(_d15/'cf.js').read_text()+'</script></body>',1)
    _h15.write_text(_t15)
print('coffret ok')
_CSS15='<style id="cf-img">'+'\n'.join(l for l in (_d15/'cf.css').read_text().splitlines() if 'coffret-cafe' in l)+'\n'+(_d15/'cfp.css').read_text()+'</style>'
for _f15 in _d15.glob('*.html'):
    _x=_f15.read_text(); _o=_x
    if 'id="cf-img"' not in _x and '</head>' in _x:
        _x=_x.replace('</head>',_CSS15+'</head>',1)
    if _x!=_o: _f15.write_text(_x)
print('coffret img ok')

# --- ag.16 : ouverture en 4 écrans (remplace l'ouverture photo + « Vous déroulez votre tapis ») ---
_h16=_d15/'index.html'; _t16=_h16.read_text()
_ST='''<section class="ov4" aria-label="Pourquoi VAURE">
 <div class="ov4-k" data-t="d">
  <div class="ov4-in" aria-hidden="true"><h2>Le Pilates, <em>dans votre salon.</em></h2></div>
  <div data-t="d" class="ov4-s ov4-1 a"><div class="ov4-bg"><img src="../shopify/assets/vaure-photo-contrejour-genou.webp" alt="" fetchpriority="high"></div>
   <h1>25&nbsp;à&nbsp;35&nbsp;€. <em>La séance.</em></h1>
   <p class="ov4-p">C'est le prix d'un cours de Pilates en studio. Chaque semaine.</p></div>
  <div data-t="d" class="ov4-s ov4-2"><div class="ov4-bg"><img src="../shopify/assets/vaure-photo-dos-etire.webp" alt="" loading="lazy"></div>
   <h2>À l'heure du cours. <em>Devant tout&nbsp;le&nbsp;monde.</em></h2>
   <p class="ov4-p">Même les soirs où vous n'en avez pas envie.</p></div>
  <div data-t="l" class="ov4-s ov4-pc ov4-pq">
   <p class="ov4-ki">En France, chez les adultes</p>
   <div class="ov4-pct" aria-label="95 %"><span data-n="95">95</span><small>%</small></div>
   <h2>ne bougent <em>pas assez.</em></h2>
   <p class="ov4-p">L'OMS conseille 150 minutes d'activité par semaine. Un peu plus de 20 minutes par jour.</p>
   <a class="ov4-src" href="sources.html">Source : Anses, 2022</a></div>
  <div data-t="l" class="ov4-s ov4-3">
   <h2>Et si le studio venait <em>chez vous&nbsp;?</em></h2>
   <p class="ov4-p">Le matériel d'un cours : 79&nbsp;€. Une fois. Et il est à vous.</p>
   <a class="ov4-b d" href="produit-coffret.html">Découvrir le coffret</a>
   <figure class="ov4-im"><img src="../shopify/assets/vaure-piece-coffret-cafe.webp" alt="Le coffret de Pilates : anneau, petit ballon, chaussettes, bandes et sangle" loading="lazy"></figure></div>
  <div data-t="d" class="ov4-s ov4-pc">
   <p class="ov4-ki">Sur dix séances, jusqu'à</p>
   <div class="ov4-pct" aria-label="77 %"><span data-n="77">77</span><small>%</small></div>
   <h2>de moins <em>qu'en studio.</em></h2>
   <p class="ov4-p">Dix cours en studio : 250 à 350&nbsp;€. Le coffret : 79&nbsp;€, une fois. Amorti au plus tard à la 4<sup>e</sup>&nbsp;séance.</p></div>
  <div data-t="l" class="ov4-s ov4-4"><div class="ov4-bg"><img src="../shopify/assets/vaure-photo-tapis-deroule.webp" alt="Une femme déroule son tapis" loading="lazy"></div>
   <div class="ov4-tx"><h2>Votre cours commence <em>quand vous voulez.</em></h2>
   <p class="ov4-p">Vous déroulez le tapis. Personne ne vous regarde.</p>
   <a class="ov4-b" href="collection.html">Découvrir la collection</a></div></div>
  <div class="ov4-s ov4-5" data-t="l">
   <h2>Votre coffret, <em>à votre façon.</em></h2>
   <p class="ov4-p">Choisissez la couleur, puis les pièces. Le total se fait tout seul.</p>
   <a class="ov4-b d" href="collection.html#cx-compose">Composer mon coffret</a>
   <div class="ov4-an" aria-hidden="true"><img src="../shopify/assets/vaure-piece-anneau-5lb-beige.webp" alt=""><img src="../shopify/assets/vaure-piece-anneau-5lb-grisvert.webp" alt=""><img src="../shopify/assets/vaure-piece-anneau-5lb-noir.webp" alt=""></div></div>
  <div class="ov4-s ov4-6" data-t="d"><div class="ov4-bg"><img src="../shopify/assets/vaure-photo-gainage-vert.webp" alt="" loading="lazy"></div>
   <h2>Pourquoi <em>VAURE&nbsp;?</em></h2>
   <p class="ov4-p">Comment la marque est née, et ce qu'elle veut vous apporter.</p>
   <a class="ov4-b" href="histoire.html">Découvrir notre histoire</a></div>
  <div class="ov4-s ov4-7" data-t="d"><div class="ov4-bg"><img src="../shopify/assets/vaure-photo-objets-marques.webp" alt="" loading="lazy"></div>
   <h2>Débuter chez vous, <em>le guide simple.</em></h2>
   <p class="ov4-p">Le journal : lire, puis pratiquer.</p>
   <a class="ov4-b" href="journal.html">Découvrir le journal</a></div>
  <div class="ov4-s ov4-8" data-t="d">
   <h2>Une question&nbsp;? <em>On vous répond.</em></h2>
   <p class="ov4-p">Livraison, retours sous 30 jours, place à prévoir, premiers pas.</p>
   <a class="ov4-b" href="faq.html">Découvrir la FAQ</a></div>
  <div class="ov4-d" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
  <div class="ov4-h" aria-hidden="true">Faites défiler</div>
 </div>
</section>
'''
if 'class="ov4-k"' not in _t16 and '<section class="hero' in _t16 and '<section class="bn2"' in _t16:
    _i=_t16.index('<section class="hero'); _j=_t16.index('<section class="bn2"')
    _t16=_t16[:_i]+_ST+_t16[_j:]
    _t16=_t16.replace('</head>','<style id="ov4-css">'+(_d15/'st.css').read_text()+'</style></head>',1)
    _t16=_t16.replace('</body>','<script>'+(_d15/'st.js').read_text()+'</script></body>',1)
    _h16.write_text(_t16)
print('ouverture ok')

# --- ag.17 : grille « Ce qui change à la maison » (remplace bn2) ---
_h17=_d15/'index.html'; _t17=_h17.read_text()
_BT='''<section class="bt" aria-labelledby="bt-t">
  <h2 id="bt-t">Ce qui change <em>à la maison.</em></h2>
  <div class="bt-g">
    <div class="bt-t bt-a"><img src="../shopify/assets/vaure-photo-gainage-vert.webp" alt="" loading="lazy"><div class="bt-x"><b>22 h. En pyjama.</b><small>Le cours, c'est quand vous voulez.</small></div></div>
    <div class="bt-t bt-b"><div class="bt-n"><div><span>Une séance en studio</span><strong data-to="30">30 €</strong></div><div><span>Le coffret, à garder</span><strong data-to="79">79 €</strong></div></div><p>Moins cher que trois séances. Payé une fois, jamais d'abonnement.</p></div>
    <div class="bt-t bt-c"><div class="bt-r" aria-hidden="true"><img src="../shopify/assets/vaure-piece-anneau-5lb-beige.webp" alt="" loading="lazy"><img src="../shopify/assets/vaure-piece-anneau-5lb-grisvert.webp" alt="" loading="lazy"><img src="../shopify/assets/vaure-piece-anneau-5lb-noir.webp" alt="" loading="lazy"></div><div class="bt-x"><b>Tout va ensemble.</b><small>Beige, gris-vert ou noir.</small></div></div>
    <div class="bt-t bt-d"><img src="../shopify/assets/vaure-photo-objets-marques.webp" alt="Le tapis VAURE noir, avec l'anneau, les poids et les bracelets" loading="lazy"><div class="bt-x"><b>Et après&nbsp;? Ça disparaît.</b><small>Dans un placard, sous le lit.</small></div></div>
  </div>
</section>
'''
if 'class="bt-g"' not in _t17 and '<section class="bn2"' in _t17:
    _i=_t17.index('<section class="bn2"'); _j=_t17.index('</section>',_i)+len('</section>')
    _t17=_t17[:_i]+_BT+_t17[_j:]
    _t17=_t17.replace('</head>','<style id="bt-css">'+(_d15/'bt.css').read_text()+'</style></head>',1)
    _t17=_t17.replace('</body>','<script>'+(_d15/'bt.js').read_text()+'</script></body>',1)
    _h17.write_text(_t17)
print('grille ok')

# --- retrait « Nos pièces, dans votre couleur » de l'accueil ---
_h18=_d15/'index.html'; _t18=_h18.read_text()
if '<section class="a8-pr"' in _t18:
    _i=_t18.index('<section class="a8-pr"'); _j=_t18.index('</section>',_i)+len('</section>')
    _t18=_t18[:_i]+_t18[_j:]
    _h18.write_text(_t18)
print('nos pièces retiré')

# --- ag.18 : collection cinématique ---
import re as _re18
_h18c=_d15/'collection.html'; _t=_h18c.read_text()
if 'class="cx-o"' not in _t and '<section class="ph1"' in _t:
    _m=_t[_t.index('<main'):_t.index('</main>')]
    _cards={}
    for _mm in _re18.finditer(r'<a class="pv[^"]*"[^>]*href="produit-([a-z]+)\.html".*?</a>',_m,flags=_re18.S):
        _cards.setdefault(_mm.group(1),_mm.group(0).replace('class="pv rv"','class="pv"'))
    _kit='''<a class="pv" href="produit-kit.html"><div class="im"><img src="../shopify/assets/vaure-kit-beige.webp" alt="Le kit pour commencer" loading="lazy"></div><div class="nf"><b>Le kit pour commencer</b><span>580&nbsp;€</span></div><div class="dt"></div></a>'''
    _CH=[('cx-charges','Les <em>charges.</em>',['anneau','poids','bracelets','barre']),
         ('cx-sol','Le <em>sol.</em>',['tapisepais','rouleau']),
         ('cx-essentiels','Les <em>essentiels.</em>',['cercle','bandes','brique','ballon']),
         ('cx-coffrets','Les <em>coffrets.</em>',['coffret','kitmarron','kit'])]
    def _c(h): return _kit if h=='kit' else _cards[h]
    _body='''<section class="cx-o" aria-label="La collection"><div class="cx-ok"><div class="cx-of">
<img class="cx-f cx-f1" src="../shopify/assets/vaure-piece-anneau-5lb-noir.webp" alt="" aria-hidden="true">
<img class="cx-f cx-f2" src="../shopify/assets/vaure-piece-barre-15kg-grisvert.webp" alt="" aria-hidden="true">
<img class="cx-f cx-f3" src="../shopify/assets/vaure-photo-piece-ballon.webp" alt="" aria-hidden="true">
<img class="cx-f cx-f4" src="../shopify/assets/vaure-piece-poids-1kg-beige.webp" alt="" aria-hidden="true">
<h1>La <em>collection.</em></h1><p>Onze accessoires, trois coffrets. Dès 25&nbsp;€.</p></div></div></section>
<nav class="cx-nav" aria-label="Chapitres"><div>'''+''.join(f'<a href="#{i}">{_re18.sub("<[^>]+>","",t)[:-1]}</a>' for i,t,_ in _CH)+'</div></nav>\n'
    for i,t,hs in _CH:
        n=len(hs); _body+=f'<section class="cx-ch" id="{i}"><div class="cx-ht"><h2>{t}</h2><span>{n} pièce{"s" if n>1 else ""}</span></div><div class="cx-g">'+''.join(_c(h) for h in hs)+'</div></section>\n'
    _body+='<div class="cx-gap"></div>'
    _a=_t.index('<section class="ph1"'); _b=_t.index('<section class="gui"')
    _dots=_re18.search(r"<script>document\.querySelectorAll\('\.pv \.dt i'\).*?</script>",_t[_a:_b],flags=_re18.S)
    _t=_t[:_a]+_body+(_dots.group(0) if _dots else '')+'\n'+_t[_b:]
    _t=_t.replace('</head>','<style id="cx-css">'+(_d15/'cx.css').read_text()+'</style></head>',1)
    _t=_t.replace('</body>','<script>'+(_d15/'cx.js').read_text()+'</script></body>',1)
    _h18c.write_text(_t)
print('collection ok')

# --- ag.19 : composez votre coffret (collection + accueil) ---
for _pg,_anchor in [('collection.html','<div class="cx-gap"></div>'),('index.html','<section class="a7-nuit"')]:
    _f=_d15/_pg; _t=_f.read_text()
    if 'class="cpz"' in _t or _anchor not in _t: continue
    _html=(_d15/'cp.html').read_text()
    if _pg=='index.html': _html=_html.replace('id="cx-compose" ','')
    _t=_t.replace(_anchor,_html+_anchor,1)
    if _pg=='collection.html':
        _t=_t.replace('<a href="#cx-coffrets">Les coffrets</a>','<a href="#cx-coffrets">Les coffrets</a><a href="#cx-compose">Votre coffret</a>',1)
    _t=_t.replace('</head>','<style id="cp-css">'+(_d15/'cp.css').read_text()+'</style></head>',1)
    _t=_t.replace('</body>','<script>'+(_d15/'cp.js').read_text().replace('__A__','../shopify/assets/')+'</script></body>',1)
    _f.write_text(_t)
print('coffret à composer ok')

# --- styles collection partagés avec les pages (même vaure-col.css) ---
for _pg in ['histoire','journal','article','faq','contact','404','cgv','commande','compte','confidentialite','livraison','mentions','panier','recherche','retours','sources']:
    _f=_d15/(_pg+'.html')
    if not _f.exists(): continue
    _t=_f.read_text()
    if 'id="cx-css"' not in _t:
        _t=_t.replace('</head>','<style id="cx-css">'+(_d15/'cx.css').read_text()+'</style></head>',1)
    if 'id="cp-css"' not in _t:
        _t=_t.replace('</head>','<style id="cp-css">'+(_d15/'cp.css').read_text()+'</style></head>',1)
    _f.write_text(_t)
print('styles partagés ok')

# --- ag.20 : fin de l'histoire sur l'accueil + avis vides retirés ---
_h20=_d15/'index.html'; _t=_h20.read_text()
_t=_re18.sub(r'\s*<h2 id="a7-av-t" class="lx-r">Vos avis</h2>\s*<div class="a9-av">.*?</div>\s*</div>','',_t,count=1,flags=_re18.S) if False else _t
_a=_t.find('<h2 id="a7-av-t"'); _b=_t.find('<div class="a7-fq">')
if _a>0 and _b>_a: _t=_t[:_a]+_t[_b:]
_t=_t.replace('aria-labelledby="a7-av-t"','aria-label="Vos questions"',1)
_FIN='''<section class="fin" aria-label="Pour commencer"><div class="fin-k">
<h2>Le tapis, les pièces, la place. <em>Il ne manque plus que vous.</em></h2>
<div class="fin-b"><a class="p" href="collection.html">Voir la collection</a><a class="s" href="collection.html#cx-compose">Composer mon coffret</a></div>
</div></section>
'''
if 'class="fin"' not in _t and '<section class="a7-nuit"' in _t:
    _t=_t.replace('<section class="a7-nuit"',_FIN+'<section class="a7-nuit"',1)
    _t=_t.replace('</head>','<style id="fin-css">'+(_d15/'fin.css').read_text()+'</style></head>',1)
    _t=_t.replace('</body>','<script>'+(_d15/'fin.js').read_text()+'</script></body>',1)
_h20.write_text(_t)
# ag.21 : fondu entre pages, sur toutes les pages
for _f in _d15.glob('*.html'):
    _x=_f.read_text()
    if '<main' not in _x or 'id="vt-css"' in _x: continue
    _x=_x.replace('</head>','<style id="vt-css">'+(_d15/'vt.css').read_text()+'</style></head>',1)
    _x=_x.replace('</body>','<script>'+(_d15/'vt.js').read_text()+'</script></body>',1)
    _f.write_text(_x)
print('fin + fondu ok')


# --- accueil : seulement les slides (retire grille, coffret, composer, FAQ) ---
_h22=_d15/'index.html'; _t=_h22.read_text()
for _cls in ['bt','cf','cpz','a7-nuit']:
    _k='<section class="'+_cls+'"'
    if _k in _t:
        _i=_t.index(_k); _j=_t.index('</section>',_i)+len('</section>')
        if _cls=='cpz':
            _j=_t.index('</section>',_t.index('class="cpz-r"'))+len('</section>')
        _t=_t[:_i]+_t[_j:]
_h22.write_text(_t)
print('accueil en slides ok')

# --- ag.22 : pages histoire, journal, faq, contact en ouverture plein écran + comparatif en glisseur ---
def _pgo(cls,ki,h1,p,extra=''):
    return (f'<section class="pgo {cls}"><div class="pgo-k">{extra}<div class="pgo-in"><p class="pgo-ki">{ki}</p><h1>{h1}</h1>'
            f'<p class="pgo-p">{p}</p>' + ('<a class="pgo-m" href="mailto:contact@studio-vaure.com">contact@studio-vaure.com</a>' if cls=='pgo-c' else '') + '</div><span class="pgo-cue" aria-hidden="true"></span></div></section>')
def _ph1(t,new):
    i=t.index('<section class="ph1"'); j=t.index('</section>',i)+len('</section>')
    return t[:i]+new+t[j:]
_P22={}
# histoire
_t=(_d15/'histoire.html').read_text()
if 'class="pgo' not in _t:
    _A='../shopify/assets/'
    _ch=[('debardeur-studio','Femme en débardeur noir, genou levé, en plein effort','La régularité <em>avant tout.</em>',"<p>Le sport fait partie de ma vie. Je fais de la muscu depuis des années, et elle m'a appris une chose : ce qui change vraiment les choses, ce n'est pas une grosse séance de temps en temps.</p><p>C'est la régularité.</p>"),
         ('dos-studio','Femme allongée dans un studio, en brassière blanche','La découverte <em>du Pilates.</em>',"<p>En cherchant un sport complet à faire chez soi, je suis tombé sur le Pilates. Des mouvements précis et contrôlés, accessibles à tout le monde, qui travaillent le centre du corps et la posture.</p>"),
         ('cours-collectif-nb','Cours collectif en salle, en noir et blanc','Ce qui <em>bloquait.</em>',"<p>En studio, une séance coûte entre 25 et 35 €, à des horaires qui ne collent pas toujours avec une vie bien remplie.</p>"),
         ('repos-sol','Femme allongée sur le côté, au repos sur le sol',"Pourquoi j'ai créé <em>VAURE.</em>","<p>Pour ça : des accessoires de Pilates choisis un par un, que vous achetez seulement si vous en avez besoin. Quand le matériel est à portée de main, la séance est plus facile à lancer.</p><ul class=\"pr2\"><li>Pas de promesse de silhouette : le Pilates travaille le tonus et la posture.</li><li>Aucun compte à rebours ne vous presse.</li><li>Quelqu'un de l'équipe répond à chacune de vos questions.</li></ul><p class=\"sg\">Léo, fondateur de VAURE</p>")]
    _ph=''.join(f'<img src="{_A}vaure-photo-{f}.webp" alt="{a}"'+(' loading="lazy"' if k else '')+'>' for k,(f,a,h,b) in enumerate(_ch))
    _cs=''.join(f'<div class="hs-c"><img class="hs-m" src="{_A}vaure-photo-{f}.webp" alt="" loading="lazy"><h2>{h}</h2>{b}</div>' for f,a,h,b in _ch)
    _body=(f'<div class="hi"><div class="hs"><div class="hs-ph">{_ph}</div><div>{_cs}</div></div>'
           '<div class="hs-end"><h2>Commencez par celui <em>qui vous manque.</em></h2><a class="btn" href="collection.html">Voir la collection</a></div></div>')
    _t=_ph1(_t,_pgo('pgo-h','Notre histoire','Le Pilates, <em>sans le studio.</em>',"Pourquoi VAURE existe, raconté par Léo, qui l'a créé."))
    i=_t.index('<div class="w hi">'); j=_t.index('</main>',i)
    _t=_t[:i]+_body+'\n'+_t[j:]
    _P22['histoire']=_t
# journal
_t=(_d15/'journal.html').read_text()
if 'class="pgo' not in _t:
    _P22['journal']=_ph1(_t,_pgo('pgo-j','Le journal','Lire, <em>puis pratiquer.</em>','Des conseils simples pour pratiquer chez vous : bien commencer, comprendre le matériel, tenir sur la durée.','<span class="pgo-g" aria-hidden="true">lire, pratiquer, recommencer</span>'))
# faq
_t=(_d15/'faq.html').read_text()
if 'class="pgo' not in _t:
    _t=_ph1(_t,_pgo('pgo-f','Questions fréquentes',"Tout ce qu'on nous <em>demande.</em>",'Les accessoires, la place, la commande : les réponses, en court.','<span class="pgo-q" aria-hidden="true">?</span>'))
    _gs=_re18.findall(r'<h2 class="rv">([^<]+)</h2><div class="acc',_t)
    _nav='<nav class="fqn" aria-label="Thèmes"><button type="button" class="on" data-g="*">Tout</button>'+''.join(f'<button type="button" data-g="{k}">{g}</button>' for k,g in enumerate(_gs))+'</nav>'
    _t=_t.replace('<div class="w"><div class="fq">','<div class="w">'+_nav+'<div class="fq">',1)
    _t=_t.replace("Le tapis coûte 89 €, la barre ondulée","Le tapis épais coûte 69 €, le rouleau 39 €, la barre ondulée")
    _t=_t.replace('Vous payez une fois, sans abonnement.</div>','Le coffret coûte 79 €, le kit marron 229 €. Vous payez une fois, sans abonnement.</div>',1)
    _P22['faq']=_t
# contact
_t=(_d15/'contact.html').read_text()
if 'class="pgo' not in _t:
    _P22['contact']=_ph1(_t,_pgo('pgo-c','Contact','Écrivez-nous. <em>Quelqu\'un vous répond.</em>',"Un accessoire, une commande, un retour. Pas de robot, pas de réponse toute faite."))
# comparatif en glisseur (collection)
_t=(_d15/'collection.html').read_text()
if 'class="cmp"' not in _t and 'class="tab rv"' in _t:
    _cat={'anneau':'c','poids':'c','bracelets':'c','barre':'c','tapisepais':'s','rouleau':'s','cercle':'e','bandes':'e','brique':'e','ballon':'e','kitmarron':'k','coffret':'k','kit':'k'}
    _i=_t.index('<div class="tab rv"'); _j=_t.index('</div>\n</div></section>',_i)
    _rows=_re18.findall(r'<a class="tr rv" role="row" href="produit-([^".]+)\.html"><span role="cell" class="nm"><img src="([^"]+)"[^>]*><b>([^<]+)</b></span><span role="cell" data-l="À quoi il sert">([^<]+)</span>.*?class="px">([^<]+)</span></a>',_t[_i:_j])
    assert len(_rows)>=10, len(_rows)
    _lab={'c':'Charge','s':'Sol','e':'Essentiel','k':'Coffret'}
    _cards=''.join(f'<a class="cmp-c" data-c="{_cat.get(h,"e")}" href="produit-{h}.html"><div class="ci"><img src="{im}" alt="" loading="lazy"></div><b>{n}</b><p>{s}</p><div class="cp">{px}<span>{_lab[_cat.get(h,"e")]}</span></div></a>' for h,im,n,s,px in _rows)
    _cmp=('<div class="cmp rv"><div class="cmp-f"><button type="button" class="on" data-c="*">Tout</button><button type="button" data-c="c">Les charges</button><button type="button" data-c="s">Le sol</button><button type="button" data-c="e">Les essentiels</button><button type="button" data-c="k">Les coffrets</button></div>'
          f'<div class="cmp-t">{_cards}</div><div class="cmp-n"><button type="button" class="cmp-p" aria-label="Précédent"></button><button type="button" class="cmp-x" aria-label="Suivant"></button><div class="cmp-b"><i></i></div></div></div>')
    _t=_t[:_i]+_cmp+'\n'+_t[_j+len('</div>'):]
    _t=_t.replace('<p>À quoi sert chacun, et pour qui il est fait.</p>','<p>À quoi sert chacun, en une phrase.</p>',1)
    _P22['collection']=_t
for _pg,_t in _P22.items(): (_d15/(_pg+'.html')).write_text(_t)
# --- ag.23 : ouvertures pour toutes les autres pages ---
_O23={'article':('pgo-a','Le journal, 4 min de lecture','Débuter le Pilates <em>à la maison.</em>',None),
 'livraison':('pgo-s pgo-v','Service client','Livraison <em>suivie.</em>','<span class="pgo-l" aria-hidden="true"><i></i></span>'),
 'retours':('pgo-s pgo-v','Service client','30 jours pour <em>changer d\'avis.</em>','<span class="pgo-n" aria-hidden="true">30</span>'),
 'cgv':('pgo-s pgo-x','Informations','Conditions <em>de vente.</em>',''),
 'mentions':('pgo-s pgo-x','Informations','Mentions <em>légales.</em>',''),
 'confidentialite':('pgo-s pgo-x','Informations','Vos <em>données.</em>',''),
 'sources':('pgo-s pgo-x','Informations','Nos <em>sources.</em>',''),
 'recherche':('pgo-s pgo-x','Recherche','Que cherchez-<em>vous&nbsp;?</em>',''),
 'compte':('pgo-s pgo-v','Votre compte','Vos commandes, <em>en un coup d\'œil.</em>','')}
for _pg,(_c,_ki,_h,_ex) in _O23.items():
    _f=_d15/(_pg+'.html')
    if not _f.exists(): continue
    _t=_f.read_text()
    if 'class="pgo' in _t or '<section class="ph1"' not in _t: continue
    _i=_t.index('<section class="ph1"'); _j=_t.index('</section>',_i)+10
    _pm=_re18.search(r'<p>(.*?)</p>',_t[_i:_j]); _p=_pm.group(1) if _pm else ''
    if _pg=='article':
        _cv=_re18.search(r'<div class="cv rv"><img src="([^"]+)" alt="([^"]*)"></div>',_t)
        _ex='<div class="pgo-ph"><img src="%s" alt="%s" fetchpriority="high"></div>'%(_cv.group(1),_cv.group(2))
        _t=_t.replace(_cv.group(0),'',1)
        _t=_re18.sub(r'<h2>\d+\.\s*',r'<h2>',_t)
    _new=(f'<section class="pgo {_c}"><div class="pgo-k">{_ex}<div class="pgo-in"><p class="pgo-ki">{_ki}</p><h1>{_h}</h1>'
          +(f'<p class="pgo-p">{_p}</p>' if _p else '')+'</div><span class="pgo-cue" aria-hidden="true"></span></div></section>')
    _t=_t[:_i]+_new+_t[_j:]
    _f.write_text(_t)
# panier et 404
_f=_d15/'panier.html'; _t=_f.read_text()
_t=_t.replace('<section class="ph1" style="text-align:left;padding-bottom:40px"><h1>Votre panier</h1></section>','<section class="ph1 pn1"><h1>Votre <em>panier.</em></h1></section>',1)
_t=_t.replace('<div class="pvide" data-vide><p>Votre panier est vide pour le moment.</p>','<div class="pvide" data-vide><p class="pv1">Rien pour l\'instant.</p><p>Commencez par une pièce, ou par le coffret à 79&nbsp;€.</p>',1)
_f.write_text(_t)
_f=_d15/'404.html'; _t=_f.read_text()
_t=_t.replace('<span class="n">404</span><h1>Cette page n\'existe pas</h1>','<span class="n" aria-hidden="true">404</span><h1>Cette page <em>n\'existe pas.</em></h1>',1)
_f.write_text(_t)
print('autres pages ok')
# même CSS et JS partout où vaure-col.css est partagé
for _pg in ['collection','histoire','journal','article','faq','contact','404','cgv','commande','compte','confidentialite','livraison','mentions','panier','recherche','retours','sources']:
    _f=_d15/(_pg+'.html')
    if not _f.exists(): continue
    _t=_f.read_text()
    if 'id="pg-css"' in _t: continue
    _t=_t.replace('</head>','<style id="pg-css">'+(_d15/'pg.css').read_text()+'</style></head>',1)
    if True:
        _t=_t.replace('</body>','<script>'+(_d15/'pg.js').read_text()+'</script></body>',1)
    _f.write_text(_t)
print('pages cinéma ok')

# --- ag.24 : la collection devient une page d'entrée ; chaque partie a sa page ---
_cf=_d15/'collection.html'; _t=_cf.read_text()
if 'class="dr-w"' not in _t:
    _ma=_t.index('<main'); _ma=_t.index('>',_ma)+1; _mb=_t.index('</main>')
    _m=_t[_ma:_mb]
    _scr=''.join(_re18.findall(r'<script>.*?</script>',_m,flags=_re18.S))
    def _sec(s,start,end_marker=None):
        i=s.index(start)
        if end_marker: return s[i:s.index(end_marker,i)]
        # section équilibrée
        d=0
        for x in _re18.finditer(r'<(/?)section\b',s[i:]):
            d+=-1 if x.group(1) else 1
            if d==0: return s[i:i+x.start()+len('</section>')]
    _cxo=_sec(_m,'<section class="cx-o"')
    _ch={k:_sec(_m,f'<section class="cx-ch" id="cx-{k}"') for k in ['charges','sol','essentiels','coffrets']}
    _cpz=_sec(_m,'<section class="cpz"')
    _gui=_sec(_m,'<section class="gui"')
    _cmp=_sec(_gui,'<div class="cmp rv">','\n</div></section>') if '<div class="cmp rv">' in _gui else ''
    _A='../shopify/assets/'
    def _im(*L): return ''.join(f'<img src="{_A}{x}.webp" alt="" loading="lazy">' for x in L)
    _D=[('charges.html','#E3EAEB','4 pièces, dès 49&nbsp;€','Les <em>charges.</em>',"L'anneau, les poids, les bracelets, la barre. De l'effort en plus, sans machine.",'Découvrir les charges','',_im('vaure-piece-anneau-5lb-grisvert','vaure-piece-poids-1kg-beige','vaure-piece-barre-15kg-noir','vaure-piece-bracelets-thelait')),
        ('sol.html','#DFE7EA','2 pièces, dès 39&nbsp;€','Le <em>sol.</em>','Le tapis épais et le rouleau. Du confort sous le dos et les genoux.','Découvrir le sol','u2',_im('vaure-piece-tapisepais-brume','vaure-piece-rouleau-noir')),
        ('essentiels.html','#EBEEEA','4 pièces, dès 25&nbsp;€','Les <em>essentiels.</em>','Le cercle, les bandes, la brique, le ballon. De quoi débuter.','Découvrir les essentiels','',_im('vaure-photo-piece-cercle','vaure-photo-piece-bandes','vaure-photo-piece-ballon','vaure-photo-piece-brique')),
        ('coffrets.html','#DAE5E8','3 coffrets, dès 79&nbsp;€','Les <em>coffrets.</em>',"Tout ce qu'il faut, dans une seule boîte.",'Découvrir les coffrets','u1',_im('vaure-piece-coffret-cafe')),
        ('composer.html','#E9EFEF','Sur mesure','Créer <em>mon coffret.</em>','Choisissez la couleur, puis les pièces. Le total se fait tout seul.','Créer mon coffret','',_im('vaure-piece-anneau-5lb-beige','vaure-piece-anneau-5lb-grisvert','vaure-piece-anneau-5lb-noir','vaure-piece-poids-1kg-grisvert')),
        ('comparer.html','','Pour choisir','Comparer <em>les accessoires.</em>','À quoi sert chacun, en une phrase. Et son prix.','Comparer','n','')]
    _noms="L'anneau Les poids Les bracelets La barre Le tapis Le rouleau Le cercle Les bandes La brique Le ballon Le coffret Le kit".split(' ')
    _ms='<div class="dr-v dr-m" aria-hidden="true">'+''.join('<span>'+(' · '.join(["L'anneau","Les poids","Les bracelets lestés","La barre ondulée","Le tapis épais","Le rouleau"])+' · ')*2+'</span>' if k%2==0 else '<span>'+(' · '.join(["Le cercle","Les 3 bandes","La brique","Le petit ballon","Le coffret","Les kits"])+' · ')*2+'</span>' for k in range(4))+'</div>'
    _drs=''.join(f'<a class="dr{" dr-n" if c=="n" else ""}" href="{h}" style="--i:{i};--bg:{bg or "#0F2E36"}"><div class="dr-t"><span class="dr-k">{k}</span><h2>{ti}</h2><p>{p}</p><span class="dr-b">{b}</span></div>'+(_ms if c=='n' else f'<div class="dr-v {c}">{v}</div>')+'</a>' for i,(h,bg,k,ti,p,b,c,v) in enumerate(_D))
    _hub=_cxo+'\n<section class="dr-w" aria-label="La collection, par partie">'+_drs+'</section>\n'+_scr
    _cf.write_text(_t[:_ma]+'\n'+_hub+'\n'+_t[_mb:])
    # sous-pages
    _ORD=[('charges','Les <em>charges.</em>',"L'anneau, les poids, les bracelets lestés, la barre ondulée. De 49 à 229&nbsp;€.",'n4'),
          ('sol','Le <em>sol.</em>','Le tapis épais et le rouleau.','n2'),
          ('essentiels','Les <em>essentiels.</em>','Le cercle, les 3 bandes, la brique, le petit ballon. De 25 à 39&nbsp;€.','n4'),
          ('coffrets','Les <em>coffrets.</em>',"Le coffret à 79&nbsp;€, le kit marron à 229&nbsp;€, le kit complet à 580&nbsp;€.",'n3'),
          ('composer','Votre coffret, <em>à votre façon.</em>','Choisissez la couleur, puis les pièces. Le total se fait tout seul.',''),
          ('comparer','Comparer <em>les accessoires.</em>','À quoi sert chacun, en une phrase. Et son prix.','')]
    _NX={'charges':('sol','Le <em>sol.</em>'),'sol':('essentiels','Les <em>essentiels.</em>'),'essentiels':('coffrets','Les <em>coffrets.</em>'),
         'coffrets':('composer','Créer <em>mon coffret.</em>'),'composer':('comparer','Comparer <em>les accessoires.</em>'),'comparer':('collection','Toute <em>la collection.</em>')}
    _TT={'charges':'Les charges','sol':'Le sol','essentiels':'Les essentiels','coffrets':'Les coffrets','composer':'Créer mon coffret','comparer':'Comparer les accessoires'}
    for _h,_ti,_p,_n in _ORD:
        if _h in _ch: _body=_ch[_h].replace(f'<section class="cx-ch" id="cx-{_h}">',f'<section class="cx-ch cx-solo {_n}" id="cx-{_h}">',1)
        elif _h=='composer': _body=_cpz.replace('<section class="cpz"','<section class="cpz solo"',1)
        else: _body='<section class="cmp-s">'+_cmp.replace('<div class="cmp rv">','<div class="cmp solo">',1)+'</section>'
        _nh,_nt=_NX[_h]
        _nx=(f'<nav class="nx" aria-label="Et ensuite"><a class="nx-a" href="{_nh}.html"><div><span class="nx-k">Et ensuite</span><b>{_nt}</b></div><span class="nx-b">Découvrir</span></a>'
             '<div class="nx-r">'+''.join(f'<a href="{x}.html">{_TT[x]}</a>' for x in _TT if x not in (_h,_nh))+'<a href="collection.html">Toute la collection</a></div></nav>')
        _o=(f'<section class="pgo pgo-s pgo-x"><div class="pgo-k"><div class="pgo-in"><p class="pgo-ki"><a href="collection.html" style="color:inherit;text-decoration:none">La collection</a></p><h1>{_ti}</h1>'
            f'<p class="pgo-p">{_p}</p></div><span class="pgo-cue" aria-hidden="true"></span></div></section>')
        _pt=_t[:_ma]+'\n'+_o+'\n'+_body+'\n'+_nx+'\n'+_scr+'\n'+_t[_mb:]
        _pt=_re18.sub(r'<title>[^<]*</title>',f'<title>{_TT[_h]} | VAURE</title>',_pt,count=1)
        (_d15/(_h+'.html')).write_text(_pt)
# liens partout
for _f in _d15.glob('*.html'):
    _x=_f.read_text(); _o=_x
    _x=_x.replace('collection.html#guide','comparer.html').replace('collection.html#cx-compose','composer.html')
    for _k in ['charges','sol','essentiels','coffrets']: _x=_x.replace(f'collection.html#cx-{_k}',f'{_k}.html')
    if _x!=_o: _f.write_text(_x)
print('collection en pages ok')

# --- ag.25 : la plus belle photo de chaque produit ---
_SW={'vaure-photo-piece-brique.webp':'vaure-piece-brique-detouree.webp','vaure-photo-piece-ballon.webp':'vaure-tapis-ballon.webp'}
for _c in ['beige','grisvert','noir']: _SW[f'vaure-piece-poids-1kg-{_c}.webp']=f'vaure-detoure-poids-1kg-{_c}.webp'
for _f in _d15.glob('*.html'):
    _x=_f.read_text(); _o=_x
    for _a,_b in _SW.items(): _x=_x.replace(_a,_b)
    # bracelets : la photo portée aux poignets dans les cartes, le comparatif et la page d'entrée
    _x=_x.replace('<div class="im"><img src="../shopify/assets/vaure-piece-bracelets-blanc.webp" alt="Les bracelets lestés"','<div class="im"><img src="../shopify/assets/vaure-photo-bracelets-poignets.webp" alt="Les bracelets lestés"')
    _x=_x.replace('<a class="cmp-c" data-c="c" href="produit-bracelets.html"><div class="ci"><img src="../shopify/assets/vaure-piece-bracelets-blanc.webp"','<a class="cmp-c" data-c="c" href="produit-bracelets.html"><div class="ci"><img src="../shopify/assets/vaure-photo-bracelets-poignets.webp"')
    _x=_x.replace('<img src="../shopify/assets/vaure-piece-bracelets-thelait.webp" alt="" loading="lazy"></div></a>','<img src="../shopify/assets/vaure-piece-anneau-5lb-noir.webp" alt="" loading="lazy"></div></a>')
    if _x!=_o: _f.write_text(_x)
print('belles photos ok')
