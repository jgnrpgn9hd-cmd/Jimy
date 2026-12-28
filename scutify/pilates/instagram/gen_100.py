# 100 contenus VAURE : 64 publications 4:5, 26 stories 9:16, 10 reels (montés depuis des images 9:16).
# Que des faits du site (prix, dimensions, exercices). Rendu : node rendu_100.js, puis python3 reels_100.py
import os, re, json
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, 'gen_pubs.py')).read()
ns = {'__file__': os.path.join(D, 'gen_pubs.py')}
exec(src[:src.index('# 1. Le coffret')], ns)
exec(re.search(r'VCSS = """.*?"""', src, re.S).group(0), ns)
g, A, EXTRA, LOGO, pub, prod, VCSS = ns['g'], ns['A'], ns['EXTRA'], ns['LOGO'], ns['pub'], ns['prod'], ns['VCSS']
L = ns['L']
os.makedirs(os.path.join(D, 'html'), exist_ok=True)
NUIT, PETROLE, CIEL, BRUME, BLANC = '#0F2E36', '#174E5C', '#BFDCDF', '#E3EAEB', '#F3F5F4'
SOMBRES = {NUIT, PETROLE}

def page(nom, w, h, corps):
    css = g.CSS.replace('WPX', f'{w}px').replace('HPX', f'{h}px') + EXTRA + VCSS + """
.lab{position:absolute;left:80px;font-size:34px;font-weight:400;letter-spacing:.08em;text-transform:uppercase;opacity:.8}
.fx h1{font-family:'Instrument Serif',serif;font-weight:400;line-height:.95;letter-spacing:-.015em}.fx h1 em{font-style:italic}
.fx p{font-weight:300;line-height:1.32}"""
    open(os.path.join(D, 'html', nom + '.html'), 'w').write(f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><style>{css}</style></head><body>{corps}</body></html>")
    L.append((nom, w, h, 0))

def cadre(fond, top_logo=80, pill='', serie='', h=1350):
    ink = BLANC if fond in SOMBRES else NUIT
    e = CIEL if fond in SOMBRES else PETROLE
    pied = '' if h > 1350 else f"<div class='pied' style='bottom:72px;color:{ink}'><span style='opacity:.85'>studio-vaure.com</span><span>{serie}</span></div>"
    pl = f"<span class='pill' style='color:{ink};top:{top_logo}px'>{pill}</span>" if pill else ''
    return ink, f"<div style='color:{ink}'>{LOGO.replace('ECOL', e).replace('top:80px', f'top:{top_logo}px')}</div>{pl}{pied}"

def it(t):  # premier mot droit, le reste en italique
    a, _, b = t.partition(' ')
    return f"{a} <em>{b}</em>" if b else f"<em>{a}</em>"

# ---------- Produits (faits du site) ----------
P = {
 'cercle': ("le cercle", 'vaure-opaque-cercle.webp', '43 €', BRUME, 'Le cercle'),
 'bandes': ("les bandes", 'vaure-opaque-bandes.webp', '38 €', CIEL, 'Les bandes'),
 'brique': ("la brique", 'vaure-opaque-brique.webp', '35 €', PETROLE, 'La brique'),
 'ballon': ("le ballon", 'vaure-opaque-ballon.webp', '33 €', NUIT, 'Le petit ballon'),
 'anneau': ("l'anneau", 'vaure-opaque-anneau-5lb-beige.webp', 'Dès 73 €', PETROLE, "L'anneau"),
 'poids': ("les poids", 'vaure-opaque-poids-1kg-noir.webp', 'Dès 48 €', BRUME, 'Les poids'),
 'bracelets': ("les bracelets", 'vaure-opaque-bracelets-thelait.webp', '51 €', CIEL, 'Les bracelets lestés'),
 'barre': ("la barre", 'vaure-opaque-barre-25kg-noir.webp', 'Dès 124 €', BRUME, 'La barre ondulée'),
 'tapis': ("le tapis", 'vaure-opaque-tapis-menthe.webp', '89 €', NUIT, 'Le tapis'),
 'tapisepais': ("le tapis épais", 'vaure-opaque-tapisepais-marine.webp', '57 €', BRUME, 'Le tapis épais'),
 'rouleau': ("le rouleau", 'vaure-opaque-rouleau-marron.webp', '42 €', NUIT, 'Le rouleau'),
 'kitmarron': ("le kit marron", 'vaure-opaque-kitmarron-marron.webp', '130 €', BRUME, 'Le kit marron'),
 'coffret': ("le coffret", 'vaure-opaque-coffret-cafe.webp', '49 €', CIEL, 'Le coffret'),
}
gs = open(os.path.join(D, '..', 'maquette_accueil', 'gen.py')).read()
EXOS = {}
for h in P:
    m = re.search(r"\n '" + h + r"': dict\(.*?ex=\[(.*?)\]\)", gs, re.S)
    EXOS[h] = re.findall(r'\("([^"]+)","([^"]+)"\)', m.group(1))

CLAIRS = {'cercle', 'poids', 'barre', 'tapisepais', 'kitmarron', 'bandes'}
def fiche(nom, h, k, vertical=False):
    art, img, prix, fond, nomp = P[h]
    fond = ([BRUME, CIEL, BLANC] if h in CLAIRS else [PETROLE, NUIT, CIEL])[k]
    titre, txt = EXOS[h][k]
    txt = txt.replace('Même position, cercle entre les genoux.', 'Sur le dos, genoux pliés, le cercle entre les genoux.')
    H = 1920 if vertical else 1350
    tl = 260 if vertical else 80
    ink, deco = cadre(fond, tl, prix, 'Les gestes', H)
    y0, hh = (400, 720) if vertical else (150, 560)
    y_lab = 1150 if vertical else 730
    x, w, r, dy = [(90, 900, -6, 0), (300, 860, 10, 60), (-260, 1000, -16, 0)][k]
    y0, hh = y0 + dy, hh - dy
    corps = f"""<div class='c fx' style='background:{fond};color:{ink}'>
<img src='{A}{img}' style='position:absolute;left:{x}px;top:{y0}px;width:{w}px;height:{hh}px;object-fit:contain;transform:rotate({r}deg);filter:drop-shadow(0 40px 34px rgba(8,24,29,.35))' alt=''>
<p class='lab' style='top:{y_lab}px'>Avec {art}, geste {k+1}</p>
<h1 style='position:absolute;left:80px;right:80px;top:{y_lab+70}px;font-size:{120 if vertical else 104}px'>{it(titre)}</h1>
<p style='position:absolute;left:80px;right:80px;top:{y_lab+(330 if vertical else 300)}px;font-size:{44 if vertical else 37}px;opacity:.9'>{txt}</p>
{deco}</div>"""
    page(nom, 1080, H, corps)

def coloris(nom, titre, imgs, noms, sous, prix, fond=BRUME, iw=300, ih=300):
    ink, deco = cadre(fond, 80, prix, 'Les coloris')
    n = len(imgs); larg = 920 // n
    iw = larg - 24; ih = 440
    items = ''.join(f"<div style='position:absolute;left:{80+i*larg}px;top:440px;width:{larg}px;text-align:center'><img src='{A}{f}' style='width:{iw}px;height:{ih}px;object-fit:contain;filter:drop-shadow(0 30px 24px rgba(8,24,29,.3))' alt=''><p style='font-size:38px;margin-top:26px'>{c}</p></div>" for i, (f, c) in enumerate(zip(imgs, noms)))
    corps = f"""<div class='c fx' style='background:{fond};color:{ink}'>{items}
<h1 style='position:absolute;left:80px;right:80px;top:210px;font-size:120px'>{titre}</h1>
<p style='position:absolute;left:80px;right:80px;bottom:170px;font-size:38px'>{sous}</p>{deco}</div>"""
    page(nom, 1080, 1350, corps)

def story(nom, photo, titre_h, sous_t='', pos='50% 50%', top=760, taille=150, stop=None, extra='', fond=NUIT):
    ph = f"<img class='ph' src='{A}{photo}' style='object-position:{pos}' alt=''><div class='fonce2'></div><div class='fonce'></div>" if photo else ''
    ink, deco = cadre(fond if not photo else NUIT, 260, '', '', 1920)
    corps = f"<div class='c' style='background:{fond}'>{ph}{extra}{deco}<div class='T' style='top:{top}px;font-size:{taille}px;color:{ink}'>{titre_h}</div>" + (f"<p class='S' style='top:{stop or (top + int(taille*2.1) + 40)}px;color:{ink};opacity:.88'>{sous_t}</p>" if sous_t else '') + "</div>"
    page(nom, 1080, 1920, corps)

def story_prod(nom, h, mot, sous_t):
    art, img, prix, fond, nomp = P[h]
    ink = BLANC if fond in SOMBRES else NUIT
    extra = (f"<div class='mot' style='top:560px;font-size:{380 if len(mot) < 7 else 300}px;color:{ink}'>{mot}</div>"
             f"<img src='{A}{img}' style='position:absolute;left:160px;top:900px;width:760px;height:560px;object-fit:contain;transform:rotate(-8deg);filter:drop-shadow(0 50px 40px rgba(0,0,0,.35))' alt=''>")
    story(nom, None, (it(nomp) if ' ' in nomp else f"<em>{nomp}</em>"), f"{sous_t} {prix}.", top=1540, taille=110, stop=1680, extra=extra, fond=fond)

# ============ PUBLICATIONS (64) ============
n = 0
def N():
    global n; n += 1; return f"c{n:03d}"

# A. 26 fiches gestes : deux gestes par pièce
for h in P:
    for k in (0, 1):
        fiche(N() + f'_geste_{h}_{k+1}', h, k)

# B. 6 coloris
coloris(N() + '_coloris_anneau', "Trois <em>coloris.</em>", ['vaure-opaque-anneau-5lb-grisvert.webp', 'vaure-opaque-anneau-5lb-beige.webp', 'vaure-opaque-anneau-5lb-noir.webp'], ['Gris-vert', 'Beige', 'Noir'], "L'anneau, de 5 à 15 lb. Dès 73 €.", 'Dès 73 €')
coloris(N() + '_coloris_poids', "La paire, <em>en trois tons.</em>", ['vaure-opaque-poids-1kg-grisvert.webp', 'vaure-opaque-poids-2kg-beige.webp', 'vaure-opaque-poids-1kg-noir.webp'], ['Gris-vert', 'Beige', 'Noir'], "Les poids, de 1 à 2,5 kg chacun. Dès 48 €.", 'Dès 48 €', fond=CIEL)
coloris(N() + '_coloris_bracelets', "Blanc ou <em>thé au lait.</em>", ['vaure-opaque-bracelets-blanc.webp', 'vaure-opaque-bracelets-thelait.webp'], ['Blanc', 'Thé au lait'], "Les bracelets lestés, 450 g chacun. La paire, 51 €.", '51 €', fond=PETROLE, iw=400, ih=400)
coloris(N() + '_coloris_rouleau', "Bleu, noir <em>ou taupe.</em>", ['vaure-opaque-rouleau-bleu.webp', 'vaure-opaque-rouleau-noir.webp', 'vaure-opaque-rouleau-marron.webp'], ['Bleu', 'Noir', 'Taupe'], "Le rouleau en mousse EVA, 30 × 10 cm. 42 €.", '42 €')
coloris(N() + '_coloris_tapis', "Trois tapis, <em>un format.</em>", ['vaure-opaque-tapis-beige.webp', 'vaure-opaque-tapis-blanc.webp', 'vaure-opaque-tapis-menthe.webp'], ['Beige', 'Blanc', 'Bleu menthe'], "Le tapis, 183 × 68 cm, 5 mm. 89 €.", '89 €', fond=NUIT)
coloris(N() + '_coloris_tapisepais', "Quatre <em>bleus et gris.</em>", ['vaure-opaque-tapisepais-brume.webp', 'vaure-opaque-tapisepais-marine.webp', 'vaure-opaque-tapisepais-gris.webp', 'vaure-opaque-tapisepais-noir.webp'], ['Brume', 'Profond', 'Gris', 'Noir'], "Le tapis épais, 183 × 61 cm, 6 ou 8 mm. 57 €.", '57 €', fond=CIEL, iw=220, ih=220)

# C. 9 pièces en très grand devant un mot
prod(N() + '_piece_anneau', 'vaure-opaque-anneau-5lb-noir.webp', 'Tenez.', "L'<em>anneau</em> noir", "À tenir à deux mains. 5, 8, 10 ou 15 lb.", 'Dès 73 €', fond=BRUME, ow=400, oh=360, ox=340, oy=545, rot=-10, taille_mot=430, mot_y=200, serie="L'anneau")
prod(N() + '_piece_poids', 'vaure-opaque-poids-2kg-beige.webp', 'Paire.', "Les <em>poids</em>", "Deux poids de même valeur, de 1 à 2,5 kg chacun.", 'Dès 48 €', fond=NUIT, ow=709, oh=360, ox=185, oy=545, rot=-12, taille_mot=440, mot_y=200, serie='Les poids', sombre=True)
prod(N() + '_piece_bracelets', 'vaure-opaque-bracelets-blanc.webp', '450 g.', "Les <em>bracelets</em>", "Aux poignets ou aux chevilles. Vos mains restent libres.", '51 €', fond=PETROLE, ow=608, oh=360, ox=236, oy=545, rot=-8, taille_mot=400, mot_y=200, serie='Les bracelets', sombre=True)
prod(N() + '_piece_barre', 'vaure-opaque-barre-25kg-noir.webp', '25 kg.', "La <em>barre</em> noire", "Ondulée, à tenir à deux mains. 15 ou 25 kg.", 'Dès 124 €', fond=CIEL, ow=1100, oh=240, ox=-10, oy=545, rot=-12, taille_mot=420, mot_y=220, serie='La barre')
prod(N() + '_piece_rouleau', 'vaure-opaque-rouleau-marron.webp', '30 cm.', "Le <em>rouleau</em>", "En mousse EVA, sous le dos, les mollets ou les mains.", '42 €', fond=NUIT, ow=309, oh=360, ox=385, oy=545, rot=-30, taille_mot=400, mot_y=200, serie='Le rouleau', sombre=True)
prod(N() + '_piece_tapis', 'vaure-opaque-tapis-menthe.webp', '5 mm.', "Le <em>tapis</em>", "183 × 68 cm. Beige, blanc ou bleu menthe.", '89 €', fond=BRUME, ow=818, oh=360, ox=131, oy=545, rot=-6, taille_mot=440, mot_y=200, serie='Le tapis')
prod(N() + '_piece_kitmarron', 'vaure-opaque-kitmarron-marron.webp', 'Sept.', "Le kit <em>marron</em>", "Sept accessoires, un seul coloris.", '130 €', fond=CIEL, ow=426, oh=360, ox=327, oy=545, rot=0, taille_mot=440, mot_y=200, serie='Le kit marron')
prod(N() + '_piece_cercle', 'vaure-opaque-cercle.webp', '38 cm.', "Le <em>cercle</em>", "Deux poignées, à serrer entre les mains, les genoux ou les chevilles.", '43 €', fond=PETROLE, ow=630, oh=360, ox=225, oy=545, rot=-8, taille_mot=400, mot_y=200, serie='Le cercle', sombre=True)
prod(N() + '_piece_ballon', 'vaure-opaque-ballon.webp', '25 cm.', "Le petit <em>ballon</em>", "Livré avec son tube de gonflage.", '33 €', fond=BRUME, ow=400, oh=360, ox=340, oy=545, rot=0, taille_mot=400, mot_y=200, serie='Le ballon')

# D. 23 photos plein cadre, une accroche
PH = [
 ('allongee-blanc', "Le sol du salon <em>suffit.</em>", "Un tapis de 183 × 61 cm, et la séance commence.", '50% 50%', 'Après la fermeture'),
 ('apaisement-tapis', "Respirez <em>d'abord.</em>", "Sur le dos, mains sur les côtes. Inspirez par le nez, expirez longuement. 1 minute.", '50% 50%', 'Les gestes'),
 ('assise-mur', "Personne ne vous <em>regarde.</em>", "Pas de miroir de studio. Votre rythme, votre salon.", '50% 40%', 'Après la fermeture'),
 ('ballon-chevilles', "450 g <em>à chaque cheville.</em>", "Les bracelets lestés, la paire : 51 €.", '50% 50%', 'Les bracelets'),
 ('bande-cheville', "Une bande. <em>Dix pas.</em>", "Pas chassés : bande autour des chevilles, genoux un peu pliés. 10 pas sur le côté, puis revenez.", '50% 50%', 'Les gestes'),
 ('bande-tapis-vert', "Légère, moyenne, <em>forte.</em>", "Trois bandes en tissu, trois résistances. 38 €.", '50% 50%', 'Les bandes'),
 ('contrejour-jambe', "Une jambe. <em>Douze fois.</em>", "Levée de jambe sur le côté, un bracelet à chaque cheville. 12 fois de chaque côté.", '50% 40%', 'Les gestes'),
 ('debardeur-studio', "25 à 35 €. <em>Chaque fois.</em>", "Le prix d'une séance en studio. Le coffret VAURE : 49 €, une fois.", '50% 30%', 'Le calcul'),
 ('dos-studio', "Votre dos, <em>ce soir.</em>", "Le rouleau en travers sous le haut du dos, mains derrière la tête. Respirez lentement, 1 minute.", '50% 50%', 'Les gestes'),
 ('etirement-brun', "Pas de trajet. <em>Pas de vestiaire.</em>", "La séance commence quand vous déroulez le tapis.", '50% 50%', 'Après la fermeture'),
 ('fente-tapis', "6 mm <em>ou 8 mm&nbsp;?</em>", "Le 8 mm est plus moelleux sous les genoux. Le 6 mm est plus stable debout.", '50% 50%', 'Le tapis épais'),
 ('gainage-lateral', "20 secondes. <em>Trois fois.</em>", "Gainage sur les genoux : avant-bras au sol, le corps droit des épaules aux genoux.", '50% 50%', 'Les gestes'),
 ('gainage-vert', "Le soir, <em>dix minutes.</em>", "Trois gestes, un tapis. Le reste peut attendre.", '50% 40%', 'Après la fermeture'),
 ('jambe-ombre', "Lentement. <em>Toujours.</em>", "En Pilates, on redescend en contrôlant chaque mouvement.", '50% 50%', 'Après la fermeture'),
 ('jambes-air', "Le cent, <em>avec le ballon.</em>", "Sur le dos, ballon entre les genoux, tête et épaules levées. Battez des bras : 5 fois 10.", '50% 50%', 'Les gestes'),
 ('poids-lumiere', "1 kg <em>suffit.</em>", "En Pilates, on reste léger. Passez à 1,5 kg quand le geste devient facile.", '50% 50%', 'Les poids'),
 ('reformer-detail', "Le reformer <em>reste au studio.</em>", "Chez vous : l'anneau, les bandes et le cercle, pour travailler en résistance.", '50% 50%', 'Le calcul'),
 ('silhouettes-gris', "Pas de cours <em>à réserver.</em>", "Pas de liste d'attente, pas d'horaire fixe.", '50% 50%', 'Après la fermeture'),
 ('tapis-ombre', "Déroulez. <em>C'est commencé.</em>", "Le tapis épais, 183 × 61 cm. 57 €.", '50% 50%', 'Le tapis épais'),
 ('tapis-roule-sac', "Il tient <em>sous le bras.</em>", "Un tapis roulé, et la séance part avec vous.", '50% 30%', 'Le tapis'),
 ('tapis-roules', "Roulé le matin. <em>Déroulé le soir.</em>", "183 cm de long, rangé derrière une porte.", '50% 50%', 'Le tapis'),
 ('accessoires-ensemble', "Cercle, ballon, <em>brique, bandes.</em>", "43 €, 33 €, 35 €, 38 €. Les bases du Pilates au sol.", '50% 50%', 'Les bases'),
 ('objets-marques', "Ce qui reste <em>au salon.</em>", "L'anneau, les poids, les bracelets, le tapis.", '50% 50%', 'Les pièces'),
]
for f, t, s, pos, serie in PH:
    clair = False
    pub(N() + '_photo_' + f.replace('-', '_'), f'vaure-photo-{f}.webp', t, s, serie=serie, pos=pos, taille=150, voile='clair' if clair else 'fonce', haut=180 if clair else None)
assert n == 64, n

# ============ STORIES (26) ============
SP = [
 ('quiz_brique', 'vaure-photo-allongee-blanc.webp', "Combien pèse <em>la brique&nbsp;?</em>", "Réponse dans la story suivante."),
 ('rep_brique', None, None, None),
 ('quiz_ballon', 'vaure-photo-jambes-air.webp', "Le petit ballon mesure <em>combien&nbsp;?</em>", "Réponse dans la story suivante."),
 ('rep_ballon', None, None, None),
 ('sondage_cercle', 'vaure-photo-cercle-mains.webp', "Plutôt anneau <em>ou cercle&nbsp;?</em>", ""),
 ('quiz_poids', 'vaure-photo-poids-lumiere.webp', "Vous commencez <em>avec quel poids&nbsp;?</em>", ""),
 ('rep_poids', None, None, None),
 ('sondage_mm', 'vaure-photo-fente-tapis.webp', "6 mm <em>ou 8 mm&nbsp;?</em>", "Le 8 mm, plus moelleux. Le 6 mm, plus stable debout."),
 ('sondage_ou', 'vaure-photo-etirement-brun.webp', "Le Pilates, <em>au studio ou chez vous&nbsp;?</em>", ""),
 ('curseur', 'vaure-photo-gainage-vert.webp', "Combien de séances <em>par semaine&nbsp;?</em>", ""),
 ('question', 'vaure-photo-assise-mur.webp', "Votre question <em>sur le Pilates à la maison.</em>", "On répond en story."),
 ('quiz_studio', 'vaure-photo-debardeur-studio.webp', "Une séance en studio, <em>c'est combien&nbsp;?</em>", ""),
 ('teaser', 'vaure-photo-tapis-ombre.webp', "Ce soir : <em>trois gestes.</em>", "Le reel arrive à 20 h."),
]
for nom, ph, t, s in SP:
    nm = N() + '_story_' + nom
    if nom == 'rep_brique':
        story_prod(nm, 'brique', '180 g.', "22,8 × 15,2 × 7,2 cm.")
    elif nom == 'rep_ballon':
        story_prod(nm, 'ballon', '25 cm.', "Avec son tube de gonflage.")
    elif nom == 'rep_poids':
        story(nm, 'vaure-photo-poids-lumiere.webp', "1 kg. <em>Puis 1,5 kg.</em>", "En Pilates, on reste léger. Les poids, la paire : dès 48 €.", top=820, taille=160)
    else:
        story(nm, ph, t, s, top=760, taille=140)
for h, mot, s in [('anneau', '5 lb.', "Quatre niveaux, de 5 à 15 lb."), ('barre', '15 kg.', "Ondulée, 15 ou 25 kg."), ('bracelets', '450 g.', "La paire, aux poignets ou aux chevilles."),
                  ('tapis', '68 cm.', "183 × 68 cm, 5 mm."), ('tapisepais', '8 mm.', "183 × 61 cm, 6 ou 8 mm."), ('rouleau', 'EVA.', "30 × 10 cm, en mousse."),
                  ('cercle', '38 cm.', "Deux poignées."), ('bandes', 'Trois.', "Légère, moyenne, forte."), ('kitmarron', 'Sept.', "Sept accessoires, tout en marron."),
                  ('coffret', '49 €.', "L'anneau, le ballon, les bandes, la sangle, les chaussettes, 5 fiches."), ('poids', 'Paire.', "De 1 à 2,5 kg chacun."),
                  ('brique', 'Appui.', "Sous le bassin, la tête ou les mains."), ('ballon', 'Rond.', "25 cm, glissé sous le dos.")]:
    story_prod(N() + '_story_' + h, h, mot, s)
assert n == 90, n

# ============ IMAGES DES REELS (10 × 4 images 9:16) ============
REELS = [('anneau', 'vaure-photo-objets-marques.webp'), ('poids', 'vaure-photo-poids-lumiere.webp'), ('bracelets', 'vaure-photo-ballon-chevilles.webp'),
         ('barre', 'vaure-photo-silhouettes-gris.webp'), ('bandes', 'vaure-photo-bande-cheville.webp'), ('brique', 'vaure-photo-allongee-blanc.webp'),
         ('ballon', 'vaure-photo-jambes-air.webp'), ('rouleau', 'vaure-photo-dos-studio.webp'), ('tapisepais', 'vaure-photo-gainage-lateral.webp'), ('coffret', 'vaure-photo-apaisement-tapis.webp')]
for i, (h, ph) in enumerate(REELS):
    nm = f"c{91+i:03d}_reel_{h}"
    story(nm + '_0', ph, f"Trois gestes <em>avec {P[h][0]}.</em>", "Enregistrez, faites-les ce soir.", top=820, taille=150)
    for k in range(3):
        fiche(f"{nm}_{k+1}", h, k, vertical=True)
json.dump(L, open(os.path.join(D, 'liste_100.json'), 'w'))
json.dump({'P': {k: list(v) for k, v in P.items()}, 'EXOS': EXOS, 'REELS': REELS}, open(os.path.join(D, 'donnees_100.json'), 'w'), ensure_ascii=False)
print(len(L), 'images')
