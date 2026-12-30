# Retour d'Énora (29.12.2026) : parcours plus simple, moins d'animations, achat visible, plus d'humain,
# réassurance, informations commerciales harmonisées. Lancé à la fin de gen.py ; sans effet s'il a déjà tourné.
import re, pathlib
D = pathlib.Path(__file__).resolve().parent
A = '../shopify/assets/'

CSS = '''<style id="ux">
/* moins d'animations : contenus visibles tout de suite, ouvertures de pages sans défilement imposé */
.rv,.rv *{opacity:1!important;transform:none!important}
.pgo{height:auto!important}.pgo-k{position:relative!important;height:46vh!important;min-height:320px!important}.pgo-cue{display:none!important}
.cx-o{height:auto!important}.cx-ok{position:relative!important;height:46vh!important}.cx-f{display:none!important}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
/* fiche produit : titre plus court, achat bien visible */
html body .in h1{font-size:clamp(34px,3.6vw,52px)!important;line-height:1.02!important;margin-bottom:10px!important}
html body .in .px{font-size:clamp(24px,2.2vw,30px)!important;margin:6px 0 18px!important}
html body .ach{display:flex!important;gap:10px!important;margin:8px 0 14px!important}
html body .ach .btn{flex:1!important;min-height:58px!important;font-size:16px!important;letter-spacing:.02em!important}
html body .pp-ras{margin-bottom:26px!important}
.ux-eco{font-size:15px;color:#174E5C;margin:-8px 0 16px}
/* bandeau de réassurance */
.ux-ras{display:grid;grid-template-columns:repeat(4,1fr);gap:0;background:#E3EAEB;color:#0F2E36;margin:0}
.ux-ras div{padding:22px 18px;text-align:center;font-size:15px;line-height:1.35;border-right:1px solid rgba(15,46,54,.12)}
.ux-ras div:last-child{border-right:0}.ux-ras b{display:block;font-family:var(--serif);font-weight:400;font-size:22px;margin-bottom:2px}
@media (max-width:900px){.ux-ras{grid-template-columns:1fr 1fr}.ux-ras div{padding:16px 12px;font-size:13px}.ux-ras div:nth-child(2){border-right:0}.ux-ras div:nth-child(-n+2){border-bottom:1px solid rgba(15,46,54,.12)}.ux-ras b{font-size:19px}}
/* accueil */
.ux-h{position:relative;min-height:88vh;min-height:88svh;display:flex;align-items:flex-end;color:#F3F5F4;background:#0F2E36;overflow:hidden}
.ux-h img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 35%}
.ux-h:after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(8,24,29,.88),rgba(8,24,29,.35) 55%,rgba(8,24,29,.2))}
.ux-hi{position:relative;z-index:1;width:100%;max-width:1240px;margin:0 auto;padding:0 40px 72px}
.ux-h h1{font-family:var(--serif);font-weight:400;font-size:clamp(52px,7vw,112px);line-height:.95;letter-spacing:-.02em;margin:0 0 18px}
.ux-h h1 em,.ux h2 em{font-style:italic}
.ux-h p{font-size:clamp(17px,1.5vw,20px);font-weight:300;max-width:30em;margin:0 0 28px;color:#DCE6E7}
.ux-bt{display:flex;flex-wrap:wrap;gap:12px}
.ux-b{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:0 30px;border-radius:999px;font-size:16px;text-decoration:none;background:#F3F5F4;color:#0F2E36}
.ux-b.s{background:transparent;color:inherit;border:1px solid currentColor}
.ux-b.n{background:#0F2E36;color:#F3F5F4}
.ux{max-width:1240px;margin:0 auto;padding:88px 40px;color:#0F2E36}
.ux h2{font-family:var(--serif);font-weight:400;font-size:clamp(38px,4.4vw,64px);line-height:1;letter-spacing:-.015em;margin:0 0 14px}
.ux .ux-s{font-size:17px;font-weight:300;color:#174E5C;margin:0 0 36px;max-width:36em}
.ux-g{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.ux-c{display:flex;flex-direction:column;text-decoration:none;color:#0F2E36}
.ux-c .im{aspect-ratio:1;background:#E3EAEB;border-radius:18px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.ux-c .im img{width:78%;height:78%;object-fit:contain}
.ux-c b{font-weight:400;font-size:18px;margin-top:14px}.ux-c span{font-size:16px;color:#174E5C;margin:2px 0 12px}
.ux-c i{font-style:normal;align-self:flex-start;font-size:14px;padding:10px 18px;border-radius:999px;background:#0F2E36;color:#F3F5F4}
.ux-n{background:#0F2E36;color:#F3F5F4}.ux-n .ux{color:#F3F5F4}.ux-n .ux-s{color:#BFDCDF}
.ux-k{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-top:1px solid rgba(243,245,244,.18)}
.ux-k div{padding:28px 24px 8px 0}.ux-k strong{display:block;font-family:var(--serif);font-weight:400;font-size:clamp(44px,5vw,72px);line-height:1}.ux-k span{font-size:15px;color:#BFDCDF}
.ux-l{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.ux-l img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:22px}
.ux-l blockquote{font-family:var(--serif);font-size:clamp(28px,3vw,42px);line-height:1.12;margin:0 0 20px}
.ux-l cite{font-style:normal;font-size:15px;color:#174E5C;display:block;margin-bottom:28px}
.ux-cat{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.ux-cat a{position:relative;aspect-ratio:3/4;border-radius:18px;overflow:hidden;color:#F3F5F4;text-decoration:none;display:flex;align-items:flex-end;padding:20px;background:#174E5C}
.ux-cat img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ux-cat a:after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(8,24,29,.8),rgba(8,24,29,0) 60%)}
.ux-cat b{position:relative;z-index:1;font-family:var(--serif);font-weight:400;font-size:28px;line-height:1}.ux-cat small{display:block;font-family:var(--sans);font-size:14px;margin-top:6px;opacity:.85}
.ux-q details{border-top:1px solid rgba(15,46,54,.14)}.ux-q details:last-child{border-bottom:1px solid rgba(15,46,54,.14)}
.ux-q summary{cursor:pointer;list-style:none;padding:22px 0;font-size:18px;display:flex;justify-content:space-between;gap:16px}.ux-q summary::-webkit-details-marker{display:none}
.ux-q summary:after{content:"+";font-size:22px;font-weight:300}.ux-q details[open] summary:after{content:"−"}
.ux-q p{margin:-6px 0 22px;color:#174E5C;line-height:1.6;max-width:40em}
@media (max-width:900px){.ux{padding:60px 20px}.ux-hi{padding:0 20px 48px}.ux-g,.ux-cat{grid-template-columns:1fr 1fr;gap:12px}.ux-l{grid-template-columns:1fr;gap:28px}.ux-k{grid-template-columns:1fr}.ux-k div{padding:20px 0 4px;border-bottom:1px solid rgba(243,245,244,.12)}.ux-b{flex:1 1 100%}.ux-cat b{font-size:22px}}
html:not(#u1):not(#u2):not(#u3) body section.ux-n{background:#0F2E36!important}
html:not(#u1):not(#u2):not(#u3) body .ux-n .ux,html:not(#u1):not(#u2):not(#u3) body .ux-n h2,html:not(#u1):not(#u2):not(#u3) body .ux-k strong{color:#F3F5F4!important}
html:not(#u1):not(#u2):not(#u3) body .ux-h h1{color:#F3F5F4!important}html:not(#u1):not(#u2):not(#u3) body .ux-h h1 em,html:not(#u1):not(#u2):not(#u3) body .ux-n h2 em{color:#BFDCDF!important}
html:not(#u1):not(#u2):not(#u3) body .ux h2{color:#0F2E36}html:not(#u1):not(#u2):not(#u3) body .ux h2 em{color:#174E5C!important}
html:not(#u1):not(#u2):not(#u3) body .ux-b,html:not(#u1):not(#u2):not(#u3) body .ux-c i{border-radius:999px!important}
html:not(#u1):not(#u2):not(#u3) body .fin .fw{opacity:1!important}html:not(#u1):not(#u2):not(#u3) body .fin-b{opacity:1!important;transform:none!important}
html:not(#u1):not(#u2):not(#u3) body .fp>.in h1,html:not(#u1):not(#u2):not(#u3) body .in h1{font-size:clamp(32px,3.4vw,50px)!important;line-height:1.02!important;letter-spacing:-.01em!important;margin-bottom:6px!important}
html:not(#u1):not(#u2):not(#u3) body .ux-n h2 em{color:#BFDCDF!important}
@media (max-width:900px){html:not(#u1):not(#u2):not(#u3) body .fp .ga{height:auto!important;min-height:0!important;max-height:none!important}html:not(#u1):not(#u2):not(#u3) body .fp .ga .mn{height:46vh!important;max-height:400px!important;min-height:0!important}html:not(#u1):not(#u2):not(#u3) body .fp .ga .mn img{max-height:100%!important;object-fit:contain!important}html:not(#u1):not(#u2):not(#u3) body .fp>.in{padding-top:18px!important}html:not(#u1):not(#u2):not(#u3) body .fp .ga .th{position:static!important;transform:none!important;justify-content:center!important;margin:8px auto 0!important;gap:8px!important}html:not(#u1):not(#u2):not(#u3) body .fp .ga .th button{width:56px!important;height:56px!important}html:not(#u1):not(#u2):not(#u3) body .in .px{margin:2px 0 12px!important}}
</style>'''

RAS = ('<section class="ux-ras" aria-label="Nos engagements"><div><b>Livraison suivie</b>En un seul colis</div><div><b>30 jours</b>Pour changer d\'avis</div>'
       '<div><b>Paiement sécurisé</b>Sur la caisse Shopify</div><div><b>Une vraie personne</b>Répond à vos messages</div></section>')

def carte(h, img, nom, prix):
    return f'<a class="ux-c" href="produit-{h}.html"><div class="im"><img src="{A}{img}" alt="{nom}" loading="lazy"></div><b>{nom}</b><span>{prix}</span><i>Voir et ajouter</i></a>'

ACCUEIL = f'''<section class="ux-h" aria-label="VAURE"><img src="{A}vaure-photo-tapis-deroule.webp" alt="Une femme déroule son tapis de Pilates chez elle" fetchpriority="high">
<div class="ux-hi"><h1>Le Pilates, <em>chez vous.</em></h1>
<p>Les accessoires d'un cours de Pilates au sol, vendus à l'unité. Pour commencer, le coffret : 49&nbsp;€, une fois.</p>
<div class="ux-bt"><a class="ux-b" href="produit-coffret.html">Voir le coffret, 49&nbsp;€</a><a class="ux-b s" href="collection.html">Toute la collection</a></div></div></section>
{RAS}
<section><div class="ux"><h2>Pour <em>commencer.</em></h2><p class="ux-s">Les pièces les plus simples pour une première séance chez vous.</p>
<div class="ux-g">{carte('coffret','vaure-piece-coffret-cafe.webp','Le coffret de Pilates','49&nbsp;€')}{carte('cercle','vaure-photo-piece-cercle.webp','Le cercle','43&nbsp;€')}{carte('tapisepais','vaure-piece-tapisepais-brume.webp','Le tapis épais','57&nbsp;€')}{carte('anneau','vaure-piece-anneau-5lb-grisvert.webp',"L'anneau",'Dès 73&nbsp;€')}</div></div></section>
<section class="ux-n"><div class="ux"><h2>Le calcul, <em>simplement.</em></h2><p class="ux-s">En studio, chaque cours se paie. Le matériel, une seule fois.</p>
<div class="ux-k"><div><strong>25 à 35&nbsp;€</strong><span>Une séance de Pilates en studio</span></div><div><strong>49&nbsp;€</strong><span>Le coffret VAURE, une fois, et il reste chez vous</span></div><div><strong>0&nbsp;€</strong><span>Chaque séance chez vous, ensuite</span></div></div>
<p class="ux-s" style="margin:28px 0 0;font-size:15px">Le coffret coûte moins cher que deux séances en studio. Le matériel ne remplace pas un professeur : il vous permet de pratiquer entre deux cours, ou sans cours.</p></div></section>
<section><div class="ux ux-l"><img src="{A}vaure-photo-repos-sol.webp" alt="Une femme en séance de Pilates au sol, chez elle" loading="lazy">
<div><h2>Pourquoi <em>VAURE.</em></h2><blockquote>« Ce qui change vraiment les choses, ce n'est pas une grosse séance de temps en temps. C'est la régularité. »</blockquote>
<cite>Léo, fondateur de VAURE</cite><p class="ux-s">Des accessoires choisis un par un, que vous achetez seulement si vous en avez besoin. Quand le matériel est à portée de main, la séance est plus facile à lancer.</p>
<div class="ux-bt"><a class="ux-b n" href="histoire.html">Lire notre histoire</a></div></div></div></section>
<section style="background:#F3F5F4"><div class="ux"><h2>Choisir <em>par besoin.</em></h2><p class="ux-s">Chaque accessoire se vend seul. Prenez seulement ce qui vous manque.</p>
<div class="ux-cat"><a href="essentiels.html"><img src="{A}vaure-photo-cercle-mains.webp" alt="" loading="lazy"><b>Les essentiels<small>Cercle, bandes, brique, ballon. Dès 33&nbsp;€</small></b></a>
<a href="charges.html"><img src="{A}vaure-photo-bracelets-poignets.webp" alt="" loading="lazy"><b>Les charges<small>Anneau, poids, bracelets, barre</small></b></a>
<a href="sol.html"><img src="{A}vaure-photo-tapis-roule-brun.webp" alt="" loading="lazy"><b>Le sol<small>Tapis épais, rouleau</small></b></a>
<a href="coffrets.html"><img src="{A}vaure-photo-tapis-soleil.webp" alt="" loading="lazy"><b>Les coffrets<small>Dès 49&nbsp;€</small></b></a></div></div></section>
<section><div class="ux ux-q"><h2>Avant de <em>commander.</em></h2><p class="ux-s">Une autre question ? Écrivez-nous : une vraie personne vous répond.</p>
<details open><summary>Quand vais-je recevoir ma commande ?</summary><p>La commande est préparée en 1 à 3 jours ouvrés, puis confiée au transporteur. La date estimée pour votre adresse s'affiche avant le paiement, et le numéro de suivi arrive par e-mail.</p></details>
<details><summary>Et si un accessoire ne me convient pas ?</summary><p>Vous avez 30 jours après réception pour le renvoyer. <a href="retours.html">Voir les retours</a></p></details>
<details><summary>Je débute, c'est pour moi ?</summary><p>Oui. Les accessoires servent aux mouvements de base du Pilates au sol. En cas de grossesse, de douleur ou de problème de dos, demandez d'abord l'avis d'un professionnel de santé.</p></details>
<details><summary>J'ai un petit appartement, j'ai la place ?</summary><p>La place d'un tapis suffit, et tout se range dans un placard.</p></details>
<div class="ux-bt" style="margin-top:28px"><a class="ux-b n" href="faq.html">Toutes les questions</a><a class="ux-b s" href="contact.html">Nous écrire</a></div></div></section>
'''

HARMO = [  # une seule façon de dire les choses
    ("À peu près le prix de deux séances en studio", "Moins cher que deux séances en studio"),
    ("à peu près le prix de deux séances en studio", "moins cher que deux séances en studio"),
    ("Le prix de deux séances en studio.", "Moins cher que deux séances en studio."),
    ("le prix de deux séances en studio", "moins cher que deux séances en studio"),
]

def run():
    n = 0
    for f in sorted(D.glob('*.html')):
        if f.name in ('cp.html', 'verre.html', 'tapis.html', 'phrase.html'):
            continue
        s = f.read_text(); o = s
        if 'id="ux"' not in s and '</head>' in s:
            s = s.replace('</head>', CSS + '</head>', 1)
        for a, b in HARMO:
            s = s.replace(a, b)
        if f.name.startswith('produit-'):
            # le prix et le bouton juste sous le titre ; la description passe après
            m = re.search(r'(\s*<p class="lead">.*?</p>\s*(?:<dl class="spx">.*?</dl>)?)', s, re.S)
            k = s.find('<ul class="pp-ras">')
            if m and k > m.end() and 'data-ux-mv' not in s:
                e = s.find('</ul>', k) + 5
                bloc = m.group(1)
                s = s[:m.start()] + s[m.end():e] + bloc.replace('<p class="lead">', '<p class="lead" data-ux-mv>', 1) + s[e:]
            # pas de bloc d'avis tant qu'aucun avis réel n'est publié
            s = s.replace('<section class="av"', '<section hidden style="display:none" class="av"', 1)
            if f.name == 'produit-kit.html' and 'class="ux-eco"' not in s:
                s = s.replace('<div class="px" id="pxv">357&nbsp;€</div>', '<div class="px" id="pxv">357&nbsp;€</div><p class="ux-eco">Les neuf pièces achetées une à une : 534&nbsp;€. Avec le kit, 177&nbsp;€ de moins.</p>', 1)
        if f.name == 'index.html' and 'class="ux-h"' not in s and '<section class="ov4"' in s:
            i = s.index('<section class="ov4"'); j = s.index('<section class="fin"')
            s = s[:i] + ACCUEIL + s[j:]
            s = re.sub(r'<style id="ov4-css">.*?</style>', '', s, flags=re.S)
            st = (D / 'st.js').read_text()
            s = s.replace('<script>' + st + '</script>', '')
        if f.name in ('collection.html', 'charges.html', 'sol.html', 'essentiels.html', 'coffrets.html') and 'class="ux-ras"' not in s:
            s = s.replace('<footer class="ft">', RAS + '\n<footer class="ft">', 1)
        if s != o:
            f.write_text(s); n += 1
    print('ux :', n, 'pages')

if __name__ == '__main__':
    run()
