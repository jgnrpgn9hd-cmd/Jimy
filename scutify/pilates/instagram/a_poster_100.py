# Légendes des 100 contenus + dossier a_poster_100/ (un dossier par contenu) + LEGENDES_100.md
import os, re, json, shutil, io, contextlib, zipfile
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, 'rendu100')
ns = {'__file__': os.path.join(D, 'gen_100.py')}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(D, 'gen_100.py')).read(), ns)
P, EXOS, PH, REELS = ns['P'], ns['EXOS'], ns['PH'], ns['REELS']
LIEN = "studio-vaure.com, lien dans la bio."
TAGS = "#pilates #pilatesalamaison #pilatesfrance"
nett = lambda t: re.sub(r'<[^>]+>', '', t).replace('&nbsp;', ' ')
PIECES = {
 'anneau': "Tenez. L'anneau, à tenir à deux mains : 5, 8, 10 ou 15 lb, en gris-vert, beige ou noir. Dès 73 €.",
 'poids': "La paire. Deux poids de même valeur, de 1 à 2,5 kg chacun. Commencez par 1 kg. Dès 48 €.",
 'bracelets': "450 g à chaque poignet, ou à chaque cheville. Vos mains restent libres. La paire, 51 €.",
 'barre': "25 kg, ou 15 kg. La barre ondulée, à tenir à deux mains, en noir, gris-vert ou beige. Dès 124 €.",
 'rouleau': "30 cm de mousse EVA, sous le dos, les mollets ou les mains. Bleu, noir ou taupe. 42 €.",
 'tapis': "5 mm, 183 × 68 cm. Le tapis en beige, blanc ou bleu menthe. 89 €.",
 'kitmarron': "Sept accessoires, un seul coloris : le tapis, l'anneau, le petit ballon, la brique, les 3 bandes, les poids de cheville et les haltères. 130 €.",
 'cercle': "38 cm, deux poignées. Le cercle se serre entre les mains, les genoux ou les chevilles. 43 €.",
 'ballon': "25 cm. Le petit ballon, sous le dos, entre les genoux ou sous les mains. Livré avec son tube de gonflage. 33 €.",
}
COLORIS = {
 'anneau': "L'anneau en gris-vert, beige ou noir. De 5 à 15 lb, dès 73 €. Lequel chez vous ?",
 'poids': "Les poids en gris-vert, beige ou noir. La paire, de 1 à 2,5 kg chacun, dès 48 €.",
 'bracelets': "Les bracelets lestés en blanc ou thé au lait. 450 g chacun, la paire 51 €.",
 'rouleau': "Le rouleau en bleu, noir ou taupe. 30 × 10 cm, mousse EVA. 42 €.",
 'tapis': "Le tapis en beige, blanc ou bleu menthe. 183 × 68 cm, 5 mm. 89 €.",
 'tapisepais': "Le tapis épais en bleu brume, bleu profond, gris ou noir. 183 × 61 cm, 6 ou 8 mm. 57 €.",
}
STICK = {
 'quiz_brique': "Sticker quiz : 120 g, 180 g (bonne réponse), 400 g.",
 'rep_brique': "Sticker lien : la page de la brique.",
 'quiz_ballon': "Sticker quiz : 15 cm, 25 cm (bonne réponse), 45 cm.",
 'rep_ballon': "Sticker lien : la page du petit ballon.",
 'sondage_cercle': "Sticker sondage : L'anneau / Le cercle.",
 'quiz_poids': "Sticker quiz : 1 kg (bonne réponse), 3 kg, 5 kg.",
 'rep_poids': "Sticker lien : la page des poids.",
 'sondage_mm': "Sticker sondage : 6 mm / 8 mm. Puis sticker lien vers le tapis épais.",
 'sondage_ou': "Sticker sondage : Au studio / Chez moi.",
 'curseur': "Sticker curseur (emoji au choix), ou sondage : 1 / 2 / 3 et plus.",
 'question': "Sticker questions : « Votre question ».",
 'quiz_studio': "Sticker quiz : 10 €, 25 à 35 € (bonne réponse), 60 €.",
 'teaser': "Sticker compte à rebours ou rien. Publiez un reel le soir même.",
}
A = os.path.join(D, 'a_poster_100'); shutil.rmtree(A, ignore_errors=True); os.makedirs(A)
md = ["# VAURE : 100 contenus Instagram", "",
      "64 publications (4:5), 26 stories (9:16), 10 reels (9:16, muets : ajoutez un son dans Instagram).",
      "Chaque contenu a son dossier, avec l'image ou la vidéo et sa légende. Avant de publier une photo d'ambiance, vérifiez sa licence.", ""]
noms = sorted({n.rsplit('_', 1)[0] if '_reel_' in n else n for n, *_ in ns['L']})
phmap = {('c%03d' % (42 + i)): x for i, x in enumerate(PH)}
for nm in noms:
    num = nm[:4]; kind = nm[5:]
    d = os.path.join(A, nm); os.makedirs(d)
    if kind.startswith('reel_'):
        h = kind[5:]; art = P[h][0]
        ex = "\n".join(f"{t}. {x}" for t, x in EXOS[h])
        txt = f"Trois gestes avec {art}. Enregistrez-la pour ce soir.\n\n{ex}\n\n{P[h][4]} : {P[h][2].replace('Dès', 'dès')}, sur studio-vaure.com."
        shutil.copy(os.path.join(R, nm + '.mp4'), os.path.join(d, 'video.mp4')); shutil.copy(os.path.join(R, nm + '_couverture.jpg'), os.path.join(d, 'couverture.jpg'))
        typ = 'Reel'
    else:
        shutil.copy(os.path.join(R, nm + '.jpg'), os.path.join(d, 'image.jpg'))
        if kind.startswith('geste_'):
            h, k = kind[6:].rsplit('_', 1); t, x = EXOS[h][int(k) - 1]
            if t.startswith('Pont avec le cercle'): x = x.replace('Même position, cercle entre les genoux.', 'Sur le dos, genoux pliés, le cercle entre les genoux.')
            txt = f"{t}, avec {P[h][0]}.\n{x}\nEnregistrez pour ce soir.\n\n{P[h][4]} : {P[h][2].replace('Dès', 'dès')}, sur studio-vaure.com."
            typ = 'Publication'
        elif kind.startswith('coloris_'):
            txt = COLORIS[kind[8:]] + "\n" + LIEN; typ = 'Publication'
        elif kind.startswith('piece_'):
            txt = PIECES[kind[6:]] + "\n" + LIEN; typ = 'Publication'
        elif kind.startswith('photo_'):
            f, t, s, *_ = phmap[num]; txt = f"{nett(t)}\n{s}\n{LIEN}"; typ = 'Publication'
        elif kind.startswith('story_'):
            k = kind[6:]; txt = STICK.get(k, "Sticker lien : la page du produit."); typ = 'Story'
    if typ != 'Story': txt += "\n\n" + TAGS
    open(os.path.join(d, 'legende.txt' if typ != 'Story' else 'sticker.txt'), 'w').write(txt + "\n")
    md += [f"## {nm}  ({typ})", "", txt, ""]
open(os.path.join(D, 'LEGENDES_100.md'), 'w').write("\n".join(md))
shutil.copy(os.path.join(D, 'LEGENDES_100.md'), os.path.join(A, 'LEGENDES_100.md'))
z = os.path.join(D, 'VAURE_100_contenus.zip')
with zipfile.ZipFile(z, 'w', zipfile.ZIP_STORED) as zf:
    for root, _, fs in os.walk(A):
        for f in sorted(fs):
            fp = os.path.join(root, f); zf.write(fp, os.path.join('VAURE_100', os.path.relpath(fp, A)))
print(len(noms), 'contenus', os.path.getsize(z) // 1024 // 1024, 'Mo')
