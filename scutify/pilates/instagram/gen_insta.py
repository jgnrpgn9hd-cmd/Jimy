# Identité Instagram VAURE « Après la fermeture » : génère les visuels (HTML) rendus par rendu.js
# Fond nuit, chaque pièce posée dans un rond de lumière (la lampe du salon), trois traits du logo comme repère.
import os, json
D = os.path.dirname(os.path.abspath(__file__))
A = '../../shopify/assets/'
OUT = os.path.join(D, 'html'); os.makedirs(OUT, exist_ok=True)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Jost:wght@300;400;500&display=swap');
:root{--nuit:#0F2E36;--pet:#174E5C;--ciel:#BFDCDF;--blanc:#F3F5F4;--brume:#E3EAEB}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:WPX;height:HPX;overflow:hidden;background:var(--nuit)}
.c{position:absolute;inset:0;overflow:hidden;font-family:Jost,sans-serif}
.nuit{background:radial-gradient(120% 80% at 50% 62%,#163F4A 0%,#0F2E36 55%,#0B242B 100%);color:var(--blanc)}
.jour{background:var(--ciel);color:var(--nuit)}
.s{font-family:'Instrument Serif',serif;font-weight:400;letter-spacing:-.015em;line-height:.96}
.s em{font-style:italic}
.l{font-size:36px;font-weight:400;opacity:.82}
.p{font-size:42px;font-weight:300;line-height:1.32}
.nuit .p{color:#C6D6D9}
.ab{position:absolute}
.lampe{position:absolute;border-radius:50%;background:radial-gradient(closest-side,#EEF3F2 0%,#E4EDEE 38%,#D3E3E5 56%,rgba(196,219,222,.86) 66%,rgba(178,206,210,.52) 76%,rgba(150,185,191,.22) 87%,rgba(120,160,168,.07) 95%,rgba(120,160,168,0) 100%)}
.ombre{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(11,36,43,.34),rgba(11,36,43,.12) 60%,rgba(11,36,43,0))}
.c::after{content:'';position:absolute;inset:-50%;pointer-events:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='220' height='220' filter='url(%23n)'/%3E%3C/svg%3E");opacity:.16;mix-blend-mode:overlay;animation:grain 1s steps(6) infinite}
.c::before{content:'';position:absolute;inset:0;pointer-events:none;z-index:5;background:radial-gradient(130% 100% at 50% 50%,transparent 62%,rgba(6,22,27,.38))}
.jour::before{background:none}
@keyframes grain{0%{transform:translate(0,0)}20%{transform:translate(-4%,3%)}40%{transform:translate(3%,-5%)}60%{transform:translate(-2%,6%)}80%{transform:translate(5%,1%)}100%{transform:translate(0,0)}}
@keyframes rev{from{clip-path:inset(0 0 100% 0);transform:translateY(60px)}to{clip-path:inset(-10% 0 -20% 0);transform:none}}
@keyframes push{from{transform:scale(1)}to{transform:scale(1.06)}}
.rai{position:absolute;background:radial-gradient(46% 100% at 50% 100%,rgba(191,220,223,.16),rgba(191,220,223,.05) 60%,rgba(191,220,223,0) 100%)}
.ob{position:absolute;object-fit:contain;filter:drop-shadow(0 26px 30px rgba(11,36,43,.30))}
.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.nuitph{position:absolute;inset:0;background:linear-gradient(to top,rgba(11,36,43,.94) 8%,rgba(15,46,54,.55) 48%,rgba(15,46,54,.25));mix-blend-mode:multiply}
.traits{position:absolute;display:flex;flex-direction:column;gap:9px}
.traits i{display:block;width:56px;height:5px;border-radius:3px;background:currentColor;opacity:.22}
.traits i.on{opacity:1}
.pied{position:absolute;left:84px;right:84px;display:flex;justify-content:space-between;align-items:baseline;font-size:30px;font-weight:400}
.pied b{font-weight:300;letter-spacing:.42em;font-size:30px}
.pied span{opacity:.7}
.li{display:flex;justify-content:space-between;border-top:1px solid rgba(243,245,244,.22);padding:22px 0;font-size:42px;font-weight:300}
.li:last-child{border-bottom:1px solid rgba(243,245,244,.22)}
.a{animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,.7,.1,1)}
@keyframes up{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes off{from{opacity:1}to{opacity:0}}
@keyframes allume{0%{opacity:0}12%{opacity:.55}18%{opacity:.2}34%{opacity:1}100%{opacity:1}}
@keyframes pose{from{opacity:0;transform:translateY(-70px) scale(.96)}to{opacity:1;transform:none}}
@keyframes zoom{from{transform:scale(1.14)}to{transform:scale(1)}}
@keyframes trait{from{opacity:.22}to{opacity:1}}
"""

def page(nom, w, h, corps, dur=0, js=''):
    css = CSS.replace('WPX', f'{w}px').replace('HPX', f'{h}px')
    open(os.path.join(OUT, nom + '.html'), 'w').write(
        f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><style>{css}</style></head><body>{corps}<script>{js}</script></body></html>")
    L.append((nom, w, h, dur))

def traits(n=3, x=84, y=84, anim=None):
    t = ''.join(f"<i class='{'on' if k < n else ''}'" + (f" style='animation:trait .3s {anim[k]}s both'" if anim and k < len(anim) else '') + "></i>" for k in range(3))
    return f"<div class='traits' style='left:{x}px;top:{y}px'>{t}</div>"

def pied(serie, h, bas=80):
    return f"<div class='pied' style='bottom:{bas}px'><b>VAURE</b><span>{serie}</span></div>"

def lampe(cx, cy, r, f, ow, oh, rot=0, oy=0, rai=True, anim=''):
    """Rond de lumière centré (cx,cy) de rayon r, objet f (ow×oh) posé dedans."""
    s = ''
    if rai:
        s += f"<div class='rai {anim and 'a'}' style='left:{cx-r*1.1}px;top:0;width:{r*2.2}px;height:{cy}px;{anim and f'animation:allume 1.1s {anim}s both'}'></div>"
    s += f"<div class='lampe {anim and 'a'}' style='left:{cx-r}px;top:{cy-r*0.62}px;width:{2*r}px;height:{1.24*r}px;{anim and f'animation:allume 1.1s {anim}s both'}'></div>"
    st = f"left:{cx-ow/2}px;top:{cy-oh/2+oy}px;width:{ow}px;height:{oh}px;transform:rotate({rot}deg);"
    if anim:
        st += f"animation:pose .9s {float(anim)+.35}s both"
    s += f"<div class='ombre {anim and 'a'}' style='left:{cx-ow*0.42}px;top:{cy+oh*0.42+oy-22}px;width:{ow*0.84}px;height:64px;{anim and f'animation:fade .8s {float(anim)+.7}s both'}'></div>"
    s += f"<img class='ob {anim and 'a'}' src='{A}{f}' style='{st}' alt=''>"
    return s

L = []
P = (1080, 1350); V = (1080, 1920)

# Pièces (vrais prix du site)
COF = 'vaure-detoure-coffret-cafe.webp'
CH = [("L'anneau", 'Dès 73 €', '5, 8, 10 ou 15 lb', 'vaure-piece-anneau-5lb-grisvert.webp', 620, 620, -6),
      ('Les poids', 'Dès 48 €', 'La paire, de 1 à 2,5 kg', 'vaure-detoure-poids-1kg-beige.webp', 640, 390, 8),
      ('Les bracelets lestés', '51 €', 'La paire, 450 g chacun', 'vaure-piece-bracelets-thelait.webp', 620, 620, 0),
      ('La barre ondulée', 'Dès 124 €', '15 ou 25 kg', 'vaure-piece-barre-15kg-grisvert.webp', 820, 820, -4)]
EX = [("Serrage", "entre les genoux", "Allongée sur le dos, genoux pliés, le cercle entre les genoux. Serrez en expirant, relâchez en inspirant.", "10 fois"),
      ("Pont", "avec le cercle", "Même position. Montez le bassin en serrant le cercle, redescendez lentement.", "8 à 10 fois"),
      ("Serrage", "des bras", "Assise, dos droit, le cercle devant la poitrine entre les paumes. Serrez en expirant, sans lever les épaules.", "10 fois")]

# ================= PUBLICATIONS (ordre de mise en ligne) =================
# G1 Sous la lampe : le coffret (carrousel 4)
page('g1_coffret_1', *P, f"""<div class='c nuit'>{traits(1)}
{lampe(540, 820, 560, COF, 860, 590)}
<h1 class='s ab' style='left:80px;top:170px;font-size:150px'>Le coffret,<br><em>49 €.</em></h1>{pied('Sous la lampe', 0)}</div>""")
page('g1_coffret_2', *P, f"""<div class='c nuit'>{traits(2)}
<p class='l ab' style='left:84px;top:190px'>Dans la boîte</p>
<div class='ab' style='left:84px;right:84px;top:260px'>{''.join(f"<div class='li'><span>{x}</span></div>" for x in ["L'anneau","Le petit ballon","Les 3 bandes en tissu","La sangle","Les chaussettes","5 fiches de postures"])}</div>
{lampe(780, 1080, 300, COF, 440, 302, rai=False)}{pied('Sous la lampe', 0)}</div>""")
page('g1_coffret_3', *P, f"""<div class='c jour'>{traits(3)}
<p class='l ab' style='left:84px;top:190px'>Deux cours en studio : 50 à 70 €</p>
<h1 class='s ab' style='left:76px;top:330px;font-size:210px'>Amorti<br>dès la <em>2<sup style='font-size:.45em'>e</sup></em><br>séance.</h1>{pied('Le calcul', 0)}</div>""")
page('g1_coffret_4', *P, f"""<div class='c nuit'>{traits(3)}
{lampe(540, 760, 470, COF, 700, 480)}
<p class='p ab' style='left:0;right:0;top:1090px;text-align:center'>Le coffret est sur studio-vaure.com</p>{pied('Sous la lampe', 0)}</div>""")

# G2 Le calcul : le prix d'une séance
page('g2_seance', *P, f"""<div class='c jour'>{traits(3)}
<p class='l ab' style='left:84px;top:190px'>Une séance de Pilates en studio</p>
<h1 class='s ab' style='left:70px;top:300px;font-size:330px'>25 à<br><em>35 €.</em></h1>
<p class='p ab' style='left:84px;top:1020px;width:820px'>À chaque cours. Le coffret VAURE : 49 €, une fois.</p>{pied('Le calcul', 0)}</div>""")

# G3 Après la fermeture : 22 h
page('g3_soir', *P, f"""<div class='c'><img class='ph' src='{A}vaure-photo-salon-soir.webp' alt=''><div class='nuitph'></div>
<div style='color:#F3F5F4'>{traits(3)}
<h1 class='s ab' style='left:80px;top:820px;font-size:190px'>22 h.<br><em>En pyjama.</em></h1>
{pied('Après la fermeture', 0)}</div></div>""")

# G4 Trois gestes : le cercle (carrousel 4)
page('g4_cercle_1', *P, f"""<div class='c'><img class='ph' src='{A}vaure-photo-cercle-mains.webp' alt=''><div class='nuitph'></div>
<div style='color:#F3F5F4'>{traits(0)}
<h1 class='s ab' style='left:80px;top:760px;font-size:160px'>Trois gestes<br><em>avec le cercle.</em></h1>
<p class='p ab' style='left:84px;top:1110px;color:#D4E2E4'>À enregistrer pour ce soir.</p>{pied('Trois gestes', 0)}</div></div>""")
for i, (t1, t2, d, n) in enumerate(EX):
    page(f'g4_cercle_{i+2}', *P, f"""<div class='c nuit'>{traits(i+1)}
{lampe(760, 330, 330, 'vaure-photo-piece-cercle.webp', 470, 470, rot=-14+14*i, rai=False)}
<h1 class='s ab' style='left:80px;top:640px;font-size:140px'>{t1}<br><em>{t2}</em></h1>
<p class='p ab' style='left:84px;top:960px;width:880px'>{d}</p>
<p class='l ab' style='left:84px;top:1150px;opacity:1'>{n}</p>{pied('Trois gestes', 0)}</div>""")

# G5 Le calcul : sur un an
page('g5_an', *P, f"""<div class='c jour'>{traits(3)}
<p class='l ab' style='left:84px;top:190px'>Deux cours par semaine en studio, sur un an</p>
<h1 class='s ab' style='left:70px;top:330px;font-size:250px'>2 600 à<br><em>3 640 €.</em></h1>
<p class='p ab' style='left:84px;top:960px;width:860px'>52 semaines, à 25 ou 35 € le cours. Le coffret : 49 €, et il reste chez vous.</p>{pied('Le calcul', 0)}</div>""")

# G6 Sous la lampe : les charges (carrousel 5)
page('g6_charges_1', *P, f"""<div class='c nuit'>{traits(0)}
<div class='lampe' style='left:-60px;top:300px;width:1200px;height:760px'></div>
<img class='ob' src='{A}{CH[3][3]}' style='left:140px;top:430px;width:800px;height:800px;transform:rotate(-4deg)' alt=''>
<img class='ob' src='{A}{CH[0][3]}' style='left:160px;top:330px;width:460px;height:460px;transform:rotate(-8deg)' alt=''>
<img class='ob' src='{A}{CH[1][3]}' style='left:560px;top:450px;width:400px;height:250px;transform:rotate(14deg)' alt=''>
<h1 class='s ab' style='left:80px;top:150px;font-size:170px'>Les <em>charges.</em></h1>
<p class='p ab' style='left:84px;top:1110px'>Quatre pièces, de 48 à 187 €.</p>{pied('Sous la lampe', 0)}</div>""")
LAY = [  # (cx, cy, r, échelle, haut du titre) : une mise en page différente pour chaque pièce
    (600, 560, 600, 1.25, 960), (470, 640, 560, 1.35, 1010), (560, 600, 580, 1.3, 980), (540, 560, 640, 1.18, 980)]
for i, (n, px, sp, f, ow, oh, rot) in enumerate(CH):
    cx, cy, r, k, ty = LAY[i]
    page(f'g6_charges_{i+2}', *P, f"""<div class='c nuit'>{traits(min(i+1,3))}
{lampe(cx, cy, r, f, ow*k, oh*k, rot=rot)}
<h1 class='s ab' style='left:80px;top:{ty}px;font-size:124px'>{n}</h1>
<div class='ab' style='left:84px;right:84px;top:{ty+150}px;display:flex;justify-content:space-between;font-size:40px'><span style='font-weight:300;opacity:.85'>{sp}</span><span>{px}</span></div>
{pied('Sous la lampe', 0)}</div>""")

# G7 Sous la lampe : le kit marron
page('g7_kitmarron', *P, f"""<div class='c nuit'>{traits(3)}
{lampe(540, 800, 560, 'vaure-piece-kitmarron-marron.webp', 760, 720)}
<h1 class='s ab' style='left:80px;top:170px;font-size:130px'>Sept pièces,<br><em>une seule couleur.</em></h1>
<div class='pied' style='bottom:80px'><b>VAURE</b><span>Le kit marron, 130 €</span></div></div>""")

# G8 Le calcul : le cercle
page('g8_cercle43', *P, f"""<div class='c jour'>{traits(3)}
<p class='l ab' style='left:84px;top:190px'>Le cercle de Pilates</p>
<h1 class='s ab' style='left:70px;top:300px;font-size:380px'><em>43 €.</em></h1>
<p class='p ab' style='left:84px;top:760px;width:600px'>Moins que deux cours en studio. Et il ne repart pas à la fin de la séance.</p>
<img class='ob' src='{A}vaure-photo-piece-cercle.webp' style='left:560px;top:700px;width:520px;height:520px;transform:rotate(-12deg)' alt=''>{pied('Le calcul', 0)}</div>""")

# G9 Sous la lampe : le sol (carrousel 3)
page('g9_sol_1', *P, f"""<div class='c nuit'>{traits(1)}
{lampe(540, 800, 600, 'vaure-piece-tapisepais-brume.webp', 860, 860, rot=-4)}
<h1 class='s ab' style='left:80px;top:150px;font-size:170px'>Le <em>sol.</em></h1>{pied('Sous la lampe', 0)}</div>""")
page('g9_sol_2', *P, f"""<div class='c nuit'>{traits(2)}
{lampe(540, 500, 520, 'vaure-piece-tapisepais-brume.webp', 700, 700)}
<h1 class='s ab' style='left:80px;top:900px;font-size:120px'>Le tapis <em>épais</em></h1>
<div class='ab' style='left:84px;right:84px;top:1060px;display:flex;justify-content:space-between;font-size:40px'><span style='font-weight:300;opacity:.85'>183 × 61 cm, 6 ou 8 mm</span><span>Dès 57 €</span></div>{pied('Sous la lampe', 0)}</div>""")
page('g9_sol_3', *P, f"""<div class='c nuit'>{traits(3)}
{lampe(540, 500, 480, 'vaure-piece-rouleau-bleu.webp', 600, 600, rot=-12)}
<h1 class='s ab' style='left:80px;top:900px;font-size:120px'>Le <em>rouleau</em></h1>
<div class='ab' style='left:84px;right:84px;top:1060px;display:flex;justify-content:space-between;font-size:40px'><span style='font-weight:300;opacity:.85'>30 × 10 cm, mousse EVA</span><span>42 €</span></div>{pied('Sous la lampe', 0)}</div>""")

# ================= REELS (1080 × 1920, zones sûres : 250 px en haut, 380 px en bas) =================
page('reel1_calcul', *V, f"""
<div class='c jour a' style='animation:off .5s 5s both'>{traits(3,84,280)}
 <p class='l ab a' style='left:84px;top:520px;animation:up .7s .2s both'>Une séance de Pilates en studio</p>
 <h1 class='s ab a' data-r style='left:70px;top:610px;font-size:300px;animation:rev 1.1s .4s both'><span id='n1'>0</span> à<br><em><span id='n2'>0</span> €.</em></h1>
 <p class='p ab a' style='left:84px;top:1260px;width:880px;animation:up .7s 2.6s both'>Dix séances : 250 à 350 €.</p></div>
<div class='c nuit a' style='animation:fade .01s 5.5s both'>
 {lampe(540, 1060, 600, COF, 900, 618, anim='5.7')}
 <h1 class='s ab a' data-r style='left:80px;top:330px;font-size:170px;animation:rev 1.1s 7s both'>Le coffret,<br><em>49 €.</em></h1></div>
<div class='c jour a' style='animation:fade .4s 9.6s both'>{traits(3,84,280)}
 <h1 class='s ab a' data-r style='left:76px;top:600px;font-size:220px;animation:rev 1.1s 9.8s both'>Amorti<br>dès la <em>2<sup style='font-size:.45em'>e</sup></em><br>séance.</h1>
 <p class='p ab a' style='left:84px;top:1380px;animation:up .7s 10.6s both'>studio-vaure.com</p></div>""", 13,
 "window.T=function(t){var a=Math.min(1,Math.max(0,(t-.5)/1.6));a=1-Math.pow(1-a,3);document.getElementById('n1').textContent=Math.round(25*a);document.getElementById('n2').textContent=Math.round(35*a)};T(0)")

seq = ''
for i, (n, px, sp, f, ow, oh, rot) in enumerate(CH):
    t0 = 1.8 + i * 2.4
    seq += f"""<div class='c nuit a' style='animation:fade .01s {t0}s both'>{traits(3,84,280,[t0+.2,t0+.3,t0+.4])}
 {lampe(540, 900, 560, f, ow*1.1, oh*1.1, rot=rot, anim=str(t0+.1))}
 <h1 class='s ab a' data-r style='left:80px;top:1340px;font-size:130px;animation:rev 1.1s {t0+.8}s both'>{n}</h1>
 <p class='p ab a' style='left:84px;top:1480px;animation:up .7s {t0+1}s both'>{sp}. {px}</p></div>"""
page('reel2_lampe', *V, f"""<div class='c nuit'>
<h1 class='s ab a' data-r style='left:80px;top:700px;font-size:190px;animation:rev 1.1s .2s both'>Le studio<br>est <em>fermé.</em></h1>
<p class='p ab a' style='left:84px;top:1120px;animation:up .7s .8s both'>Allumez la lampe.</p></div>{seq}
<div class='c nuit a' style='animation:fade .4s 11.5s both'><p class='ab' style='left:84px;top:860px;font-size:48px;font-weight:300;letter-spacing:.42em'>VAURE</p>
<p class='p ab' style='left:84px;top:950px'>Les charges, de 48 à 187 €. studio-vaure.com</p></div>""", 13.5)

ex = ''
for i, (t1, t2, d, n) in enumerate(EX):
    t0 = 3.2 + i * 3.4
    ex += f"""<div class='c nuit a' style='animation:fade .3s {t0}s both'>{traits(i+1,84,280)}
 {lampe(700, 560, 360, 'vaure-photo-piece-cercle.webp', 540, 540, rot=-14+14*i, rai=False, anim=str(t0))}
 <h1 class='s ab a' data-r style='left:80px;top:950px;font-size:140px;animation:rev 1.1s {t0+.4}s both'>{t1}<br><em>{t2}</em></h1>
 <p class='p ab a' style='left:84px;top:1250px;width:880px;animation:up .8s {t0+.8}s both'>{d} {n}.</p></div>"""
page('reel3_gestes', *V, f"""<div class='c'><img class='ph a' src='{A}vaure-photo-cercle-mains.webp' style='animation:zoom 3.6s 0s both' alt=''><div class='nuitph'></div>
<h1 class='s ab a' data-r style='left:80px;top:1040px;font-size:180px;color:#F3F5F4;animation:rev 1.1s .3s both'>Trois gestes<br><em>avec le cercle.</em></h1></div>{ex}
<div class='c nuit a' style='animation:fade .4s 13.6s both'><p class='ab' style='left:84px;top:860px;font-size:48px;font-weight:300;letter-spacing:.42em'>VAURE</p>
<p class='p ab' style='left:84px;top:950px'>Le cercle, 43 €. studio-vaure.com</p></div>""", 15.5)

# ================= STORIES =================
page('story1_coffret', *V, f"""<div class='c nuit'>{traits(3,84,280)}
<h1 class='s ab' style='left:80px;top:380px;font-size:180px'>Le coffret,<br><em>49 €.</em></h1>
{lampe(540, 1150, 600, COF, 900, 618)}</div>""")
page('story1_coffret_anime', *V, f"""<div class='c nuit'>{traits(3,84,280,[.2,.3,.4])}
<h1 class='s ab a' data-r style='left:80px;top:380px;font-size:180px;animation:rev 1.1s 1.4s both'>Le coffret,<br><em>49 €.</em></h1>
{lampe(540, 1150, 600, COF, 900, 618, anim='.3')}</div>""", 6)
page('story2_quiz', *V, f"""<div class='c jour'>{traits(3,84,280)}
<p class='l ab' style='left:84px;top:400px'>Question</p>
<h1 class='s ab' style='left:76px;top:470px;width:930px;font-size:160px'>Une séance de Pilates en studio coûte <em>combien&nbsp;?</em></h1></div>""")
page('story3_reponse', *V, f"""<div class='c jour'>{traits(3,84,280)}
<p class='l ab' style='left:84px;top:400px'>Réponse</p>
<h1 class='s ab' style='left:70px;top:470px;font-size:300px'>25 à<br><em>35 €.</em></h1>
<p class='p ab' style='left:84px;top:1110px;width:880px'>À chaque cours. Le coffret VAURE : 49 €, une seule fois.</p></div>""")
page('story4_sondage', *V, f"""<div class='c nuit'>{traits(3,84,280)}
<h1 class='s ab' style='left:76px;top:420px;width:930px;font-size:170px'>Votre séance, <em>le matin ou le soir&nbsp;?</em></h1>
{lampe(540, 1420, 330, 'vaure-tapis-ballon.webp', 300, 292, rai=False)}</div>""")
page('story5_tapis', *V, f"""<div class='c nuit'>{traits(3,84,280)}
<h1 class='s ab' style='left:80px;top:380px;font-size:170px'>Le tapis<br><em>épais.</em></h1>
<p class='p ab' style='left:84px;top:760px'>6 ou 8 mm, quatre coloris. Dès 57 €.</p>
{lampe(540, 1230, 560, 'vaure-piece-tapisepais-brume.webp', 820, 820, rot=-4)}</div>""")
page('story6_composer', *V, f"""<div class='c nuit'>{traits(3,84,280)}
<h1 class='s ab' style='left:76px;top:380px;width:930px;font-size:170px'>Composez<br><em>votre coffret.</em></h1>
<p class='p ab' style='left:84px;top:760px;width:880px'>La couleur d'abord, puis les pièces. Sur studio-vaure.com</p>
<div class='lampe' style='left:20px;top:960px;width:1040px;height:720px'></div>
<img class='ob' src='{A}vaure-piece-anneau-5lb-grisvert.webp' style='left:170px;top:1000px;width:380px;height:380px;transform:rotate(-10deg)' alt=''>
<img class='ob' src='{A}vaure-detoure-poids-1kg-grisvert.webp' style='left:560px;top:1080px;width:340px;height:210px;transform:rotate(12deg)' alt=''>
<img class='ob' src='{A}vaure-piece-brique-detouree.webp' style='left:200px;top:1350px;width:330px;height:250px' alt=''>
<img class='ob' src='{A}vaure-photo-piece-bandes.webp' style='left:540px;top:1290px;width:360px;height:360px' alt=''></div>""")

# Couvertures des stories à la une + photo de profil
for mot, f, ow, oh in [('Coffret', COF, 520, 357), ('Charges', 'vaure-piece-anneau-5lb-grisvert.webp', 420, 420), ('Sol', 'vaure-piece-tapisepais-brume.webp', 480, 480), ('Gestes', 'vaure-photo-piece-cercle.webp', 440, 440), ('Questions', None, 0, 0)]:
    corps = f"<div class='c nuit'>"
    if f:
        corps += lampe(540, 960, 420, f, ow, oh, rai=False)
    else:
        corps += f"<div class='lampe' style='left:120px;top:700px;width:840px;height:520px'></div><div class='traits' style='left:470px;top:925px;color:#0F2E36;transform:scale(2.4)'><i class='on'></i><i class='on'></i><i class='on'></i></div>"
    page('une_' + mot.lower(), *V, corps + "</div>")
page('profil', 1080, 1080, f"""<div class='c nuit'><div class='lampe' style='left:90px;top:240px;width:900px;height:600px'></div>
<div class='traits' style='left:468px;top:470px;color:#0F2E36;transform:scale(2.6);transform-origin:center'><i class='on'></i><i class='on'></i><i class='on'></i></div></div>""")

json.dump(L, open(os.path.join(D, 'liste.json'), 'w'), indent=0)
print(len(L), 'visuels')
