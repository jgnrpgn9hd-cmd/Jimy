# Construit LEGENDES.md, legendes.json (pour guide.html) et le dossier a_poster/ (+ zip).
import json, os, shutil, zipfile
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, 'rendu')
LIEN = "studio-vaure.com, lien dans la bio."

# (dossier, titre, images ou vidéo, légende, hashtags)
POSTS = [
 ('01_coffret', '1. Le coffret', ['p1_coffret_1', 'p1_coffret_2', 'p1_coffret_3'],
  "Vous payez encore à chaque cours ?\nLe coffret, lui, se paie une fois et reste chez vous : l'anneau, le petit ballon, les 3 bandes en tissu, une sangle, des chaussettes et 5 fiches de postures. 49 €, une seule fois.\nDeux cours en studio coûtent déjà 50 à 70 €.\n" + LIEN,
  "#pilates #pilatesalamaison #pilatesfrance #materielpilates #pilatesdebutante"),
 ('02_seance', '2. 35 €', ['p2_seance'],
  "En studio, un cours de Pilates coûte 25 à 35 €, à chaque fois.\nLe coffret VAURE : 49 €, une fois, et il reste chez vous.\n" + LIEN,
  "#pilates #pilatesalamaison #pilatesfrance"),
 ('03_reel_cours', 'Reel. Vous payez encore à chaque cours ?', 'reel1_cours',
  "Vous payez encore à chaque cours ?\nEn studio, une séance coûte 25 à 35 €. Le coffret VAURE : 49 €, une fois, et il reste chez vous.\n" + LIEN,
  "#pilates #pilatesalamaison #pilatesfrance #materielpilates"),
 ('04_soir', '3. 22 h', ['p3_soir'],
  "22 h. En pyjama.\nPas de cours à réserver, pas de trajet. La séance commence quand vous déroulez le tapis.",
  "#pilatesalamaison #routinedusoir #pilates"),
 ('05_cercle', '4. Trois gestes avec le cercle', ['p4_cercle_1', 'p4_cercle_2', 'p4_cercle_3', 'p4_cercle_4'],
  "Trois gestes, ce soir. Enregistrez pour ne pas oublier.\nSerrage entre les genoux, 10 fois. Pont avec le cercle, 8 à 10 fois. Serrage des bras, 10 fois.\nExpirez quand vous serrez, inspirez quand vous relâchez.\nLe cercle VAURE : 43 €, sur studio-vaure.com.",
  "#pilates #cerclepilates #pilatesring #exercicepilates #pilatesalamaison"),
 ('06_an', '5. 3 640 € par an', ['p5_an'],
  "Deux cours par semaine en studio pendant un an : 3 640 € à 35 € le cours, 2 600 € à 25 €.\nLe coffret VAURE : 49 €.\n" + LIEN,
  "#pilates #pilatesalamaison"),
 ('07_reel_lourd', 'Reel. Le Pilates, en plus lourd.', 'reel2_lourd',
  "Le Pilates, en plus lourd.\nL'anneau dès 73 €, les poids dès 48 €, la barre ondulée dès 124 €.\n" + LIEN,
  "#pilates #pilatesring #poidspilates #materielpilates"),
 ('08_charges', '6. Les charges', ['p6_charges_1', 'p6_charges_2', 'p6_charges_3', 'p6_charges_4', 'p6_charges_5'],
  "Le Pilates, en plus lourd.\nL'anneau dès 73 €, les poids dès 48 €, les bracelets lestés 51 €, la barre ondulée dès 124 €. En noir, gris-vert ou beige.\n" + LIEN,
  "#pilates #pilatesring #poidspilates #materielpilates"),
 ('09_kitmarron', '7. Le kit marron', ['p7_kitmarron'],
  "Tout est marron. Exprès.\nLe tapis, l'anneau, le petit ballon, la brique, les 3 bandes en tissu, les poids de cheville et les haltères. 130 €, livré en 6 à 12 jours.\n" + LIEN,
  "#pilates #kitpilates #pilatesalamaison"),
 ('10_tapis', '8. 183 × 61 cm', ['p8_tapis'],
  "Il vous faut 183 × 61 cm. La place d'un tapis.\nPas de créneau à réserver, pas de trajet.",
  "#pilatesalamaison #pilates #routinedusoir"),
 ('11_reel_gestes', 'Reel. Trois gestes. Ce soir.', 'reel3_gestes',
  "Trois gestes avec le cercle. Ce soir. Enregistrez-la.\nSerrage entre les genoux, 10 fois. Pont avec le cercle, 8 à 10 fois. Serrage des bras, 10 fois.\nLe cercle VAURE : 43 €, sur studio-vaure.com.",
  "#pilates #cerclepilates #exercicepilates #pilatesalamaison"),
 ('12_sol', '9. Le sol', ['p9_sol_1', 'p9_sol_2', 'p9_sol_3'],
  "8 mm sous vos genoux.\nLe tapis épais, 183 × 61 cm, en 6 ou 8 mm, dès 57 €. Le rouleau en mousse, 30 × 10 cm, 42 €.\n" + LIEN,
  "#tapisdepilates #pilates #pilatesalamaison"),
 ('13_brique', '10. La brique', ['p10_brique_1', 'p10_brique_2'],
  "Pas souple ? Tant mieux.\nLa brique se glisse sous les mains, sous le bassin ou sous la tête pour vous placer sans forcer. 22,8 × 15,2 × 7,2 cm, 180 g. 35 €.\n" + LIEN,
  "#pilates #briquepilates #pilatesdebutante #pilatesalamaison"),
 ('14_bandes', '11. Les 3 bandes', ['p11_bandes_1', 'p11_bandes_2'],
  "Commencez par la légère.\nTrois bandes en tissu : légère, moyenne, forte. Quand l'exercice devient facile, vous passez à la suivante. 38 € les trois.\n" + LIEN,
  "#pilates #bandeelastique #pilatesalamaison #pilatesdebutante"),
 ('15_offrir', '12. À offrir', ['p12_offrir_1', 'p12_offrir_2'],
  "Le cadeau qui sert dès le premier soir.\nLe coffret VAURE : l'anneau, le petit ballon, les 3 bandes, une sangle, des chaussettes et 5 fiches de postures, dans sa boîte. 49 €.\n" + LIEN,
  "#pilates #ideecadeau #cadeaupilates #pilatesalamaison"),
]

STORIES = [
 ('s1_coffret', "Sticker lien : studio-vaure.com (page du coffret)."),
 ('s2_quiz', "Sticker quiz : « 10 à 15 € », « 25 à 35 € » (bonne réponse), « 50 € et plus »."),
 ('s3_reponse', "À poster juste après le quiz. Sticker lien : studio-vaure.com."),
 ('s4_sondage', "Sticker sondage : « Le matin » / « Le soir »."),
 ('s5_tapis', "Sticker lien : la page du tapis épais."),
 ('s6_offrir', "Sticker lien : la page du coffret."),
]
UNES = ['coffret', 'charges', 'sol', 'gestes', 'questions']

md = ["# Instagram VAURE : la charte et les publications", "",
"Tout est prêt dans `a_poster/` (un dossier par publication, dans l'ordre). Pour refaire les images : `python3 gen_pubs.py` puis `node rendu_pubs.js`, puis `python3 a_poster.py`.", "",
"## Le profil",
"- Nom : VAURE | Pilates à la maison",
"- Bio : « Accessoires de Pilates, pour la séance chez vous. Le coffret : 49 €, une fois. »",
"- Lien : studio-vaure.com",
"- Photo de profil : `profil/profil.jpg`",
"- Stories à la une : Coffret, Charges, Sol, Gestes, Questions (couvertures dans `a_la_une/`)", "",
"## Les règles",
"- **La photo** : plein cadre, toujours. Lumière du soir, tons bruns et bleu nuit, un corps en mouvement. Le bas est assombri pour porter le titre.",
"- **La pièce** : seule, très grande, au premier plan, devant un mot géant (Serrez., 1 kg., Ondulée., 8 mm., Appui., Trois.). Fond uni de la palette.",
"- **L'accroche** : la première image arrête le pouce. Une question directe, un chiffre qui pique (35 €, 3 640 €), une mesure (183 × 61 cm), une heure (22 h). Toujours vraie.",
"- **Le logo** : VAURE en haut à gauche, le E en bleu ciel. En bas : studio-vaure.com à gauche, le sujet à droite.",
"- **Les couleurs** : nuit #0F2E36, pétrole #174E5C, ciel #BFDCDF, brume #E3EAEB, blanc #F3F5F4. Rien d'autre.",
"- **La typographie** : Instrument Serif très grand pour le titre, un seul groupe de mots en italique. Jost léger pour le reste.",
"- **Le prix** : dans une étiquette arrondie en haut à droite, en face du logo.",
"- **Les mots** : vouvoiement, phrases courtes, pas d'émoji, pas de promo, pas de compte à rebours, pas de faux avis, pas de promesse sur le corps. Que des prix et des faits vrais.", "",
"## Comment poster",
"- Publications au format 4:5 (1080 × 1350) : choisissez « 4:5 » au recadrage, sinon Instagram coupe en carré.",
"- Carrousels : importez les images dans l'ordre des numéros du dossier.",
"- Reels : la vidéo est muette. Ajoutez un son de la bibliothèque Instagram, volume bas. Choisissez `couverture.jpg` comme couverture.",
"- Collez `legende.txt` tel quel (les hashtags sont à la fin).",
"- Rythme conseillé : 3 publications par semaine, le soir entre 20 h et 22 h. Une story par jour entre deux.",
"- Ordre : le dossier 01 en premier. Sur le profil, le dernier posté apparaît en haut à gauche.", "",
"## Les publications, dans l'ordre", ""]
leg = []
for dos, tit, img, txt, tags in POSTS:
    kind = 'Reel' if isinstance(img, str) else (f"Carrousel de {len(img)} images" if len(img) > 1 else "Image seule")
    md += [f"### {dos[:2]}. {tit.split('. ',1)[-1]}", f"*{kind}*", "", "```", txt, "", tags, "```", ""]
    leg.append([tit, txt, tags])
md += ["## Les stories", ""] + [f"- `{s}.jpg` : {t}" for s, t in STORIES] + ["",
"## Attention avant de publier",
"Plusieurs photos d'ambiance viennent de banques d'images dont la licence n'est pas encore confirmée (voir le journal du projet). Vérifiez la licence de chaque photo avant de la publier. Les photos produit sont les vôtres.", ""]
open(os.path.join(D, 'LEGENDES.md'), 'w').write('\n'.join(md))
json.dump(leg, open(os.path.join(D, 'legendes.json'), 'w'), ensure_ascii=False)

A = os.path.join(D, 'a_poster')
shutil.rmtree(A, ignore_errors=True)
for dos, tit, img, txt, tags in POSTS:
    p = os.path.join(A, 'publications', dos); os.makedirs(p)
    if isinstance(img, str):
        shutil.copy(os.path.join(R, img + '.mp4'), os.path.join(p, 'video.mp4'))
        shutil.copy(os.path.join(R, img + '_couverture.jpg'), os.path.join(p, 'couverture.jpg'))
    else:
        for i, f in enumerate(img, 1):
            shutil.copy(os.path.join(R, f + '.jpg'), os.path.join(p, f"{i}.jpg"))
    open(os.path.join(p, 'legende.txt'), 'w').write(txt + "\n\n" + tags + "\n")
p = os.path.join(A, 'stories'); os.makedirs(p)
for i, (s, t) in enumerate(STORIES, 1):
    shutil.copy(os.path.join(R, s + '.jpg'), os.path.join(p, f"{i}_{s[3:]}.jpg"))
open(os.path.join(p, 'stickers.txt'), 'w').write('\n'.join(f"{i}_{s[3:]}.jpg : {t}" for i, (s, t) in enumerate(STORIES, 1)) + "\n")
p = os.path.join(A, 'a_la_une'); os.makedirs(p)
for u in UNES:
    shutil.copy(os.path.join(R, f"une_{u}.jpg"), os.path.join(p, f"{u}.jpg"))
p = os.path.join(A, 'profil'); os.makedirs(p)
shutil.copy(os.path.join(R, 'profil.jpg'), os.path.join(p, 'profil.jpg'))
open(os.path.join(p, 'bio.txt'), 'w').write("Nom : VAURE | Pilates à la maison\n\nBio :\nAccessoires de Pilates, pour la séance chez vous.\nLe coffret : 49 €, une fois.\n\nLien : studio-vaure.com\n")
shutil.copy(os.path.join(D, 'LEGENDES.md'), os.path.join(A, 'LISEZMOI.md'))
z = os.path.join(D, 'VAURE_instagram_a_poster.zip')
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
    for root, _, fs in os.walk(A):
        for f in sorted(fs):
            fp = os.path.join(root, f); zf.write(fp, os.path.join('VAURE_instagram', os.path.relpath(fp, A)))
print(z, os.path.getsize(z) // 1024, 'Ko')
