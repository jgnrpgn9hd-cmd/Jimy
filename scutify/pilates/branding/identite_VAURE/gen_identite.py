# Charte d'identité visuelle VAURE : génère identite.html (pages 1600 x 1000).
# Rendu PDF/PNG : node rendu.js
A = '../../shopify/assets/'
LOGO = open('logo_inline.svg').read()
E = '<svg class="ic3" viewBox="0 0 30 30" aria-hidden="true"><rect x="0" y="2" width="30" height="5"/><rect x="0" y="12.5" width="21" height="5"/><rect x="0" y="23" width="30" height="5"/></svg>'

# pictogrammes maison : trait 1,6, bouts coupés net, pas d'arrondi
P = {
 'cercle': '<circle cx="24" cy="24" r="15"/><path d="M7 19v10M41 19v10"/><path d="M5 20h4v8H5zM39 20h4v8h-4z"/>',
 'bandes': '<path d="M6 14h36M6 24h36M6 34h36"/><path d="M6 14c-3 0-3 5 0 5h36c3 0 3-5 0-5"/><path d="M10 29h28"/>',
 'brique': '<path d="M6 20l14-8h22l-14 8z"/><path d="M6 20v16h22V20M28 36l14-8V12"/>',
 'ballon': '<circle cx="24" cy="24" r="16"/><path d="M10 18c8 5 20 5 28 0"/>',
 'planche': '<path d="M4 32l8-12h24l8 12z"/><path d="M16 26v-8M32 26v-8M14 18h4M30 18h4"/>',
 'tapis': '<path d="M6 34h30"/><circle cx="38" cy="29" r="5"/><path d="M6 24h32"/>',
 'livraison': '<path d="M4 14h24v20H4zM28 20h9l7 7v7H28"/><circle cx="12" cy="36" r="3"/><circle cx="36" cy="36" r="3"/>',
 'retour': '<path d="M14 16H34a8 8 0 0 1 0 16H12"/><path d="M19 11l-6 5 6 5"/>',
 'une-fois': '<path d="M6 14h36v22H6zM6 20h36"/><path d="M12 30h8"/>',
 'question': '<path d="M6 8h36v26H22l-8 7v-7H6z"/><path d="M18 18h12M18 24h8"/>',
}
def pic(k, s=48): return f'<svg class="pic" viewBox="0 0 48 48" width="{s}" height="{s}" aria-hidden="true">{P[k]}</svg>'

CSS = '''
:root{--bleu:#174E5C;--clair:#5E9EA3;--lagon:#3FA3A9;--ecume:#F2F7F7;--brume:#E4EEEF;--blanc:#FFFFFF;--encre:#1D3A42;--doux:#5B7378;
--serif:'Instrument Serif',Georgia,serif;--sans:'Jost',system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{background:#cfd8da}
body{font-family:var(--sans);font-weight:300;color:var(--encre);-webkit-font-smoothing:antialiased}
.pg{width:1600px;height:1000px;background:var(--blanc);position:relative;overflow:hidden;margin:0 auto 30px;padding:90px 110px;page-break-after:always;break-after:page}
@media print{html{background:none}.pg{margin:0}}
img{display:block;width:100%;height:100%;object-fit:cover}
h1,h2,h3{font-family:var(--serif);font-weight:400;color:var(--bleu);letter-spacing:-.005em;line-height:1}
h2{font-size:84px}
h2 em,h1 em{font-style:italic}
.k{font-size:13px;letter-spacing:.22em;text-transform:uppercase;color:var(--doux);display:flex;align-items:center;gap:14px}
.k .ic3{width:16px;height:16px;fill:var(--lagon)}
.no{position:absolute;bottom:50px;right:110px;font-size:12px;letter-spacing:.2em;color:var(--doux)}
.no b{font-weight:400;color:var(--bleu)}
.pg .bas{position:absolute;bottom:50px;left:110px;width:110px;color:var(--bleu)}
.pg .bas .lg{width:100%;height:auto;--logoE:var(--lagon)}
p{font-size:19px;line-height:1.6}
.sm{font-size:15px;line-height:1.55;color:var(--doux)}
.lg{display:block}
.pic{fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:butt;stroke-linejoin:miter}
/* couverture */
.cv{background:var(--bleu);color:#fff;display:grid;grid-template-columns:1fr 560px;padding:0}
.cv .l{padding:90px 110px;display:flex;flex-direction:column;justify-content:space-between}
.cv .lg{width:520px;height:auto;color:#fff;--logoE:#9CCBCE}
.cv h1{color:#fff;font-size:44px;margin-top:40px}
.cv .k{color:#9CCBCE}
.cv .sig{font-family:var(--serif);font-size:30px;color:#fff;line-height:1.35}
.cv .sig span{display:block}
.cv .sig span:nth-child(2){padding-left:0}
/* concept */
.cc{display:grid;grid-template-columns:1fr 1fr;gap:100px;align-items:center}
.trois{display:grid;gap:46px}
.trois div{display:grid;grid-template-columns:auto 1fr;gap:34px;align-items:center}
.trois i{display:block;height:22px;background:var(--lagon)}
.trois div:nth-child(1) i,.trois div:nth-child(3) i{width:240px}.trois div:nth-child(2) i{width:168px}
.trois b{font-family:var(--serif);font-weight:400;font-size:56px;color:var(--bleu)}
.trois small{display:block;font-size:15px;color:var(--doux);margin-top:4px}
/* logo */
.lo{display:grid;grid-template-columns:1.3fr 1fr;gap:60px;margin-top:50px}
.lo .bx{display:flex;align-items:center;justify-content:center;min-height:250px}
.lo .bx .lg{width:62%;height:auto}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.zone{position:relative;border:1px dashed var(--clair);padding:46px}
.zone .lg{width:100%;color:var(--bleu);--logoE:var(--lagon)}
.zone:after{content:"x = hauteur du E";position:absolute;bottom:-28px;left:0;font-size:13px;color:var(--doux)}
.rg{list-style:none;display:grid;gap:12px;font-size:16px;margin-top:30px}
.rg li{display:flex;gap:12px}.rg li:before{content:"—";color:var(--lagon)}
.non{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:40px}
.non div{background:var(--ecume);height:110px;display:flex;align-items:center;justify-content:center;position:relative}
.non div .lg{width:70%;height:auto}
.non div:after{content:"";position:absolute;top:10px;right:10px;width:16px;height:2px;background:#b5524a;transform:rotate(45deg);box-shadow:0 0 0 0 transparent}
.non div:before{content:"";position:absolute;top:10px;right:10px;width:16px;height:2px;background:#b5524a;transform:rotate(-45deg)}
.non small{display:block;font-size:13px;color:var(--doux);margin-top:8px}
/* couleurs */
.co{display:grid;grid-template-columns:2.2fr 1fr 1fr 1fr 1fr 1fr;gap:0;height:520px;margin-top:50px}
.co div{padding:26px;display:flex;flex-direction:column;justify-content:flex-end;font-size:14px;line-height:1.6}
.co b{font-family:var(--serif);font-weight:400;font-size:34px;display:block;margin-bottom:8px}
.pr{display:flex;height:16px;margin-top:40px}
.pr span{display:block;height:100%}
/* typo */
.ty{display:grid;grid-template-columns:1.25fr 1fr;gap:90px;margin-top:40px}
.ty .big{font-family:var(--serif);font-size:200px;line-height:.9;color:var(--bleu)}
.ty .big em{font-style:italic}
.ty .sa{font-family:var(--sans);font-size:96px;font-weight:300;color:var(--bleu);line-height:1}
.sc{display:grid;gap:22px;margin-top:20px;border-top:1px solid var(--brume);padding-top:24px}
.sc div{display:grid;grid-template-columns:150px 1fr;align-items:baseline;gap:20px}
.sc span{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--doux)}
/* motif */
.mo{display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px;margin-top:50px}
.mo>div{background:var(--ecume);height:520px;padding:36px;display:flex;flex-direction:column;justify-content:space-between}
.mo h3{font-size:34px}
.raies{display:grid;gap:18px}
.raies i{display:block;height:6px;background:var(--bleu)}
.raies i:nth-child(2){width:70%}
.num{font-family:var(--serif);font-size:120px;color:var(--bleu);line-height:1}
.num small{display:block;font-family:var(--sans);font-size:13px;letter-spacing:.2em;color:var(--lagon);margin-bottom:10px}
.pics{display:grid;grid-template-columns:repeat(5,1fr);gap:26px;color:var(--bleu);margin-top:10px}
.pics div{display:grid;justify-items:center;gap:10px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--doux)}
.pics .pic{color:var(--bleu)}
/* photo */
.ph{display:grid;grid-template-columns:1.2fr 1fr 1fr;grid-template-rows:minmax(0,1fr) minmax(0,1fr);gap:18px;height:640px;margin-top:40px}
.ph>div{min-height:0;overflow:hidden}
.ph .a{grid-row:1/3}
.ph .t{background:var(--ecume);padding:28px;font-size:15px;line-height:1.6}
.ph .t b{display:block;font-family:var(--serif);font-weight:400;font-size:28px;color:var(--bleu);margin-bottom:8px}
.ph .t ul{list-style:none;display:grid;gap:6px}
.ph .t li:before{content:"— ";color:var(--lagon)}
/* ton */
.to{display:grid;grid-template-columns:1fr 1fr;gap:70px;margin-top:50px}
.to .c{border-top:2px solid var(--bleu);padding-top:20px}
.to .c.x{border-color:#c9d3d5}
.to .c h3{font-size:36px;margin-bottom:20px}
.to .c.x h3{color:var(--doux)}
.to q{display:block;font-family:var(--serif);font-size:30px;line-height:1.25;color:var(--bleu);margin-bottom:22px;quotes:"« " " »"}
.to .c.x q{color:#8aa0a4;text-decoration:line-through;text-decoration-thickness:1px}
/* applications */
.ap{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:40px}
.ig{aspect-ratio:1;position:relative;overflow:hidden}
.ig .lgx{position:absolute;left:30px;bottom:28px;width:110px}
.ig .lgx .lg{width:100%;height:auto}
.ig1{background:var(--bleu);color:#fff;padding:40px;display:flex;flex-direction:column;justify-content:space-between}
.ig1 q{font-family:var(--serif);font-size:44px;line-height:1.1;quotes:none}
.ig1 .k{color:#9CCBCE}
.ig2 img{position:absolute;inset:0}
.ig2 .cap{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(to top,rgba(12,38,45,.6),transparent);padding:80px 30px 70px;color:#fff;font-family:var(--serif);font-size:36px;line-height:1.1}
.ig3{background:var(--ecume);padding:40px;display:flex;flex-direction:column;justify-content:space-between}
.ig3 .n{font-family:var(--serif);font-size:150px;color:var(--bleu);line-height:.9}
.ig3 p{font-family:var(--serif);font-size:30px;line-height:1.15;color:var(--bleu)}
.ig3 small{font-size:12px;color:var(--doux)}
.ap2{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:24px;margin-top:40px;height:600px}
.box{background:var(--brume);position:relative;display:flex;align-items:center;justify-content:center}
.box .bx3{width:70%;aspect-ratio:1.45;background:var(--bleu);position:relative}
.box .bx3 .lg{position:absolute;left:50%;top:50%;width:46%;height:auto;transform:translate(-50%,-50%);color:#fff;--logoE:#9CCBCE}
.box .bx3:after{content:"Respire · Gaine · Aligne";position:absolute;left:0;right:0;bottom:18px;text-align:center;color:#9CCBCE;font-size:11px;letter-spacing:.24em;text-transform:uppercase}
.cr{display:grid;gap:24px}
.carte{background:#fff;border:1px solid var(--brume);padding:30px;display:flex;flex-direction:column;justify-content:space-between}
.carte .ic3{width:30px;height:30px;fill:var(--lagon)}
.carte p{font-family:var(--serif);font-size:24px;line-height:1.25;color:var(--bleu)}
.carte small{font-size:12px;color:var(--doux)}
.etq{background:var(--bleu);color:#fff;padding:30px;display:flex;flex-direction:column;justify-content:space-between}
.etq .ic3{width:30px;height:30px;fill:#9CCBCE}
.etq b{font-family:var(--serif);font-weight:400;font-size:34px;display:block}
.etq dl{display:grid;grid-template-columns:auto 1fr;gap:6px 18px;font-size:13px;color:#cfe3e4}
.mail{background:var(--ecume);padding:0;display:flex;flex-direction:column}
.mail .hd{background:#fff;padding:22px 30px;border-bottom:1px solid var(--brume)}
.mail .hd .lg{width:120px;height:auto;color:var(--bleu);--logoE:var(--lagon)}
.mail .bd{padding:30px;display:flex;flex-direction:column;gap:14px;flex:1}
.mail .bd h3{font-size:36px}
.mail .bd .bt{align-self:flex-start;background:var(--bleu);color:#fff;font-size:12px;letter-spacing:.16em;text-transform:uppercase;padding:14px 22px;margin-top:auto}
'''

def num(n, titre): return f'<div class="no">{titre} &nbsp; <b>{n:02d}</b></div><div class="bas">{LOGO}</div>'

pages = []
# 1 couverture
pages.append(f'''<section class="pg cv"><div class="l">
<span class="k">{E} Identité visuelle · 2026</span>
<div>{LOGO}<h1>Accessoires de Pilates pour la maison.</h1></div>
<div class="sig"><span>Respire.</span><span>Gaine.</span><span>Aligne.</span></div>
</div><div style="height:1000px"><img src="{A}vaure-photo-allongee-blanc.webp" alt=""></div></section>''')

# 2 concept
pages.append(f'''<section class="pg"><div class="cc"><div>
<span class="k">{E} Le concept</span>
<h2 style="margin:30px 0 34px">Trois traits, <em>une méthode.</em></h2>
<p>Tout part du E de VAURE, dessiné avec trois traits. Ce sont les trois gestes que l'on répète à chaque séance de Pilates. Le trait du milieu est plus court, comme le centre du corps qu'on vient chercher.</p>
<p style="margin-top:18px">Ces trois traits deviennent la signature de la marque : dans le logo, dans les titres, sur les emballages et dans les publications.</p>
</div>
<div class="trois">
<div><i></i><span><b>Respire.</b><small>Le souffle guide chaque mouvement.</small></span></div>
<div><i></i><span><b>Gaine.</b><small>Le centre du corps, la force qui tient tout.</small></span></div>
<div><i></i><span><b>Aligne.</b><small>La posture, du bassin à la nuque.</small></span></div>
</div></div>{num(2,"Concept")}</section>''')

# 3 logo
pages.append(f'''<section class="pg">
<span class="k">{E} Le logo</span>
<div class="lo">
<div style="display:grid;gap:20px">
<div class="bx" style="background:var(--blanc);border:1px solid var(--brume);color:var(--bleu);--logoE:var(--lagon)">{LOGO}</div>
<div class="g2"><div class="bx" style="background:var(--bleu);color:#fff;--logoE:#9CCBCE;min-height:200px">{LOGO}</div><div class="bx" style="min-height:200px;position:relative;overflow:hidden"><img src="{A}vaure-photo-dos-studio.webp" alt="" style="position:absolute;inset:0"><div style="position:relative;width:100%;display:flex;justify-content:center;color:#fff;--logoE:#fff">{LOGO}</div></div></div>
</div>
<div>
<div class="zone">{LOGO}</div>
<ul class="rg" style="margin-top:50px">
<li>Espace libre autour du logo : au moins la hauteur du E.</li>
<li>Taille minimale : 80 px à l'écran, 20 mm à l'impression.</li>
<li>Bleu VAURE sur fond clair, blanc sur fond bleu ou sur photo.</li>
<li>Le E seul sert d'icône : profil Instagram, étiquette, favicon.</li>
</ul>
<div class="non">
<div style="color:var(--bleu);--logoE:var(--lagon)"><span style="display:block;width:70%;transform:scaleX(1.4)">{LOGO}</span></div>
<div style="color:#E0A36A;--logoE:#E0A36A">{LOGO}</div>
<div style="color:var(--bleu);--logoE:var(--lagon)"><span style="display:block;width:70%;transform:rotate(-12deg)">{LOGO}</span></div>
<div style="background:var(--clair);color:var(--lagon);--logoE:var(--bleu)">{LOGO}</div>
</div>
<small class="sm" style="display:block;margin-top:10px">À éviter : déformer, changer de couleur, pencher, poser sur un fond sans contraste.</small>
</div></div>{num(3,"Logo")}</section>''')

# 4 couleurs
pages.append(f'''<section class="pg">
<span class="k">{E} Les couleurs</span>
<h2 style="margin:26px 0 0;font-size:64px">Du blanc, <em>beaucoup de blanc.</em> Et un bleu profond.</h2>
<div class="co">
<div style="background:var(--bleu);color:#fff"><b>Bleu VAURE</b>#174E5C<br>Logo, titres, boutons, fonds forts.</div>
<div style="background:var(--clair);color:#fff"><b>Bleu clair</b>#5E9EA3<br>Détails, numéros.</div>
<div style="background:var(--lagon);color:#fff"><b>Lagon</b>#3FA3A9<br>Le E, les 3 traits.</div>
<div style="background:var(--brume);color:var(--bleu)"><b>Brume</b>#E4EEEF<br>Fonds de section.</div>
<div style="background:var(--ecume);color:var(--bleu)"><b>Écume</b>#F2F7F7<br>Fonds doux.</div>
<div style="background:var(--blanc);color:var(--bleu);border:1px solid var(--brume)"><b>Blanc</b>#FFFFFF<br>La base.</div>
</div>
<div class="pr"><span style="width:60%;background:#fff;border:1px solid var(--brume)"></span><span style="width:20%;background:var(--ecume)"></span><span style="width:13%;background:var(--bleu)"></span><span style="width:5%;background:var(--clair)"></span><span style="width:2%;background:var(--lagon)"></span></div>
<p class="sm" style="margin-top:12px">Proportions : 60 % blanc · 20 % écume et brume · 13 % bleu VAURE · 5 % bleu clair · 2 % lagon. Texte courant en encre #1D3A42. Jamais de rouge ni de couleur vive.</p>
{num(4,"Couleurs")}</section>''')

# 5 typographie
pages.append(f'''<section class="pg">
<span class="k">{E} La typographie</span>
<div class="ty"><div>
<div class="big">Aa <em>Aa</em></div>
<h3 style="font-size:40px;margin-top:30px">Instrument Serif</h3>
<p class="sm" style="margin-top:8px">Pour les titres. Fine, élancée, avec une italique pour le mot qui compte : « Le mouvement, <em style="font-family:var(--serif);font-size:18px">chez soi.</em> »</p>
<div class="sc">
<div><span>Titre 1</span><h3 style="font-size:64px">Le mouvement, <em>chez soi.</em></h3></div>
<div><span>Titre 2</span><h3 style="font-size:40px">Revenir à <em>l'essentiel.</em></h3></div>
</div></div>
<div>
<div class="sa">Aa Bb 123</div>
<h3 style="font-size:40px;margin-top:30px">Jost</h3>
<p class="sm" style="margin-top:8px">Pour les textes, menus et boutons. Géométrique comme le logo, très lisible sur téléphone.</p>
<div class="sc">
<div><span>Surtitre</span><span style="color:var(--bleu);letter-spacing:.22em">Nos essentiels</span></div>
<div><span>Texte</span><p style="font-size:17px">Quelques accessoires bien choisis, un coin de salon, et vous pratiquez à l'heure qui vous convient.</p></div>
<div><span>Bouton</span><span style="background:var(--bleu);color:#fff;padding:14px 22px;letter-spacing:.16em;justify-self:start">Découvrir la collection →</span></div>
</div></div></div>
<p class="sm" style="margin-top:34px">Les deux polices sont gratuites (Google Fonts). Le logo, lui, est un dessin : on ne le réécrit jamais avec une police.</p>
{num(5,"Typographie")}</section>''')

# 6 éléments graphiques
picrow = ''.join(f'<div>{pic(k,56)}{n}</div>' for k,n in [('cercle','Cercle'),('bandes','Bandes'),('brique','Brique'),('ballon','Ballon'),('planche','Planche'),('livraison','Livraison'),('retour','Retours'),('une-fois','Une fois'),('question','Question'),('tapis','Tapis')])
pages.append(f'''<section class="pg">
<span class="k">{E} Les éléments graphiques</span>
<div class="mo">
<div><h3>Les 3 traits</h3><div class="raies"><i></i><i></i><i></i></div><p class="sm">Repère de section, puce, séparateur. Toujours trois, celui du milieu plus court.</p></div>
<div><h3>Les numéros</h3><div class="num"><small>— 01</small>01</div><p class="sm">Les étapes et les bénéfices sont numérotés 01, 02, 03, en serif. Ça rappelle une séance qu'on suit pas à pas.</p></div>
<div><h3>Les pictogrammes</h3><div class="pics">{picrow}</div><p class="sm">Un trait fin, des bouts coupés net, aucun arrondi décoratif : le même dessin que le logo.</p></div>
</div>
<p class="sm" style="margin-top:26px">Angles droits partout (photos, boutons, cartes). Pas d'ombre, pas de dégradé de couleur. Un filet fin #E4EEEF pour séparer.</p>
{num(6,"Éléments graphiques")}</section>''')

# 7 photographie
pages.append(f'''<section class="pg">
<span class="k">{E} La photographie</span>
<div class="ph">
<div class="a"><img src="{A}vaure-photo-gainage-lateral.webp" alt="" style="object-position:30% center"></div>
<div><img src="{A}vaure-photo-allongee-blanc.webp" alt=""></div>
<div class="t"><b>À faire</b><ul><li>Lumière du jour, douce.</li><li>Tenues blanches, grises ou écrues.</li><li>Gros plans sur le corps en mouvement.</li><li>Fonds clairs ou ombre franche, murs nus.</li><li>Les produits sur fond blanc, sans retouche.</li></ul></div>
<div class="t"><b>À éviter</b><ul><li>Images qui ont l'air faites par IA.</li><li>Couleurs saturées, filtres forts.</li><li>Sourires forcés face caméra.</li><li>Images Pinterest sans droits.</li><li>Textes écrits sur les photos produits.</li></ul></div>
<div><img src="{A}vaure-photo-dos-etire.webp" alt=""></div>
</div>
{num(7,"Photographie")}</section>''')

# 8 ton
pages.append(f'''<section class="pg">
<span class="k">{E} La façon de parler</span>
<h2 style="margin:26px 0 0;font-size:64px">Comme une grande sœur <em>qui fait du Pilates.</em></h2>
<div class="to">
<div class="c"><h3>On dit</h3><q>Quand vous voulez, même à 22 h en pyjama.</q><q>Un cours en studio coûte 25 à 35 €. Vos accessoires, vous les payez une seule fois.</q><q>Pas de faux avis, pas de fausse promo : un prix, un seul.</q></div>
<div class="c x"><h3>On ne dit pas</h3><q>Transformez votre corps en 7 jours !</q><q>-50 % seulement aujourd'hui, plus que 2 h !</q><q>Des milliers de clientes nous adorent.</q></div>
</div>
<p class="sm" style="margin-top:30px">Vouvoiement toujours. Des mots simples, des phrases courtes. L'émotion se sent, elle ne s'écrit pas. Aucune promesse médicale.</p>
{num(8,"Ton")}</section>''')

# 9 applications réseaux
pages.append(f'''<section class="pg">
<span class="k">{E} Applications · Instagram</span>
<div class="ap">
<div class="ig ig1"><span class="k">{E} Bénéfice 02</span><q>Quand vous voulez, même à 22 h en pyjama.</q><div style="width:120px;color:#fff;--logoE:#9CCBCE">{LOGO}</div></div>
<div class="ig ig2"><img src="{A}vaure-photo-allongee-blanc.webp" alt=""><div class="cap">Revenir à l'essentiel.</div><div class="lgx" style="color:#fff;--logoE:#fff">{LOGO}</div></div>
<div class="ig ig3"><span class="k">{E} Le chiffre</span><div><div class="n">20 %</div><p>des femmes font le renforcement musculaire recommandé.</p></div><small>Santé publique France, Baromètre 2021</small></div>
</div>
<p class="sm" style="margin-top:24px">Trois modèles qui tournent : une phrase sur fond bleu, une photo avec un titre court, un chiffre vrai et sourcé.</p>
{num(9,"Instagram")}</section>''')

# 10 applications objets
pages.append(f'''<section class="pg">
<span class="k">{E} Applications · Colis et e-mail</span>
<div class="ap2">
<div class="box" style="padding:0;overflow:hidden;position:relative"><img src="{A}vaure-photo-objets-marques.webp" alt="" style="position:absolute;inset:0"><span style="position:absolute;left:20px;bottom:18px;background:#fff;color:var(--bleu);font-size:12px;letter-spacing:.14em;text-transform:uppercase;padding:8px 12px">Marquage : logo gris ton sur ton</span></div>
<div class="cr">
<div class="carte">{E}<p>Merci d'avoir choisi VAURE. Respirez, prenez votre temps, et écrivez-nous si vous avez une question.</p><small>Léo, fondateur</small></div>
<div class="etq">{E}<div><b>La brique</b><dl><dt>Dimensions</dt><dd>22,8 × 15,2 × 7,2 cm</dd><dt>Poids</dt><dd>180 g</dd></dl></div></div>
</div>
<div class="mail"><div class="hd">{LOGO}</div><div class="bd"><span class="k">{E} Votre commande</span><h3>C'est en route.</h3><p class="sm">Votre colis vient de partir. Voici votre numéro de suivi.</p><span class="bt">Suivre mon colis →</span></div></div>
</div>
<p class="sm" style="margin-top:24px">Logo ton sur ton sur les objets (image d'intention), carte de remerciement, étiquette produit, e-mail d'expédition.</p>
{num(10,"Colis et e-mail")}</section>''')

html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>VAURE · Identité visuelle</title>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>'''
open('identite.html','w').write(html)
open('pictos.svg.txt','w').write('\n'.join(f'{k}: <svg viewBox="0 0 48 48" fill="none" stroke="#174E5C" stroke-width="1.6">{v}</svg>' for k,v in P.items()))
print(len(pages),'pages')
