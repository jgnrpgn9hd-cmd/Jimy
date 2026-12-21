# Publications VAURE, DA « photo plein cadre » : photo du soir, grand titre Instrument Serif, trois traits, pied VAURE + série.
import os, json, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('g', os.path.join(D, 'gen_insta.py')); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
A = g.A; P = (1080, 1350)
EXTRA = """
.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.fonce{position:absolute;inset:0;background:linear-gradient(to top,rgba(8,24,29,.92) 0%,rgba(8,24,29,.62) 34%,rgba(8,24,29,.12) 62%,rgba(8,24,29,.28) 100%)}
.fonce2{position:absolute;inset:0;background:rgba(8,24,29,.55)}
.t{position:absolute;left:80px;right:80px;color:#F3F5F4}
.t h1{font-family:'Instrument Serif',serif;font-weight:400;line-height:.94;letter-spacing:-.015em}
.t h1 em{font-style:italic}
.t p{font-size:40px;font-weight:300;line-height:1.3;color:#DCE6E7;margin-top:28px;max-width:860px}
.t .l{font-size:34px;opacity:.85;margin-bottom:22px}
.clair .t,.clair .pied,.clair .traits,.clair .pill{color:#0F2E36!important}
.clair .t p{color:#174E5C}
.pill{position:absolute;right:80px;top:80px;border:2px solid currentColor;border-radius:999px;padding:12px 32px 14px;font-size:38px;line-height:1;color:#F3F5F4}
"""
LOGO = '''<svg viewBox="-2 0 417.2 100" style="position:absolute;left:80px;top:80px;width:230px;height:auto" aria-label="VAURE"><g fill="currentColor"><path d="M0.07 0.00 L9.53 0.00 L41.73 100.00 L32.27 100.00 Z"/><path d="M64.47 0.00 L73.93 0.00 L41.73 100.00 L32.27 100.00 Z"/><path d="M120.67 0.00 L130.13 0.00 L97.93 100.00 L88.47 100.00 Z"/><path d="M120.67 0.00 L130.13 0.00 L162.33 100.00 L152.87 100.00 Z"/><path d="M116.79 59.50 L134.01 59.50 L134.01 68.50 L116.79 68.50 Z"/><path d="M189.60 0.00 L198.60 0.00 L198.60 70.00 L189.60 70.00 Z"/><path d="M240.60 0.00 L249.60 0.00 L249.60 70.00 L240.60 70.00 Z"/><path d="M194.10 70.00 A25.50 25.50 0 0 0 245.10 70.00" fill="none" stroke-width="9" stroke="currentColor"/><path d="M281.60 0.00 L290.60 0.00 L290.60 100.00 L281.60 100.00 Z"/><path d="M286.10 4.50 H310.35 A24.75 24.75 0 0 1 310.35 54.00 H286.10" fill="none" stroke-width="9" stroke="currentColor"/><path d="M304.30 54.00 L314.58 54.00 L340.06 100.00 L329.77 100.00 Z"/><g fill="ECOL"><path d="M357.20 0.00 L413.20 0.00 L413.20 9.00 L357.20 9.00 Z"/><path d="M357.20 45.50 L396.40 45.50 L396.40 54.50 L357.20 54.50 Z"/><path d="M357.20 91.00 L413.20 91.00 L413.20 100.00 L357.20 100.00 Z"/></g></g></svg>'''
L = []
def pub(nom, photo, titre, sous='', label='', serie='', n=3, pos='50% 50%', taille=170, haut=None, pill='', voile='fonce'):
    css = g.CSS.replace('WPX', '1080px').replace('HPX', '1350px') + EXTRA
    place = f"top:{haut}px" if haut is not None else "bottom:170px"
    corps = f"""<div class='c {voile}'><img class='ph' src='{A}{photo}' style='object-position:{pos}' alt=''><div class='{voile}'></div>
<div class='traits-w' style='color:{"#0F2E36" if voile=="clair" else "#F3F5F4"}'>{LOGO.replace('ECOL', '#174E5C' if voile=='clair' else '#BFDCDF')}</div>{f"<span class='pill'>{pill}</span>" if pill else ''}
<div class='t' style='{place}'>{f"<p class='l'>{label}</p>" if label else ''}<h1 style='font-size:{taille}px'>{titre}</h1>{f'<p>{sous}</p>' if sous else ''}</div>
<div class='pied' style='bottom:72px;color:{"#0F2E36" if voile=="clair" else "#F3F5F4"}'><span style='opacity:.85'>studio-vaure.com</span><span>{serie}</span></div></div>"""
    open(os.path.join(D, 'html', nom + '.html'), 'w').write(f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><style>{css}</style></head><body>{corps}</body></html>")
    L.append((nom, 1080, 1350, 0))

def prod(nom, f, mot, titre, sous, pill, fond='#BFDCDF', ow=900, oh=900, ox=90, oy=250, rot=0, taille_mot=420, mot_y=330, serie='', sombre=False):
    """Pièce géante au premier plan, un mot géant derrière : effet de profondeur."""
    css = g.CSS.replace('WPX', '1080px').replace('HPX', '1350px') + EXTRA
    ink, ecol, cls = ('#F3F5F4', '#BFDCDF', '') if sombre else ('#0F2E36', '#174E5C', 'clair')
    corps = f"""<div class='c {cls}' style='background:{fond}'>
<div style='position:absolute;left:0;right:0;top:{mot_y}px;text-align:center;font-family:Instrument Serif,serif;font-style:italic;font-size:{taille_mot}px;line-height:.8;color:#0F2E36;letter-spacing:-.03em;white-space:nowrap;color:{ink}'>{mot}</div>
<img src='{A}{f}' style='position:absolute;left:{ox}px;top:{oy}px;width:{ow}px;height:{oh}px;object-fit:contain;transform:rotate({rot}deg);filter:drop-shadow(0 50px 40px rgba(15,46,54,.35)) drop-shadow(0 12px 12px rgba(15,46,54,.25))' alt=''>
<div class='traits-w' style='color:{ink}'>{LOGO.replace('ECOL', ecol)}</div><span class='pill' style='color:{ink}'>{pill}</span>
<div class='t' style='bottom:170px'><h1 style='font-size:110px'>{titre}</h1><p>{sous}</p></div>
<div class='pied' style='bottom:72px;color:{ink}'><span style='opacity:.85'>studio-vaure.com</span><span>{serie}</span></div></div>"""
    open(os.path.join(D, 'html', nom + '.html'), 'w').write(f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><style>{css}</style></head><body>{corps}</body></html>")
    L.append((nom, 1080, 1350, 0))

# 1. Le coffret (carrousel)
pub('p1_coffret_1', 'vaure-photo-salon-soir.webp', "Vous payez<br>encore <em>à chaque<br>cours&nbsp;?</em>", "Le coffret : 49 €, une fois. Il reste chez vous.", serie='Le coffret', n=1, taille=170)
pub('p1_coffret_2', 'vaure-piece-coffret-cafe.webp', "Dans <em>la boîte.</em>", "L'anneau, le petit ballon, les 3 bandes, une sangle, des chaussettes et 5 fiches de postures.", serie='Le coffret', n=2, pos='50% 100%;object-fit:contain;background:#DAE3E7;padding-top:380px', haut=220, pill='49 €', voile='clair', taille=150)
pub('p1_coffret_3', 'vaure-photo-studio-reformers.webp', "Amorti dès<br>la <em>2<sup style='font-size:.45em'>e</sup> séance.</em>", "Deux cours en studio : 50 à 70 €. Le coffret : 49&nbsp;€, une fois.", serie='Le calcul', n=3, taille=160)
# 2. Le calcul : une séance
pub('p2_seance', 'vaure-photo-studio-coach.webp', "35 €.<br><em>Pour un seul cours.</em>", "En studio, une séance coûte 25 à 35 €. Le coffret VAURE : 49 €, une fois.", serie='Le calcul', taille=180, pos='50% 30%')
# 3. Après la fermeture : 22 h
pub('p3_soir', 'vaure-photo-cambre-nuit.webp', "22 h.<br><em>En pyjama.</em>", "La séance commence quand vous déroulez le tapis.", serie='Après la fermeture', taille=200, pos='50% 40%')
# 4. Trois gestes avec le cercle (carrousel)
pub('p4_cercle_1', 'vaure-photo-cercle-mains.webp', "Trois gestes.<br><em>Ce soir.</em>", "Avec un cercle, chez vous. Enregistrez pour ne pas oublier.", serie='Trois gestes', n=0, taille=160)
EX = g.EX
for i, (t1, t2, d, nb) in enumerate(EX):
    photo, pos = [('vaure-photo-repos-sol.webp', '50% 50%'), ('vaure-photo-pont-salon.webp', '30% 60%'), ('vaure-photo-contrejour-genou.webp', '40% 40%')][i]
    pub(f'p4_cercle_{i+2}', photo, f"{t1}<br><em>{t2}</em>", f"{d} {nb}.", serie='Trois gestes', n=i+1, taille=150, pos=pos)
# 5. Le calcul : sur un an
pub('p5_an', 'vaure-photo-cours-collectif-nb.webp', "<em>3 640 €</em><br>par an.", "Deux cours par semaine en studio, à 35 €. À 25 €, c'est encore 2 600 €. Le coffret : 49&nbsp;€.", label='Le prix d\'une année de Pilates', serie='Le calcul', taille=220)
# 6. Les charges (carrousel)
pub('p6_charges_1', 'vaure-photo-dos-etire.webp', "Le Pilates,<br>en <em>plus lourd.</em>", "L'anneau, les poids, les bracelets lestés, la barre ondulée. De 48 à 187 €.", serie='Les charges', n=0, taille=190)
prod('p6_charges_2', 'vaure-opaque-anneau-5lb-grisvert.webp', 'Serrez.', "L'<em>anneau</em>", "5, 8, 10 ou 15 lb. Noir, gris-vert ou beige.", 'Dès 73 €', fond='#174E5C', ow=820, oh=820, ox=130, oy=170, rot=-12, serie='Les charges', sombre=True)
pub('p6_charges_3', 'vaure-photo-bracelets-poignets.webp', "Les bracelets<br><em>lestés</em>", "La paire, 450 g chacun. Aux poignets ou aux chevilles.", serie='Les charges', n=2, pill='51 €', taille=160, pos='50% 30%')
prod('p6_charges_4', 'vaure-detoure-poids-1kg-beige.webp', '1 kg.', "Les <em>poids</em>", "La paire, de 1 à 2,5 kg. Commencez par 1 kg.", 'Dès 48 €', fond='#E3EAEB', ow=880, oh=540, ox=110, oy=400, rot=-14, taille_mot=500, mot_y=190, serie='Les charges')
prod('p6_charges_5', 'vaure-opaque-barre-15kg-grisvert.webp', 'Ondulée.', "La <em>barre</em>", "15 ou 25 kg. Plusieurs prises pour les mains.", 'Dès 124 €', fond='#0F2E36', ow=1240, oh=300, ox=-80, oy=430, rot=-14, taille_mot=330, mot_y=330, serie='Les charges', sombre=True)
# 7. Le kit marron
pub('p7_kitmarron', 'vaure-photo-tapis-soleil.webp', "Tout est marron.<br><em>Exprès.</em>", "Sept pièces assorties : tapis, anneau, ballon, brique, 3 bandes, poids de cheville et haltères.", serie='Le kit marron', pill='130 €', taille=150)
# 8. Après la fermeture : le tapis
pub('p8_tapis', 'vaure-photo-tapis-roule-brun.webp', "Il vous faut<br><em>183 × 61 cm.</em>", "La place d'un tapis. Pas de créneau à réserver, pas de trajet.", serie='Après la fermeture', taille=170, pos='50% 40%')
# 9. Le sol (carrousel)
pub('p9_sol_1', 'vaure-photo-tapis-deroule.webp', "8 mm<br><em>sous vos genoux.</em>", "Le tapis épais, en 6 ou 8 mm. Et le rouleau pour le dos.", serie='Le sol', n=1, taille=200, pos='50% 40%')
prod('p9_sol_2', 'vaure-opaque-tapisepais-brume.webp', '8 mm.', "Le tapis <em>épais</em>", "183 × 61 cm, en 6 ou 8 mm. Quatre coloris.", 'Dès 57 €', fond='#0F2E36', ow=860, oh=780, ox=140, oy=330, rot=-8, taille_mot=470, mot_y=180, serie='Le sol', sombre=True)
pub('p9_sol_3', 'vaure-photo-rouleau-dos.webp', "Le <em>rouleau</em>", "30 × 10 cm, en mousse. Sous le dos, les mollets ou les mains.", serie='Le sol', n=3, pill='42 €', taille=170, pos='50% 60%')
# photo de profil : le logo sur la nuit
open(os.path.join(D,'html','profil.html'),'w').write("<!doctype html><html><head><meta charset='utf-8'><style>html,body{margin:0;width:1080px;height:1080px;background:#0F2E36;color:#F3F5F4}</style></head><body>"+LOGO.replace('ECOL','#BFDCDF').replace('position:absolute;left:80px;top:80px;width:230px','position:absolute;left:190px;top:448px;width:700px')+"</body></html>")
L.append(('profil',1080,1080,0))
json.dump(L, open(os.path.join(D, 'liste_pubs.json'), 'w'))
print(len(L))
