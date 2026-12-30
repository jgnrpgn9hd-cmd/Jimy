# Reprise — Tableau Scutify « MES 10 IDÉES DE BUSINESS »

Colle ce fichier dans Claude Code (ou dépose-le dans le dossier du projet) pour reprendre là où on s'est arrêtés.

## Contexte
- Jairo remplit le modèle Scutify « MES 10 IDÉES DE BUSINESS » (formation Scutify Club, chapitre 1 : recherche de produits).
- Fichier actuel : `Mes_10_idees_business_RECUPERATION.xlsx` (2 onglets : « Mes 10 idées », « Arguments coach »).
- Script qui le génère : `build19.py` (s'appuie sur `build16.py`, lignes dans `rows19.py`). Lancer : `python3 build19.py`.

## Règles à respecter (toutes données par Jairo)
- Exactement 10 produits, pas plus, dans 10 niches différentes, utiles à tout le monde (pas réservés aux propriétaires d'animaux, de voiture, etc.).
- Ne pas changer la structure du tableau, seulement le remplir. Note N = 10 partout.
- Marge (colonne M) écrite en valeur, pas en formule : sinon elle affiche 0 sur téléphone.
- Prix de revente < 50 € et **honnête** : aligné sur ce que les gens paient vraiment en France. Toujours vérifier sur des sites français (Decathlon, Kaufland, ManoMano, touslesprix…).
- Marge nette ≥ 20 €, prix fournisseur < 15 €. Coût € = prix $ × 0,86.
- Produits qui se vendent déjà (Amazon, TikTok Shop, Instagram) et qui **répondent à un vrai problème**.
- Liens Alibaba précis vers une fiche produit en stock (jamais une page de recherche). Vérifier chaque lien avant de le mettre.
- Pas de couteaux. « Pas de vêtements » au départ, mais il a ensuite donné l'ensemble de sport pastel comme exemple → gardé, à confirmer avec lui.
- S'inspirer de la boutique de sa coach (NOXYA — confirmé par Jairo : instagram.com/noxya.france ; site noxya.com : récupération, oreiller ergonomique, rituel oreiller + parfum + masque) **sans la copier** : pas d'oreiller, masque, parfum ni bouchons d'oreille.

## Les 10 produits actuels — sport à la maison + soulagement, produits vendeurs (meilleures ventes Amazon.fr / Decathlon / Tibo InShape)
| # | Niche | Produit | ID Alibaba | Coût € | Revente € | Marge € |
|---|---|---|---|---|---|---|
| 1 | sport à la maison, confort au sol | Tapis de sport épais 8 mm | 1601223812663 | 6,86 | 29,90 | 23,04 |
| 2 | sport à la maison, renforcement | Kit Pilates barre + élastiques | 1601484459815 | 6,49 | 34,90 | 28,41 |
| 3 | sport à la maison, tonification | Poids silicone chevilles et poignets | 11000024198018 | 5,03 | 27,90 | 22,87 |
| 4 | sport à la maison, musculation et tractions | Pack d'élastiques de musculation | 1601381417434 | 1,63 | 24,90 | 23,27 |
| 5 | sport à la maison, haut du corps | Barre de traction de porte | 1600576737770 | 4,26 | 34,90 | 30,64 |
| 6 | récupération, courbatures | Mini pistolet de massage | 1601094578732 | 5,71 | 32,90 | 27,19 |
| 7 | soulagement, nœuds musculaires | Ventouse électrique intelligente | 1601007245215 | 3,52 | 29,90 | 26,38 |
| 8 | soulagement, colonne et posture | Étireur de dos réglable | 62547110690 | 0,90 | 24,90 | 24,00 |
| 9 | soulagement, dos et lombaires | Coussin de massage shiatsu chauffant | 60707079707 | 8,60 | 34,90 | 26,30 |
| 10 | soulagement, genoux | Genouillère chauffante à vibration | 1600625080875 | 9,46 | 39,90 | 30,44 |

## Modèle officiel Scutify
- Modèle vierge : `modele_scutify_vierge.xlsx`. Rempli par `remplir_modele.py` → `Support Scutify S01_Tableau recherche 10 idées de business.xlsx` (formules gardées, recalculées par LibreOffice pour l'affichage téléphone). Produits dans `produits.py`.
- Notation du modèle : note max 9 (case J = 1 pt seulement si coût > 25 €). Il faut marge > 3 × coût (revente > 4 × coût) pour avoir le point de la dernière case.
- Ligne 1 du modèle : formules différentes (bug du modèle, livraison doit être > 6) → kit Pilates à 8,0, les 9 autres à 8,5. Formule non modifiée.
- Fournisseurs des lignes 2, 5, 6, 7, 8, 9, 10 trouvés via moteur de recherche (Alibaba renvoie un captcha depuis l'environnement) : prix, stock et minimum de commande à confirmer sur la fiche.

## Écartés (et pourquoi)
- Pas assez « pour tout le monde » (remplacés) : projecteur ciel étoilé, masseur cuir chevelu, ponceuse à griffes. Aspirateur voiture encore en ligne 9 faute de remplaçant.
- Testés pour tout le monde, marge < 20 € au prix français : veilleuses détecteur, rasoir anti-bouloches, mini humidificateur, lampe de bureau, tire-bouchon électrique, caméra WiFi. Lunch box chauffante : coût 10,66 € (règle ×4 ratée). Batterie magnétique : iPhone seulement + lithium. Montre connectée : pas de fiche fiable (modèles copiés de l'Apple Watch).
- Doublons de niche retirés : ensemble de sport, tapis TPE (sport), masseur nuque, tapis d'acupression (massage/récupération). Bébé tenté : mouche-bébé (dispositif médical, MOQ 20), chauffe-biberon (coût > 15 €).
- Ancien pistolet (1600835742970), réveil lumière (60603683987), ancien projecteur (1601082100275) : coût trop haut pour la règle « marge > 3 × coût » du modèle (note 7,5). Réveil aussi saisonnier (hiver). Tapis EMS pieds : marge < 20 € au prix français (15-25 €).
- Hors niche : nettoyeur de vitres, aspirateur voiture, brosse électrique, rouleau anti-poils, tire-bouchon, détecteurs de fuite, lampe lune.
- Lien mort / sans stock : ancien pommeau (62176709032), ancien coussin lombaire (1601512094085), détecteurs (lien mobile redirigé).
- Marge < 20 € à prix honnête : chaussettes antidérapantes, gourde motivation, rouleau de massage, fontaine à chat, bouchons d'oreille.

## En attente
- FICHIER À RENDRE (demande « tableau complet sans rien modifier ») : `Support Scutify S01_Tableau recherche 10 idées de business.xlsx`, généré par `remplir_modele_strict.py` : seules les cases B-L des lignes 6-15 sont remplies, formules (dont la marge M), mise en forme et onglet unique du modèle intacts, recalculé par LibreOffice. La version enrichie (Arguments coach, Validation Scutify, 2e produits) est dans `Support Scutify S01 - version avec analyses.xlsx` (remplir_modele.py).
- « Les produits doivent être vendeurs » : classement potentiel de vente ajouté (colonne Validation Scutify). Coussin d'équilibre (le plus faible, concurrents 13,73-19,88 €) remplacé par la genouillère chauffante.
- Règle ajoutée par Jairo : des produits à plus de 50 € sont acceptés en « 2e produit » (upsell). Onglet « 2e produits » (upsells.py) : mini reformer pliable (69,90 €, coût 17,10 €), sangles de suspension (54,90 €, coût 34,40 €). Les 10 idées principales restent sous 50 €.
- Inspiration Tibo InShape (tiboinshape.com, marque TeamShape : élastiques, élastiques à poignées, sangles de suspension, pack tapis/corde/élastique, rouleau). Ajoutés : pack d'élastiques, barre de traction (note 7,5, volumineuse). Retirés : bouillotte, masseur nuque-épaules. Écartées : sangles de suspension (Decathlon 59,99 €, pas de fiche < 15 €).
- Lignes 5, 6, 10 remplacées (demande de Jairo) : ventouse électrique, étireur de dos, coussin d'équilibre. Écartés : rouleau vibrant (France ≥ 89 €), hula hoop intelligent (France 41-46 € mais pas de fiche Alibaba avec prix).
- Bruit blanc remplacé par genouillère chauffante (Wenzhou Huifan 11 $ dès 100). Écartés : masseur de pieds 3-en-1 (Amazon dès 19,99 €), ceinture lombaire chauffante (fournisseur 18-22 $).
- Méthode demandée : reproduire les meilleures ventes Amazon.fr / Decathlon de la niche. Pages bloquées (captcha) → classements lus via moteur de recherche. Ajouts : coussin shiatsu (n°1 Amazon coussins de massage, Phenitech 10 $), masseur nuque-épaules chauffant. Écartés : mini reformer (75-90 € > 50 €), kit accessoires Pilates (pas de fiche avec prix). Colonne « Preuve que ça se vend » ajoutée dans Validation Scutify.
- Jairo choisit : « kit Pilates et sport à la maison, puis soulagement ». Nouvelle gamme de 10 (3 sport + 7 récupération/soulagement). Ajout poids silicone (Xiamen Quadra 5,85 $ la paire). Écartés : anneau Pilates (Amazon dès 11 €), élastiques tissu (Decathlon 9,99 €).
- Support Scutify 01 reçu (critères, 4 questions, idée de business = cible + problème, éviter lourd/volumineux). Ajout de l'onglet « Validation Scutify » (analyse.py). Rehausseur (volumineux) remplacé par le kit Pilates (même type que l'exemple du support). Top 3 recommandé : kit Pilates, pommeau filtrant, anti-acariens.
- DERNIÈRE DEMANDE (validée) : « vraie problématique importante + effet waw ». Liste de 10 reconstruite avec uniquement des fiches déjà vérifiées. Pistes luxe testées sans succès : sous-verres travertin (pas de fiche), carafe de chevet (marge), plateau travertin (fournisseur 17,40 $).
- Demande : « petits objets qui répondent à une problématique, thème cosy et moderne » (capture Bonsoirs). Barre lumineuse et organisateur de clés remplacés par chauffe-tasse et bouillotte noyaux de cerise. Pistes cosy sans fiche exploitable : lampe chauffe-bougie (France 25-60 €, fournisseurs 7-12 $ mais fiche avec prix = 11,96 $ MOQ 600 ; attention proche du parfum), plateau d'accoudoir bois (France 28-40 €). Bougies LED : France ~20 € le lot, marge trop faible. « 12h home » introuvable.
- Inspiration Bonsoirs (bonsoirs.com, linge de maison français) : plaid gaze de coton et serviettes de table lin lavé à la place du chauffe-tasse et du repose-pieds. Serviettes de bain gaufrées écartées (France 14-31 €). Oreiller/taies exclus (coach).
- Jairo veut des produits « image de marque » (type Oakywood, Orbitkey, Woodcessories). Kit Pilates et pommeau remplacés par sous-main feutre et organisateur de clés métal. Écartés : support casque bois (fournisseur 13-18 $), housse PC feutre (pas de prix fournisseur). Cache-multiprise mis en ligne 1 pour ne pas profiter de l'erreur de formule de la ligne 1.
- Jairo a demandé des produits télétravail en remplaçant seulement quelques lignes : organisateur de tiroir, pont de baignoire et boîte à pain remplacés par barre lumineuse d'écran, repose-pieds, rehausseur d'écran bambou. Écartés : support PC alu (fournisseur 14,50 $, France 16-25 €), tapis de bureau (pas de fiche avec prix).
- Jairo trouve que les produits « font Temu / chinois ». Il a choisi l'univers « maison design » (bois, céramique, verre, couleurs neutres). Lignes 7-10 remplacées (station d'accueil, organisateur tiroir, pont de baignoire, boîte à pain) ; minimums de commande élevés (200-500) car produits design. Testés sans succès : horloge bois (pas de fiche), panier à linge (France 14-25 €), plateau de lit (pas de fiche). Idées design validées en prix France mais sans fiche Alibaba trouvée : pot auto-arrosant céramique (34,90 €), porte-clés mural bois aimanté (20-37 €), applique murale en bois (30-75 €), moulins électriques effet bois (30-57 €), tapis de bain en pierre (15-25 €, lourd). Pont de baignoire bambou : MOQ 500.
- Boutiques aimées par Jairo : Warmly Decor (préférée), Sage & Sill, Articture, Triangl. Univers déco / maison. Pot auto-arrosant (France 34,90 €) : pas de fiche fournisseur trouvée. Lampe de croissance : France 10-30 €, marge trop faible.
- Jairo vérifie sur son téléphone les fiches des lignes 2, 3, 5, 6, 7, 8, 9, 10 (prix, stock, minimum). Ligne 7 : prix petite quantité inconnu, coût compté à 10 $.
- Lignes 8, 9, 10 (blender, brosse électrique, balance) : produits gagnants en dropshipping mais aussi vendus en magasin. À remplacer si Jairo trouve mieux ; pistes testées qui ne passent pas : posture, anti-ronflement, séchoir chaussures, nettoyeur ultrasons, planche titane, défroisseur, coussin gel (pas de fiche), sacs sous vide, purificateur fruits, thermomètre cuisson sans fil (pas de prix fournisseur fiable), nettoyeur vapeur à main (coût > 15 €). Piste possible : station de charge 3-en-1 pliable (France 25-40 €, fournisseur ~7,50 $) mais surtout pour Apple et fiche exacte non trouvée.


## Mise à jour : niche « Lumière d'ambiance sans fil » (choix de Jairo)
Chaque produit = un vrai problème + un effet waouw. Ancienne liste sport : produits_sport.py, upsells_sport.py.
| N° | Produit | Problème | Waouw | Coût | Revente | Marge |
|---|---|---|---|---|---|---|
| 1 | Lampe de chevet induction | câbles, téléphone à plat | on pose le tél : il charge + lumière | 10,68 | 44,90 | 34,22 |
| 2 | Applique aimantée 360° | noir, interdit de percer | applique d'hôtel en 10 s | 6,36 | 29,90 | 23,54 |
| 3 | Lampe champignon | plafonnier agressif le soir | ambiance restaurant partout | 5,68 | 29,90 | 24,22 |
| 4 | Lampe dorée de table | dîner sous plafonnier, bougies | lampe des restos chics | 5,14 | 39,90 | 34,76 |
| 5 | Lampe livre bois | lire sans réveiller l'autre | livre qui s'illumine à 360° | 8,90 | 35,90 | 27,00 |
| 6 | Lampe coucher de soleil | hiver sombre, photos ternes | golden hour sur le mur | 2,92 | 24,90 | 21,98 |
| 7 | Projecteur vagues | stress du soir | plafond océan | 4,39 | 29,90 | 25,51 |
| 8 | Projecteur ciel étoilé | peur du noir, insomnie | chambre galaxie | 7,73 | 34,90 | 27,17 |
| 9 | Lanterne solaire rotin | balcon sans prise | s'allume seule, ombres | 6,02 | 39,90 | 33,88 |
| 10 | Lampe photo personnalisée | quoi offrir ? | la photo apparaît allumée | 2,56 | 34,90 | 32,34 |
En attente : vérifier les liens Alibaba sur téléphone (captcha ici), surtout n°4 ; trouver des 2e produits > 50 €.

## Mise à jour : nouvelle liste (Jairo : « recommence », avec kit Pilates et pommeau filtrant)
10 niches différentes, chaque produit = problème + effet waouw. Listes précédentes gardées : produits_sport.py, produits_lumiere.py.
1 Aspirateur anti-acariens UV (allergies) · 2 Kit Pilates (Pilates maison) · 3 Pommeau filtrant (eau calcaire) · 4 Hydropulseur (gencives) ·
5 Ventouse électrique (récupération) · 6 Masseur cervical (télétravail) · 7 Projecteur ciel étoilé (sommeil) · 8 Lampe photo personnalisée (cadeau) ·
9 Applique aimantée (locataires) · 10 Lampe de chevet induction (chambre sans câbles). 2e produit : mini reformer pliable (avec le kit Pilates).

## Mise à jour : lignes 4 à 10 remplacées (demande de Jairo)
Gardés : 1 Aspirateur anti-acariens, 2 Kit Pilates, 3 Pommeau filtrant. Nouveaux : 4 Mini pistolet de massage, 5 Genouillère chauffante,
6 Coussin shiatsu chauffant, 7 Lampe livre en bois, 8 Projecteur vagues, 9 Lampe coucher de soleil, 10 Lampe champignon. Ancienne liste : produits_v3.py.

## Mise à jour : « des vrais trucs » → lignes 4 à 10 = vrais best-sellers 2026 (TikTok Shop, Amazon)
4 Épilateur IPL (49,90 €, note 7,5 car marge < 3× coût) · 5 Brosse soufflante une étape · 6 Masseur cuir chevelu étanche · 7 Appareil lifting microcourant ·
8 Détartreur dentaire ultrasons · 9 Brosse vapeur animaux · 10 Pistolet haute pression sans fil. Liste précédente : produits_v4.py.

## Contrôle avec le support PDF Scutify : pistolet haute pression retiré (trop lourd, le support dit d'éviter), remplacé par la lampe photo personnalisée (critère « Unique » + « Besoin / Passion »).

## Mise à jour : autres niches (sommeil, alimentation…) — liste précédente : produits_v5.py
1 Aspirateur anti-acariens · 2 Kit Pilates · 3 Pommeau filtrant · 4 Épilateur IPL · 5 Réveil lumière (sommeil) · 6 Boîte repas chauffante (repas au travail) ·
7 Blender portable (alimentation saine) · 8 Masseur cervical (télétravail) · 9 Brosse vapeur (animaux) · 10 Lampe photo personnalisée (cadeau).

## Mise à jour : « que des 10/10 » — 10/10 impossible avec les formules du modèle (max 8,5 en lignes 2-10, 9,5 en ligne 1 ; colonne O ne donne 1 point que si le coût > 25 €).
Tous les produits sont au maximum possible. IPL passé en 2e produit (59,90 €), boîte repas remplacée par l'applique aimantée, hydropulseur à la place de l'IPL, blender à 44,90 €. Liste précédente : produits_v6.py.

## Mise à jour : produits simples « dont tout le monde a besoin + quelque chose en plus » (logique de la coach, sans copier oreillers ni bouchons)
1 Brosse vapeur animaux · 2 Kit Pilates · 3 Pommeau filtrant · 4 Coussin d'assise coccyx · 5 Parapluie inversé · 6 Brosse à dents sonique ·
7 Bouillotte noyaux de cerise · 8 Chauffe-tasse · 9 Applique aimantée · 10 Aspirateur anti-acariens. Liste précédente : produits_v7.py.

## Mise à jour : 1 et 4-10 refaits, univers bien-être à la maison (comme Pilates et pommeau). Liste précédente : produits_v8.py
1 Hydropulseur · 2 Kit Pilates · 3 Pommeau · 4 Tapis d'acupression · 5 Diffuseur flamme · 6 Gourde motivante 2 L · 7 Lampe de luminothérapie · 8 Blender portable · 9 Masseur cervical · 10 Plaid gaze de coton.

## Mise à jour : marque sport et bien-être (accessoires running/Pilates/fitness + 1 legging). Liste précédente : produits_v9.py
1 Écouteurs oreilles libres · 2 Kit Pilates · 3 Pommeau · 4 Corde sans corde · 5 Bandes en tissu · 6 Legging push-up · 7 Poids silicone · 8 Tapis 8 mm · 9 Mini pistolet · 10 Gourde 2 L.

## Ligne 1 : écouteurs remplacés par un t-shirt de sport mixte anti-odeur (ions d'argent) — lien = t-shirt mixte séchage rapide, version argent à faire confirmer par le sourcing Scutify.

## Ligne 10 : gourde remplacée par des lunettes de sport polarisées enveloppantes (demande de Jairo, photo d'inspiration).

## Améliorations : corde à sauter → brassière dos nu (short 2 en 1 écarté : pas de fiche fournisseur), tapis 8 mm → tapis Pilates PU premium, Pack Pilates complet (59,90 €) ajouté en 2e produit.

## Prix de revente baissés (demande de Jairo) en gardant marge ≥ 20 € et > 3 × coût ; Pack Pilates à 49,90 €.

## Ligne 3 : pommeau remplacé par un lot de 3 chaussettes de Pilates antidérapantes à logo brodé.

## ✅ VERSION FINALE (validée par Jairo : « c'est top »)
Marque sport et Pilates. Fichier à rendre : « Support Scutify S01_Tableau recherche 10 idées de business.xlsx » (modèle non modifié, colonnes B à L).
| N° | Produit | Coût | Revente | Marge | Note |
|---|---|---|---|---|---|
| 1 | T-shirt de sport mixte anti-odeur (ions d'argent) | 6,24 | 29,90 | 23,66 | 9,5 |
| 2 | Kit Pilates barre + élastiques | 6,49 | 29,90 | 23,41 | 8,5 |
| 3 | Chaussettes de Pilates antidérapantes (lot de 3, logo brodé) | 4,59 | 24,90 | 20,31 | 8,5 |
| 4 | Brassière de sport dos nu | 6,39 | 26,90 | 20,51 | 8,5 |
| 5 | Bandes élastiques en tissu (lot de 3) | 2,14 | 22,90 | 20,76 | 8,5 |
| 6 | Legging sans couture push-up | 8,08 | 34,90 | 26,82 | 8,5 |
| 7 | Poids en silicone chevilles et poignets | 5,03 | 25,90 | 20,87 | 8,5 |
| 8 | Tapis de Pilates PU premium | 11,17 | 49,90 | 38,73 | 8,5 |
| 9 | Mini pistolet de massage | 6,87 | 29,90 | 23,03 | 8,5 |
| 10 | Lunettes de sport polarisées | 4,12 | 29,90 | 25,78 | 8,5 |
2e produits : Pack Pilates complet 49,90 € · Mini reformer pliable 69,90 € · Ensemble brassière + legging 54,90 €.
À faire par Jairo : vérifier les 10 liens sur téléphone ; demander au sourcing Scutify la version ions d'argent du t-shirt (+ certificat), le MOQ des lunettes (300) et des chaussettes (50), la gravure des lignes sur le tapis ; échantillons legging, brassière et t-shirt.

## Vérification des liens (recherche web) : seul le mini pistolet (1601094578732) est indexé — 5,99-7,99 $, MOQ 20, coût mis à jour à 6,87 €. Les 9 autres fiches n'apparaissent pas dans les moteurs de recherche : à vérifier sur téléphone.

## Fichier à rendre refait à partir du modèle envoyé par Jairo (identique au modèle vierge) avec remplir_modele_exact.py : seul le XML des cellules B-L (lignes 6-15) et les valeurs calculées M-U changent ; tout le reste est identique à l'octet près. Valeurs vérifiées avec LibreOffice.

## Liens Alibaba visibles en entier : colonne C élargie (50), retour à la ligne, lignes 6-15 à 54 de haut (seules modifications de mise en forme).

## 10/11/2026 — liens revérifiés par recherche web : 6 fiches retrouvées (chaussettes, brassière, bandes, legging, poids, pistolet). 4 remplacées par des fiches retrouvées : t-shirt 1600464054100, kit Pilates 1600138273887 (6,79 €), tapis 1601380668532 (9,98 €), lunettes 1600996492614 (2,53 €).

## 11/11/2026 — Nouvelle méthode de vérification (verifier_liens.py) : page publique alibaba.com/product-introduction/... (sans captcha). Page complète = fiche active ; 404 = supprimée ; page courte = douteuse (cas du t-shirt signalé indisponible par Jairo).
9 fiches sur 10 ont une page complète. Seuls les poids en silicone (11000024198018) ont une page courte : à vérifier sur téléphone.
Fournisseurs changés : t-shirt 62425576986 (séchage rapide, anti-odeur en option), kit Pilates 1600918081475, chaussettes 1601283200184, brassière SHINBENE 1601296353804, bandes LADYGLOW 60826233712, legging Aogu 1600792608872, tapis 1600710516169, lunettes Twinshield 1600520112418.

## 13/11/2026 — Montée en gamme : t-shirt 100 % à ton design (dinsungo 1600179459632, 6,87 €) ; legging SHINBENE Classic 3.0 (1600198277985, 5,15 €), même fabricant que la brassière ; ensemble brassière + legging mis à jour (marge 43,74 €).

## 13/11/2026 — Jairo : tout marche sauf les lunettes (Twinshield) ; t-shirt jugé démodé. T-shirt → oversize acid wash « pump cover » (EASTBAY SPORTS 10000024543437, 8,17 €, revente 32,90 €). Lunettes → YUEDIO YD01 (1601036363271, 4,30 €). NB : la vérif « page complète » n'est pas fiable à 100 % (Twinshield complète mais indisponible ; poids page courte mais OK).

## Lunettes : modèle iRun choisi par Jairo (1601430271723), 7,48 $ dès 500 pièces → 6,43 €.

## T-shirt : style « technique ajusté » choisi par Jairo → t-shirt running à bandes réfléchissantes (1601429490635), 5,05 €, revente 29,90 €.

## T-shirt : modèle d'inspiration Myprotein (photo de Jairo) → t-shirt d'entraînement ajusté stretch (1600996990256), 3,44 €, revente 24,90 €.

## T-shirt : modèle choisi par Jairo (1601857690130, sans couture dry fit), 8,57 $ → 7,37 €, revente 29,90 €.

## 13/11/2026 — Remplacés (demande de Jairo) : kit Pilates → short 2 en 1 (1600202475864), bandes → gobelet isotherme 1,2 L (1601725774684), poids → sac de sport compartiment chaussures (60496480489, min. 300), pistolet → casquette running (1600612754499). Pack Pilates remplacé par Pack running 69,90 € en 2e produit.

## 13/11/2026 — Cap homme / mixte, inspiré d'ACT Running et de Fitt Insider (Pilates mixte). Brassière → veste coupe-vent (1600626499514), legging → haut running demi-zip (1600132015048). Ensemble brassière + legging retiré des 2e produits.

## 13/11/2026 — Cible validée par Jairo : HOMME TRAINING / RUNNING. Liste : t-shirt sans couture, short 2 en 1, mini pistolet (récupération, lien qui marchait), veste coupe-vent, gobelet, haut demi-zip, sac, gilet d'hydratation (1601644236868, min. 500), casquette, lunettes iRun. Tapis et chaussettes Pilates retirés ; mini reformer retiré des 2e produits (reste : Pack running 69,90 €).

## Veste (1601972754417, 7,31 €) et ensemble demi-zip haut + pantalon (1600669525223, 12,90 €, revente 49,90 €, note 7,5) choisis par Jairo.

## 13/11/2026 — NOUVELLE NICHE choisie par Jairo : ACCESSOIRES DE BUREAU (inspiration Neymo Gaming). Liste précédente (homme running) gardée dans produits_running.py / upsells_running.py.
1 Station 3 en 1 · 2 Sous-main XXL cuir · 3 Barre lumineuse RGB · 4 Support PC alu · 5 Repose-poignets · 6 Tapis de souris XXL personnalisé · 7 Organiseur bambou chargeur · 8 Plateau range-câbles · 9 Chauffe-tasse · 10 Masseur cervical. 2e produits : Pack setup parfait 69,90 €, Pack bureau sans câbles 74,90 €.

## 13/11/2026 — « Il faut que ça réponde à une problématique » : niche resserrée sur BUREAU SANS DOULEUR. 1 Souris verticale · 2 Support PC · 3 Repose-poignets · 4 Coussin lombaire · 5 Coussin coccyx · 6 Repose-pieds · 7 Barre lumineuse · 8 Lunettes anti-lumière bleue · 9 Masseur cervical · 10 Luminothérapie. 2e produits : Pack dos et nuque 64,90 €, Pack poignets et yeux 69,90 €. Version précédente : produits_bureau_v1.py.

## 13/11/2026 — Focus AMÉLIORATION DES SETUPS (choix de Jairo). 1 Station 3 en 1 · 2 Tapis XXL personnalisé · 3 Barre lumineuse · 4 Bande LED rétroéclairage (1601252593551) · 5 Range-câbles · 6 Support casque alu (1600507508110) · 7 Support PC · 8 Repose-poignets · 9 Tiroir caché (1601321690382) · 10 Souris verticale. 2e produits : Pack setup clean 69,90 €, Pack ambiance et yeux 54,90 €. Version « bureau sans douleur » gardée : produits_bureau_sans_douleur.py.

## 13/11/2026 — Focus RANGEMENT DU SETUP « zéro câble, zéro bazar ». 1 Tiroir caché · 2 Pegboard à pince (1600980196791) · 3 Range-câbles · 4 Cache-multiprise (1600399341648) · 5 Réhausseur bambou tiroir (62506404476) · 6 Support casque · 7 Support vertical PC (1601366620287) · 8 Gaine (1601004477467) · 9 Organiseur bambou chargeur · 10 Station 3 en 1. Packs : zéro câble 54,90 €, bureau rangé 74,90 €. Version précédente : produits_setup_v1.py.

## 14/11/2026 — Angle Instagram ajouté pour chaque produit (onglet Validation) + style de marque noir mat + bois clair.

## 14/11/2026 — RENDU FINAL (Jairo : « Ok go ») : le meilleur produit de chacune des 10 niches étudiées, pour comparer avec les notes puis choisir avec la coach.
1 Kit Pilates · 2 Pommeau filtrant · 3 Lunettes iRun · 4 T-shirt sans couture · 5 Tapis XXL personnalisé · 6 Pegboard · 7 Souris verticale · 8 Gobelet isotherme · 9 Lampe photo personnalisée · 10 Brosse vapeur. 2e produits : mini reformer, Pack running, Pack bureau rangé. Listes complètes par niche gardées dans produits_*.py.

## 14/11/2026 — Lignes 6 à 10 remplacées : brosse soufflante (cheveux), hydropulseur (gencives), diffuseur flamme (air sec), tapis d'acupression (stress), blender portable (alimentation).

## Lignes 6-10 remplacées : un produit par niche donnée par Jairo
6 Rasoir de sûreté zéro déchet (éco-responsable) · 7 Bouillotte rechargeable velours (maison/confort) ·
8 Baguette lumière rouge visage (lumière rouge) · 9 Paille filtrante randonnée (outdoor) · 10 Kit gua sha quartz rose (bien-être).
Lignes 1-5 inchangées. À faire confirmer : minimum 500 pièces pour la baguette, 100 pour le rasoir.

## « S'adapter à la demande »
Chaque produit des lignes 6-10 part maintenant d'une pratique réelle des Français (ligne « DEMANDE » dans l'argument).
Ligne 7 : bouillotte remplacée par le coussin lombaire pour le télétravail (22 % des salariés, DARES 2024).
Rando : 30 millions de randonneurs en 2025 (FFRandonnée).

## « Pas de produits qui font chinois »
Ligne 6 : rasoir Haward laiton noir mat (1600349040668). Ligne 7 : coussin lombaire housse velours WM-08211 (60747546667).
Ligne 9 : gourde filtrante inox 304 (1601125828345) à la place de la paille plastique. Lignes 8 et 10 gardées (pas de version alu < 15 € trouvée pour la baguette ; gua sha déjà en coffret luxe).

## Concept marque Run Club (inspiré de Hustle Wear)
produits_marque_run.py + CONCEPT_MARQUE_RUN_CLUB.md + « Concept marque Run Club - tableau Scutify.xlsx ». Le tableau principal ne change pas.
remplir_modele_exact.py accepte maintenant PRODUITS=module et SORTIE=nom de fichier.

## Tableau principal = marque Run Club
produits.py = Run Club (copie de produits_marque_run). Ancienne version 5 niches premium sauvegardée dans produits_5niches_premium.py / upsells_5niches_premium.py.

## 10 idées = 10 niches différentes
1 Run Club t-shirt à message, 2 Pilates, 3 douche filtrante, 4 tapis souris, 5 rasoir laiton, 6 coussin lombaire, 7 baguette lumière rouge, 8 gourde filtrante inox, 9 gua sha, 10 mini pistolet de massage (récupération). 2e produits : mini reformer, pack running, pack Run Club.

## Lignes 4, 5, 9 remplacées
4 brosse vapeur chat (1601205365476), 5 sachets silicone (1600486657839), 9 masseur cuir chevelu GX-608 (1600955718968).

## Version « parfaite » : 10 idées passées dans la méthode Scutify (14/11/2026)
Source unique des données : dossier.py (fiches complètes : niche, observation, cible, problème, pistes, idée de business,
critères, 4 questions, demande chiffrée avec source, boutique modèle, prix France, fournisseur, points à vérifier).
construire_tableau.py génère produits.py, upsells.py et RECHERCHE_IDEES_METHODE_SCUTIFY.md, et vérifie les règles.
remplir_modele.py : l'onglet « Validation Scutify » est remplacé par « Fiches méthode Scutify » (une fiche par idée) ; mise en page PDF sur 1 page de large.
Inspirations : SmartWorkout (exemple du support), Hearble (2e boutique de Baptiste : appareils auditifs 249 $ au lieu de 3 000-5 000 $), Hustle Wear.
Les 10 : Pilates, blanchiment dentaire PAP, t-shirt Run Club, bracelet acier gravé, pommeau filtrant, gourde filtrante inox (filtre céramique),
coussin lombaire, baguette lumière rouge, micro sans fil, mini pistolet de massage. 2e produits : pack running, pack Run Club, pack télétravail
(le mini reformer est retiré : fiche Alibaba supprimée).
Ordre de travail : python3 construire_tableau.py && python3 remplir_modele_exact.py "$F" && python3 remplir_modele.py

## Marque de bijoux anti-oxydation (14/11/2026)
Demande de Jairo : une marque de vêtements « à problème » est compliquée, faire plutôt une marque de bijoux qui répond à l'oxydation.
Ligne 4 du tableau : « Créoles dorées waterproof » (acier inoxydable doré PVD, 1601031342027, 3,35 $ → 2,88 €, revente 29,90 €, note 8,5)
à la place du bracelet gravé à message. 2e produit ajouté : coffret trio waterproof 59,90 € (créoles + collier cœur 1600374590245
+ jonc 1601828784456 + écrin 1601632875678). Concept complet : CONCEPT_MARQUE_BIJOUX.md (gamme femme + ligne homme, règles DGCCRF/REACH,
« plaqué or » interdit sous 3 microns, pas de « sans nickel » pour le 316L, lancement visé : Saint-Valentin).
Le t-shirt Run Club reste en ligne 3 (idée la plus faible, 7/10).

## Corrections (14/11/2026)
Ligne 3 : t-shirt Run Club → lunch box chauffante (1601609058033, 9,50 $, 34,90 €). Ligne 7 : coussin lombaire → barre lumineuse d'écran
(1601885292435, 10,37 $, 39,90 €, face à BenQ ~139 €). 2e produits : pack running et pack Run Club retirés, pack télétravail → pack bureau du soir
(barre + support portable 1600556043196). Pages de vente 03 et 07 refaites (maquettes_sites).
Écartés après vérification : spray à huile (4 à 15 € en France, pas de marge), brosse électrique (prix > 15 € ou minimum 500), tapis diatomite (5 à 18 € en France).

## Version « critères stricts » (prompt sourcing Scutify) — 14/11/2026
dossier.py = 10 fiches (5 reprises de dossier_precedent.py + 5 nouvelles) : Pilates, créoles, coffret 3 bijoux, chaîne homme,
sac cabine 40×30×20, cubes de compression, gourde isotherme, gourde filtrante, pommeau, lunettes Y2K.
Retirés (électronique ou cosmétique) : blanchiment, lunch box chauffante, barre lumineuse, baguette LED, pistolet de massage.
2e produits : pack voyage 59,90 €, pack famille 3 gourdes gravées 69,90 €. Pages de vente refaites (maquettes_sites, 2 en thème sombre).
Notes : sac cabine 7,25 (pas d'effet waouw, marge < 3 × coût), lunettes 6 (pas de problème réel, saisonnier).

## Gamme cohérente VAURE (14/11/2026)
Demande : cohérence entre tous les produits. dossier.py = 10 produits sport VAURE (kit, bandes tissu, bandes traction, corde, roue abdo,
planche à pompes, bandes de poignets, gourde, sac, serviette). Version 10 niches gardée dans dossier_v3_criteres_stricts.py.
Packs : Home Gym 89,90 €, Salle 79,90 €. Page d'accueil VAURE mise à jour (plus de chaîne).

## Serviette et bandes de poignets remplacées
Ligne 7 : barre de traction de porte (1600346042225, 3,99 $, 34,90 €). Ligne 10 : ceinture de musculation (11000030802889, 6,90 $, 34,90 €). Packs : Home Gym, Salle (sac + gourde + ceinture), Traction (barre + bandes).

## Produits tendance 2026
Planche à pompes → sangles de chevilles (1601651362272) ; sac de sport → support téléphone magnétique (1601358956127). Packs mis à jour.

## Fiches non disponibles en France (3, 6, 9) remplacées
3 : 62078479442 ; 6 : 1601112137291 ; 9 : 1601611499238.

## Test question 4 (30 000 €) appliqué
4 kits OUI (Full Body, Fessiers, Première Traction, Dos & Récup) en lignes 1-4 ; 6 accessoires NON gardés en lignes 5-10 comme compléments. Version précédente : dossier_v4_vaure_accessoires.py.

## 14/11/2026 — Nouvelle analyse USA toutes niches
ANALYSE_10_PRODUITS_USA_GENERAL.md : 1 GO (plaid photo animal 39,90 €, gain 22,74 €), 1 à tester (collier cuir gravé), 8 NON.

## 14/11/2026 — Carte NFC (inspiration ZYKO) passée n° 1
Fournisseur 62022555600 (0,15-0,35 $, min 100). Vendue 29,99 €, gain ~23 €. Correcteur de posture retiré du tableau.

## 14/11/2026 — Suite recherche : plaque NFC avis Google (GO, 1601208042548), médaille NFC animal (à tester, 1600053434071), plaque Spotify (NON)

## 14/11/2026 — Tableau final USA : carte NFC n° 1 + produits d avant (7 verts, traction à tester, kit dos NON). Ancienne version : ANALYSE_USA_GENERAL_v1_animaux_nfc.md

## 14/11/2026 — ANALYSE_PRODUITS_INNOVANTS.md : 10 produits hors du commun ; recommandation kit pochettes verrouillables 39,90 € (gain 22,90 €)

## 14/11/2026 — Coach : pas de produits NFC (trop complexe). Retirés carte, plaque avis, médaille. Kit pochettes = n° 1 partout. Ajoutés bouchons d oreilles (à tester) et protège pare-brise (NON).

## 14/11/2026 — ANALYSE_OBJETS_REINVENTES.md : objets du quotidien réinventés sans appli. GO : pochettes (reco), kit WC lavant 49,90 € (gain 30,60 €).

## 14/11/2026 — ANALYSE_OBJETS_REINVENTES.md version tout vert (10/10). v1 gardée.

## 14/11/2026 — Kit Soirée sans écran amélioré (+ jeu de 150 questions) 49,90 €, gain 31,95 €. Section rétro : écouteurs chromés et argentique 🟡, journal 5 ans NON.

## 14/11/2026 — Nouvelle direction cocooning (ANALYSE_COCOONING.md) : 5 premiers produits, 2 GO, 3 jaunes. En attente de validation de la direction.

## 14/11/2026 — ANALYSE_COCOONING.md : 10 verts toute l annee (bracelets lestés reco). v1 gardée.

## 14/11/2026 — ANALYSE_PINTEREST.md : 10 verts inspirés des tendances Pinterest (cachet de cire, carnet cuir, kits créatifs, Pilates).

## 14/11/2026 — NICHES_PINTEREST.md : 3 niches viables, reco Pilates maison.

## 14/11/2026 — Produit principal changé : Kit Pilates Plus 39,90 € (gain 26,13 €) au lieu des bracelets.

## 14/11/2026 — Tableau Scutify refait : 10 produits Pilates à la maison cohérents (dossier.py). Ancien VAURE : dossier_v5_vaure_kits.py, produits_v10_vaure.py, upsells_v5_vaure.py.

## 14/11/2026 — Tableau Scutify refait : niche Organisation élégante (10 objets, hors sport). Pilates gardé : dossier_v6_pilates.py, upsells_v6_pilates.py, construire_tableau_v6_pilates.py.

## 14/11/2026 — Tableau final : Organisation élégante + sacoche en cuir homme (remplace le coffret entrée).

## 14/11/2026 — Trousse à câbles remplacée par la pochette ordinateur portable (4,20 $, 34,90 €, gain 23,35 €). Pack Voyage -> Pack Nomade.

## 15/11/2026 — 100_IDEES_EFFET_WAOUH.md : 100 idées (non vérifiées), top 15.

## 15/11/2026 — Tableau Scutify : niche Maison (effet waouh). Organisation gardée : dossier_v7_organisation.py, upsells_v7_organisation.py, construire_tableau_v7_organisation.py.

## 15/11/2026 — Tableau Scutify : niche RUNNING (10 équipements, lunettes incluses). Maison gardée : dossier_v8_maison.py, upsells_v8_maison.py, construire_tableau_v8_maison.py.

## 15/11/2026 — Running : ceinture remplacée par le pommeau de douche filtrant en ligne 1 (demande de Jairo).

## 15/11/2026 — Pommeau filtrant : nouveau fournisseur Shenzhen Calux (1601697241736, lien envoyé par Jairo), 7,85 $ → 6,75 €, gain ~25,06 € à 39,90 €.

## 15/11/2026 — Lignes 3-10 revues : bracelets lestés, Kit Pilates Plus, gilet, chaussettes, Kit Fessiers, Kit Pilates Studio, gourde 2 L, pack première course. Niche « Sport et récupération ». Running précédent : dossier_v9_running.py.

## 15/11/2026 — Lignes 3-10 : 8 produits de 8 univers différents (WC lavant, cache-multiprise, étagère invisible, égouttoir doré, sacoche cuir, cachet de cire, classeur budget, punch needle). Version sport : dossier_v10_sport_recup.py.

## 15/11/2026 — Lignes 3-10 « coup de cœur » : lampe dorée sans fil, lampe de chevet induction, applique aimantée, lampe photo, kit WC, sacoche, brosse soufflante, cache-multiprise. Version 8 univers : dossier_v11_8univers.py.

## 15/11/2026 — Lignes 3-10 : accessoires beauté sans cosmétique (bigoudis, brosse soufflante, lisseur sans fil, brosse sonique, taie soie, miroir LED, ponceuse ongles, coffret nuit). Version coup de cœur : dossier_v12_coupdecoeur.py.

## 15/11/2026 — Lignes 3-10 : produits phares des grandes marques e-commerce (Brick NFC, Ridge, Tushy, Stanley, Loop, Theragun, Bala, Bellroy). Version beauté : dossier_v13_beaute.py.

## 15/11/2026 — Lunettes : lien de Jairo (1601961719548, 0,87 $, MOQ 2, fournisseur non vérifié) ; iRun gardé en secours.

## 15/11/2026 — T-shirt type Fincut : 95% coton 5% élasthanne coupe ajustée (1600439850340, 6 $ de 50 à 299, 4,70 $ dès 300) ; 250 g 100% coton (1600928907355, 6,75 $ de 50 à 99, logo dès 50). Fincut : 28 € l unité, packs 25 et 22,25 €/u.

## Étape — 6 produits validés (liens de Jairo)
Validés : pommeau filtrant (1601697241736), t-shirt 250 g (1600928907355), lunettes UV400 (1601961719548).
Nouveaux liens de Jairo, à mettre EN HAUT du tableau :
- Porte-cartes pop-up automatique cuir, TILONSTAR (Guangzhou Taitan, vérifié) 1600929091140 — 4,90 $ (MOQ 1) → 39,90 €, lettre 250 g, gain ≈ 29,70 €
- Sweat à capuche épais 3D relief oversize (Jiangxi Yi Lingzhi, vérifié) 1600347472870 — 9,89 $ (MOQ 50) → 49,90 €, 1 kg, gain ≈ 31,00 €
- T-shirt oversize 240 g (Quanzhou Haixin, NON vérifié) 1601269043057 — 4,46 $ (MOQ 30) → 34,90 €, 500 g, gain ≈ 23,12 €
Refusés : boxers, chaussettes invisibles, polo, sweat 400 g Fuzhou, ceinture sans trous, portefeuille métal, sacoche, casquette.
Reste : 4 produits à trouver.

## Étape — Marque de vêtements « TENUE » (proposition)
Collection : t-shirt 250 g (1600928907355), t-shirt oversize 240 g (1601269043057), sweat épais 3D (1600347472870),
jogging 400 g assorti (1601293233463, 15,80 $ MOQ 50 → 49,90 €, gain ≈ 26,22 €),
chemise Oxford 100 % coton (60597365401, 8,50 $ MOQ 50 → 44,90 €, gain ≈ 29,35 €),
accessoires : porte-cartes pop-up (1600929091140), lunettes UV400. Hors marque : pommeau filtrant.
Packs : ensemble sweat + jogging 89,90 € ; 3 t-shirts 69,90 €. Manque 2 produits (pistes : surchemise, sweat demi-zip).
Photos alicdn bloquées par le réseau (non téléchargées).

## Étape — Marque VAURE, style oversize
Porte-cartes retiré. Chemise Oxford retirée (coupe pas oversize).
Collection : t-shirt oversize 240 g (1601269043057), t-shirt 250 g (1600928907355, coupe droite), sweat à capuche 3D (1600347472870),
sweat zippé boxy (1601590727563, 12,46 $ MOQ 50 → 49,90 €, gain ≈ 29,09 €), sweat col rond 450 g oversize (1600274136737, 11,90 $ MOQ 100 → 44,90 €, gain ≈ 24,73 €),
jogging 400 g jambe large (1601293233463). + pommeau, lunettes = 8. Manque 2 (pistes : t-shirt manches longues oversize, surchemise oversize).

## Étape — VAURE : look net, pas délavé
Règle de Jairo : pas « clochard », pas délavé (pas de vintage wash, acid wash, distressed, bords bruts).
Retirés : sweat zippé 1601590727563 (« Vintage Wash Finish »), jogging 1601293233463 (« Distress », jaune).
Remplacés par : sweat zippé uni 100 % coton oversize 1600947092413 (14,37 $ MOQ 20 → 49,90 €, gain ≈ 27,45 €),
jogging molleton uni coupe ample 1601254248379 (12,35 $ MOQ 50 → 49,90 €, gain ≈ 29,19 €).
Sweat 3D 1600347472870 : « vintage » seulement dans le titre, modèle uni → couleurs unies à commander.

## Étape — VAURE calquée sur la gamme Fear of God Essentials (référence de style et de prix, sans copier nom/logo/design)
Prix France Essentials (Breuninger) : sweat à capuche 139,99 €, t-shirt 71,99 €, manches longues 79,99 €, jogging 119,99 €.
Ajout : t-shirt manches longues col boutonné (henley) 60795328307, 10,50 $ MOQ 100 → 39,90 €, 500 g, gain ≈ 22,78 €.
Écartés : manches longues col montant 11000028283617 (camouflage), manches longues 280 g (acid wash), t-shirt 280 g imprimé.
Total 9/10 (7 vêtements + lunettes + pommeau). 10e à choisir : short en molleton (saisonnier) ou casquette brodée.

## Étape — VAURE sur le modèle On (style sport-chic minimaliste, ensembles assortis)
Prix On France : Club-T 50 €, Club Hoodie 130 €, Focus Tech Hoodie 150 €, Core-T 60 €, Core Shorts 60 €, Trek Pants 140 € (BE), Performance Long-T 90 €.
10e produit : casquette légère (1600612754499, 2,98 $ MOQ 100 → 29,90 €, gain ≈ 21,65 €), équivalent de la casquette légère On.
Liste 10/10 : t-shirt oversize 240 g, t-shirt 250 g, manches longues henley, sweat à capuche, sweat zippé, sweat col rond 450 g, jogging, casquette, lunettes UV400, pommeau filtrant.

## Étape — Vêtements validés par la coach : tableau rempli avec VAURE
dossier.py = 10 fiches VAURE (ancien dossier sauvegardé dans dossier_v14_dtc.py, construire_tableau_v14_dtc.py).
Packs U : Ensemble VAURE 79,90 €, 3 t-shirts oversize 59,90 €, Pack Soleil 54,90 €. Fichiers xlsx régénérés.

## Étape — Lignes 5 à 10 : autres niches (hors VAURE)
1-4 : pommeau, lunettes, t-shirt oversize, t-shirt 250 g. 5-10 : lampe d'écran (1601885292435), planche titane (1601511136490),
moulins gravité ×2 (1600110095572), cubes de compression (1601401536287), fontaine chat inox (1600898536177), support voiture magnétique (1601468984648).
Packs : 3 t-shirts 59,90 €, Pack Cuisine 74,90 €, Pack Route 54,90 €. Version précédente : dossier_v15_vaure_complet.py.
Écartés : rouleau anti-poils et organiseur de coffre (plus chers que le marché), sac cabine (pas de lien et marge < 20 €).

## Étape — Dropshipping (Scutify source) : minimums de commande sans importance
Tableau : 1 pommeau, 2 lunettes, 3 t-shirt oversize, 4 t-shirt 250 g, 5 pot à réserve d'eau (60802490966), 6 cintres velours + cascade (1600222821866),
7 sacs sous vide + pompe (1600116022034), 8 sweat à capuche (1600347472870), 9 jogging (1601254248379), 10 sweat col rond 450 g (1600274136737).
Diffuseur retiré. Packs : 3 t-shirts 59,90 €, Ensemble VAURE 79,90 €, Pack Rangement 54,90 €. Version précédente : dossier_v16_autres_niches.py.

## Étape — Jogging remplacé par le tapis lavable de Jairo (11000039435438)
8,95 $/m² → 100 × 150 cm ≈ 13,43 $ (11,55 €), vendu 49,90 €, colis ~2 kg (10,49 €), gain estimé ≈ 26,36 €.

## Étape — Critères D à I notés honnêtement (tableau _CRIT en fin de dossier.py)
Notes /10 : pommeau, lunettes 6, t-shirt oversize 6,75, t-shirt 250 g 8,25, pot 8,25, cintres 5,25, sous vide 6,75, sweat capuche 4,5, tapis 7, sweat col rond 4,25.

## Étape — Pot : nouveau lien (le 60802490966 ne s'ouvrait pas chez Jairo) ; cintres remplacés
Pot : lot de 3 pots blancs à réserve 1600135015737 (7,99 $ → 39,90 €, ~1 kg, gain ≈ 22,94 €).
Cintres retirés (pas de vrai problème) → Kit 4 stylos pour joints + brosse 1600121068779 (≈1,62 $ → 29,90 €, gain ≈ 22,82 €), réf. Rubson 11,90 € le stylo.
Pack Rangement remplacé par Pack Salle de bain (pommeau + kit joints) 59,90 €.

## Étape — Pot retiré (Jairo : « nul ») → Kit anti-rayures meubles 26 pièces (1600133850172, ≈3,90 $ → 29,90 €, gain ≈ 20,86 €). Kit joints validé.

## Étape — « kit pilote » = Kit Pilates : ligne 5 = Kit Pilates « Reformer à la maison » (1600918081475 + disques 1601519504789, 4,28 $ → 39,90 €),
ligne 6 = coussin d'assise ergonomique (1600948399915, 5,50 $ → 34,90 €). Kits joints et anti-rayures retirés. Pack Bien-être 59,90 €.
Version précédente : dossier_v17_kits_maison.py.

## Étape — Ligne 10 : sweat col rond remplacé par Kit Pilates Studio (cercle 1600060372660 + chaussettes, 5,15 $ → 34,90 €).
Filtre de robinet tenté : 4 annonces Alibaba supprimées (404), abandonné.

## Étape — Ligne 10 : brosse autonettoyante chien et chat (1600880909407, 2,85 $ → 29,90 €, gain ≈ 21,76 €), réf. FURminator 25,99 à 49,99 €.

## Étape — Ligne 10 : filtre à eau pour robinet (1601126424492, kit 3 filtres ≈ 4,50 $ → 29,90 €), réf. Brita On Tap 34,47 à 59,90 €. Brosse animaux retirée.

## Étape — Road Map Scutify étapes 1 à 4 pour les lunettes (artifact https://claude.ai/artifact/9XuksXw1VdXq3LtRWXWdsZ, source lunettes/roadmap_lunettes.html)
Version conseillée : polarisée iRun 1601430271723 (7,48 $ → 34,90 €, gain ≈ 22,60 €). Offres : 1 paire 34,90 €, duo 59,90 €, paire + étui 39,90 €.

## Étape — Produit choisi avec la coach : Kit Pilates « Reformer à la maison ». Image de marque GALBE (pilates/galbe_marque.png).
Symbole = anneau de Pilates en forme de G ; couleurs rose poudré, prune, sauge, blanc lait, framboise. Nom à vérifier à l'INPI.

## Étape — Étude de marché GALBE (étape 02) : https://claude.ai/artifact/LpbZQNai5TDL3heZAQxvzc (source pilates/etude_marche_galbe.html)

## Étape — Couleurs GALBE changées (Jairo) : bleu ciel #BFE4F7, bleu nuit #0E2A3F, vert fluo #2EF27A, blanc, bleu brume #E8F5FC. Ancienne version rose : pilates/galbe_marque_v1_rose.*

## Étape — Marque du kit Pilates renommée VAURE (Jairo) : symbole « teaser » en V, couleurs bleu ciel / bleu nuit / vert fluo. pilates/vaure_pilates_marque.png. GALBE gardé en archive.

## Étape — Couleurs VAURE Pilates : bleu marine #0B1F3A, blanc, vert fluo #2EF27A (bleu ciel retiré). Version précédente : pilates/vaure_pilates_marque_v1_ciel.png

## Étape — Road Map 03 et 04 pour VAURE Pilates : https://claude.ai/artifact/BhcBayiTyHYAntR2kSDtmM (pilates/positionnement_shopify_vaure.html)
Offres : kit 39,90 € (≈26 €), kit + chaussettes 44,90 € (≈30 €), duo 69,90 € (≈50 €), chaussettes après achat 12,90 €.

## Étape — Fichier Scutify « Mes concurrents » rempli pour VAURE Pilates (pilates/Scutify_Mes_concurrents_VAURE_Pilates.xlsx) : 8 concurrents, onglet Votre marque, onglet ajouté SWOT et persona. Visiteurs SimilarWeb à relever par Jairo.

## Étape — Site Shopify : thème non publié « VAURE Pilates – brouillon » (gid 199730561406), copie de « VAURE – version 3 ». Page d'accueil = section sections/vaure-pilates-home.liquid (sans produit, liste d'attente via formulaire client, tag liste-attente-vaure-pilates). Copie locale : pilates/shopify/. theme_bash et theme_screenshot refusés (droits du connecteur) ; écriture via themeFilesUpsert.

## Étape — Brouillon Shopify : menus créés vaure-pilates (Le kit, Le défi 30 jours, FAQ, Liste d'attente → ancres /#vp-...) et vaure-pilates-aide ; header du brouillon = menu Pilates + annonces « Programme vidéo de 30 jours inclus » / « Retours sous 30 jours », pop-up bijoux retirée ; footer = menus Pilates + aide + maison. Choix A/B (bijoux) toujours en attente.

## Étape — Animations ajoutées à la page d'accueil Pilates (tracé du symbole, entrée du hero, apparition au défilement, survols, bouton qui pulse). Fichier envoyé et vérifié (md5 identique). Vidéo : scutify/pilates/shopify/apercu_animations.mp4

## Étape — Refonte complète du design de l'accueil Pilates (Jairo : « fait PowerPoint de 3e ») : hero éditorial + illustration animée, bandeau défilant vert fluo, constat en chiffres, kit en 3 cartes illustrées, frise du défi 30 jours, comparatif avec coches, FAQ en 2 colonnes, promesses, liste d'attente. md5 vérifié sur Shopify.

## Accueil « scrollytelling » (inspiré de la vidéo CLAIR)
- Nouvelle section `sections/vaure-pilates-scroll.liquid` placée en tête de l'accueil (templates/index.json) : silhouette VAURE qui passe d'assise voûtée à la posture du teaser (le V) au défilement, mot géant INACTIVE → ACTIVE, fond gris → bleu marine, 5 phrases, compteur Jour 01 → 30, bouton liste d'attente.
- Réglage `hide_old_hero` (coché) : masque l'ancien bandeau d'ouverture de la section accueil.
- Envoyé sur le thème brouillon 199730561406, sommes MD5 vérifiées (scroll 2ad6a3d0…, index d99e4390…). Rien de publié.
- Aperçus : shopify/apercu_scroll.html, apercu_scroll_telephone.mp4, apercu_scroll_ordinateur.png.

## Vitrine du kit (inspirée de la vidéo KERB)
- Nouvelle section `sections/vaure-pilates-vitrine.liquid` (id #vp-kit) juste après le scroll : le mot géant VAURE avec la barre, les disques et le téléphone glissés entre les lettres, qui flottent ; au toucher, l'élément s'agrandit et une carte « verre dépoli » s'ouvre (texte, 3 points, 39,90 €, liste d'attente), flèches précédent/suivant. Sur téléphone, le détail s'ouvre en plein écran.
- Réglage `hide_old_kit` (coché) : masque l'ancien bloc « Le kit ».
- Envoyé sur le brouillon 199730561406, MD5 vérifiés (vitrine 9f234e91…, index 4dcca8b2…). Aperçus : apercu_accueil_v2.html, apercu_vitrine_telephone.mp4, apercu_vitrine_ordinateur.png.

## Nouveau kit 8 pièces + palette B (crème, chocolat, vert fluo)
- Kit retenu : tapis, petit ballon, cercle, 3 bandes élastiques, brique, 2 sliders, rouleau (couleur chocolat, logo personnalisable) + programme vidéo. L'ancienne barre « Reformer » est abandonnée.
- Palette 60/30/10 : crème #F4ECE2, chocolat #552B1D (texte foncé #2B1710), vert fluo #2EF27A pour les boutons.
- Les 3 sections recolorées et réécrites ; la vitrine présente les 8 pièces (dessins chocolat), 3 dans le mot VAURE.
- Envoyé sur le brouillon 199730561406, MD5 vérifiés : home bc1c6ab8…, scroll c03b1c03…, vitrine 770629ba…, index 4dcca8b2….
- À faire : prix fournisseur du kit (marge), prix de vente 39,90 € à confirmer ; header/footer du thème encore aux anciennes couleurs.

## Accueil en 3D (remplace l'ouverture en silhouette et la vitrine dessinée)
- Retour du client : « pas ouf », cheap, pas assez d'effet waw, pas fluide. Cause : silhouette en bâtons et pièces dessinées.
- Nouvelle section `sections/vaure-pilates-3d.liquid` (three.js 0.160 chargé depuis cdn.jsdelivr.net, rendu WebGL) : les 8 pièces du kit modélisées (matières, reflets, ombres douces), éclatées puis réunies en composition au défilement, étiquettes sur les pièces, 3 messages, bouton liste d'attente. Défilement lissé, 320vh (300vh sur téléphone), blocage natif (sticky). Cadrage automatique : image décalée à droite (ordinateur) ou vers le bas (téléphone).
- Secours : sans WebGL ou avec « réduire les animations », version texte fixe.
- index.json : vaure_3d (hide_old) + vaure_pilates. Les sections scroll et vitrine restent dans le thème mais ne sont plus affichées.
- MD5 vérifiés : 3d 0f85d2c4…, index 13e69350…

## Le vrai logo partout
- `snippets/vaure-logo.liquid` : logo vectoriel (symbole du teaser + point vert fluo + logotype VΛURE dessiné), traits en currentColor.
- `blocks/_header-logo.liquid` (brouillon) : l'en-tête affiche ce logo au lieu de l'image de l'ancienne boutique (vaure-logo-noir.png).
- Section 3D : les textures (tapis, ballon, brique) utilisent les mêmes tracés que le logo.
- MD5 vérifiés : snippet b40b2207…, bloc 4c31d4fa…, 3d 7f754ac0….

## Site pro (en-tête, pied, produit, pages, SEO) + bijoux archivés
- 73 produits bijoux ARCHIVÉS (pas supprimés, réversible). Commande #1001 conservée.
- Brouillon : config/settings_data.json recoloré (6 schémas crème/chocolat/vert fluo, boutons vert fluo), titres en Outfit (outfit_n6). Copie d'origine : shopify/settings_data_origine.json.
- Produit « Kit Pilates VAURE – Le studio à la maison » (gid 16197494309246, handle kit-pilates-vaure) en BROUILLON, 39,90 € provisoire, SEO rempli, gabarit product.vaure → sections/vaure-pilates-produit.liquid.
- Pages réécrites pour le Pilates (en ligne, boutique entière) : Notre histoire, Livraison, Retours, Contact, Questions fréquentes, Utilisation et entretien (ex-Matières et entretien), CGV (mentions légales de l'entreprise conservées). SEO (title/description) posés sur 5 pages.
- Menus : « Journal » retiré de vaure-maison, « Utilisation et entretien » ajouté à vaure-pilates-aide.
- Favicon : shopify/vaure_favicon_512.png à téléverser dans l'éditeur (upload d'image impossible depuis la session).

## Photo du kit sur le site
- Photo retouchée (sans logo, fond crème) envoyée comme fichier du thème : assets/kit-vaure-creme.webp (800 px, MD5 39bf8289… vérifié). Envoi par BASE64 : le 1er essai en 1200 px est arrivé corrompu (MD5 différent), refait en 800 px.
- Fiche produit : la photo remplace le cadre « Photos du coffret très bientôt » tant que le produit n'a pas de média.
- Accueil : nouvelle section `sections/vaure-pilates-coffret.liquid` (photo + 8 pièces + bouton) entre la 3D et le reste ; elle accélère aussi les apparitions des blocs (0,6 s au lieu de 1 s). MD5 vérifiés : coffret 18b343cc…, produit 88a637e0…, index b00e8927….

## Retouches téléphone (section vaure-pilates-retouches, en dernier sur l'accueil)
- Comparatif : sur téléphone, seules les colonnes Studio et VAURE restent (le tableau débordait).
- Défi 30 jours : 2 colonnes compactes sur téléphone.
- Barre collante « Le kit VAURE · Me prévenir » sur téléphone : apparaît après la 3D, disparaît au formulaire de liste d'attente.
- MD5 vérifiés : retouches 9045cd6b…, index 707e0bb6….

## Style plus sportif (retour client : « trop classique »)
- Nouvelle section `sections/vaure-pilates-sport.liquid` (après le coffret) : bandeau vert fluo incliné qui défile, « −95 % » (calcul affiché : 52 × 30 € = 1 560 €/an vs prix du kit ; reste vrai jusqu'à un prix de kit de 78 €), compteurs animés 15 min / 30 jours / 8 pièces / 52 séances par an, barres de répartition du défi (7/30 = 23 %, 9/30 = 30 %).
- Elle passe aussi les titres de l'accueil en Barlow Condensed 800, capitales, accents en italique vert fluo.
- Aucune statistique inventée : uniquement des chiffres calculables.
- MD5 vérifiés : sport 979e233c…, index b32375f2….

## Page « Le défi 30 jours »
- Page /pages/le-defi-30-jours (gid 711051411838), gabarit page.defi → sections/vaure-pilates-defi.liquid : en-tête noir sportif, frise des 30 jours en 4 couleurs, 4 phases (n° en relief, texte, accessoires, 4 mouvements Pilates réels avec jours), bloc « Et après le jour 30 ? », note sécurité. SEO rempli.
- Menu principal : « Le défi 30 jours » pointe vers la page, « FAQ » vers /pages/questions-frequentes. Annonce du bandeau du haut → la page.
- MD5 vérifiés : defi 1a9f032b…, page.defi cd17293d….

## E-mails (étape 05 de la Road Map)
- scutify/pilates/emails/emails_vaure.md : 5 e-mails prêts à coller (bienvenue liste d'attente, J-3, lancement, séance de la semaine, demande d'avis J+14) + mise en place dans Shopify Email / application d'avis. Les automatisations ne se créent pas par l'API : à faire par le client.
- email_bienvenue.html + .png : maquette de l'e-mail de bienvenue aux couleurs VAURE (logo vectoriel, titre condensé, bloc chiffres, bouton fluo).

## Séances quotidiennes après le défi (demande client)
- Formulation partout : « le défi de 30 jours, puis une séance chaque jour, toute l'année » (1 an, jamais « à vie » ni « illimité »).
- Mis à jour : 3D (msg final), fiche produit (puce + FAQ), page défi (« Et après le jour 30 ? »), bande chiffres (52 → 365 séances du jour par an, bandeau « Une séance par jour »), description du produit, page FAQ, résumé de la page défi, e-mails (e-mail 4 devient le programme de la semaine, 1 seul e-mail le lundi avec 7 séances).
- MD5 vérifiés : 3d 36e2b19b…, produit de4e1c5e…, defi 60020687…, sport 495e296d….

## Prototype séance avec silhouette + kit
- scutify/pilates/demo_seance/seance_silhouette.html (+ .mp4 39 s, format téléphone 9:16) : écran de séance « Jour 15 · Bas du corps », silhouette VAURE (membres épais à bouts ronds, chignon vert fluo), 3 exercices avec le kit : pont fessier + bande, squat + bande, genoux à la poitrine sur sliders. Mouvements calculés (pieds posés, genoux dans le bon sens), consignes de respiration, compteur de répétitions, temps restant, barre de progression, étapes.
- Sert de base pour produire les séances du jour sans tournage (bibliothèque d'exercices + voix off).
- Version « femme illustrée » (inspirée des applis de fitness, sans copier leur design) : demo_seance/seance_illustree.html + .mp4. Peau, cheveux bruns avec queue de cheval et élastique vert fluo, brassière vert fluo, legging chocolat, chaussettes crème ; membres effilés ; flèche verte dans le sens du mouvement ; écran : barre segmentée en haut, compteur de répétitions géant dans un bloc chocolat incliné, temps restant, pause.

### Démo séance illustrée : étape « Prépare ton matériel » (18/11)
- `scutify/pilates/demo_seance/seance_illustree.html` + `.mp4` (60 s) + `_apercu.png`.
- Avant chaque exercice (7 s) : carte « Prépare ton matériel » avec le nom et l'icône de l'accessoire, 4 étapes de mise en place qui apparaissent une par une, l'accessoire qui s'allume sur l'illustration, un compte à rebours et le bouton « Je suis prête → ».
- Bouton « Minuteur | À ton rythme » : le minuteur lance l'exercice tout seul ; « à ton rythme » attend que la cliente appuie sur « Je suis prête ».
- Bande forte en marron foncé (#534032) pour la distinguer de la moyenne (taupe #997b63).
- Pas de validation par une prof (décision de Jairo) : on garde uniquement des mouvements classiques et sûrs, chacun avec une version plus facile, et la note de sécurité (avis d'un professionnel de santé en cas de grossesse, douleur ou problème de dos).

### Espace « Mes séances » : les 30 jours + onglet Musique (18/11)
- `scutify/pilates/espace_seances/index.html` : appli web (téléphone).
  - Onglet Séances : progression, séance du jour, grille 30 jours (couleur par phase), fiche du jour (matériel à sortir, plan, durée calculée ≈ 14-15 min).
  - Lecteur : 18 exercices animés (illustration), « Prépare ton matériel » avant chaque nouvel exercice avec version plus facile, rappel court entre les tours, vrai choix Minuteur / À ton rythme (bouton « Fini »), pause, passer, fin de séance qui coche le jour (mémorisé sur le téléphone).
  - Programme : échauffement respiration + mouvements de la phase (rappels des phases précédentes si besoin) + retour au calme sur le rouleau ; jour 30 = séance du jour 1.
  - Onglet Musique : on colle un lien Spotify, Deezer, Apple Music ou YouTube → lecteur intégré qui reste chargé pendant toute la séance (bouton « Musique » dans le lecteur). Sans compte connecté, certaines plateformes ne jouent que des extraits. Lecture réelle non testable ici (Spotify/Deezer bloqués dans l'environnement de travail).
  - Sliders : « au sol, hors du tapis, pour qu'ils glissent ».
- Page défi (brouillon 199730561406) alignée sur l'appli : MD5 da138be8… vérifié. Rien de publié.
- Plus tard : connexion Spotify par compte (nécessite une appli développeur Spotify + Premium), playlists VAURE à créer par Jairo, hébergement de l'espace derrière le compte client.

### « Ma silhouette » : chacune se reconnaît (18/11)
- Espace séances : au premier lancement, fiche « Elle te ressemble » ; ensuite bouton « Ma silhouette » en haut de l'accueil.
- Choix : 6 couleurs de peau, 6 coiffures (queue de cheval, chignon, afro, tresse, courts, foulard de sport), 5 couleurs de cheveux, 3 morphologies (fine, moyenne, ronde). Mémorisé sur le téléphone ; la silhouette choisie fait tous les exercices.
- Tenue VAURE identique pour toutes (brassière fluo, legging chocolat) : c'est la signature de la marque.
- Aperçus : apercu_silhouette_choix.png, apercu_silhouettes.png.
- Menu déroulant « Menu » (en haut à droite de l'accueil, avec la mini-silhouette) : Ma silhouette, Ma musique, Mode de séance (bascule Minuteur / À ton rythme), Recommencer le défi (avec confirmation), Le site VAURE. Aperçu : apercu_menu.png.

### « Les exercices » dans le menu du site (19/11)
- Menu déroulant in-app retiré (demande de Jairo) : « Ma silhouette » reste un bouton dans l'appli.
- Appli mise sur le thème brouillon 199730561406 : templates/page.seances.liquid (layout none, plein écran, logo = retour au site, MD5 16d61d24…), assets/vaure-seances.css (0786279d…), assets/vaure-seances.js (0997efc6…). Copies dans pilates/shopify/.
- Page « Les exercices » /pages/les-exercices (gid 711062716798, gabarit seances, noindex).
- Menu vaure-pilates : Le kit · Le défi 30 jours · Les exercices · FAQ · Liste d'attente.
- Rien de publié. Plus tard : réserver la page aux clientes (compte client) ou garder le jour 1 en accès libre comme démonstration.

### Amélioration du site : textes vrais + section « Les exercices » (19/11)
- Corrigé (faux par rapport au kit réel) : « barre démontable », « disques de glisse », « filmé par une coach diplômée », « programme vidéo », « plus tonique et plus droite », « sentir la différence », « Reformer », « au prix d'une seule séance » (39,90 € > 35 €) → remplacés par les vraies pièces et « exercices guidés ».
- Fichiers (brouillon 199730561406, MD5 vérifiés) : home 82167597…, 3d 9198d0ce…, coffret d58c8d6e…, produit d0d6a643… (lien « les essayer ici »), page.seances 8b076c2c… (correctif écran étroit < 380 px).
- Nouvelle section accueil `vaure-pilates-appli` (3fa9a24e…) après le coffret : « Chaque séance, guidée pas à pas », 4 points, musique, bouton « Essayer les exercices », téléphone avec l'appli en direct (iframe /pages/les-exercices). index.json 18b93081….
- Page FAQ et description du produit : « programme vidéo » → « exercices guidés ».
- Couleur bleu marine du dessin d'accueil remplacée par le chocolat. Rien de publié.

### Silhouettes redessinées (19/11)
- Dessin organique : contours lissés (courbes), cuisses et mollets galbés, vrai buste (taille, hanches, poitrine), brassière à encolure arrondie avec bretelle, legging taille haute, mains et pieds, reflet de lumière ; tête avec œil, sourcil, oreille, menton, coupe de cheveux en volume ; queue de cheval ne passe plus sous le tapis.
- Mêmes choix (6 peaux, 6 coiffures dont foulard, 5 couleurs, 3 morphologies). Aperçu : espace_seances/apercu_silhouettes_v2.png.
- Thème brouillon : assets/vaure-seances.js MD5 bf3e2e83… vérifié (oreille, bretelle, bouche retouchées). Rien de publié.

### Silhouettes v3 + teaser vidéo (19/11)
- Silhouettes : ombrage (volume) sur membres et buste, bande fluo sur le côté du legging, joue, cils, ombre au sol. Envoyé sur le brouillon (assets/vaure-seances.js, MD5 local a65e46fc…) ; la vérification MD5 côté Shopify n'a pas pu être faite (refusée).
- `video_promo/vaure_teaser.mp4` (15 s, 1080×1920, 30 i/s, sans son) dans le style « lancement produit » de la vidéo de référence de Jairo : faisceau de lumière, textes qui sortent du flou, carte en verre 3D, tunnel des vrais écrans de l'appli, jauge Jour 1 → Jour 30, « 15 minutes par jour », logo puis flash crème « Le défi 30 jours · Bientôt disponible · vaure.fr ». Aucune marque ni logo tiers. Source : video_promo/promo.html (renderAt(t)).
- Son : à ajouter directement dans TikTok/Instagram (musique de la bibliothèque de l'appli, droits gérés par la plateforme).
- Teaser v2 (`video_promo/vaure_teaser_v2.mp4`, source promo2.html) : plus aucun fondu entre scènes, tout s'enchaîne comme la vidéo de référence (fond à taches de lumière mobiles, mots qui sortent du flou un par un, icône qui écarte les mots puis s'envole sur la carte, carte qui traverse la caméra, écrans qui arrivent des 4 bords, plongée dans un écran, écran qui glisse et laisse la jauge Jour 1 → 30 s'étirer, faisceau sur le symbole, transition en pixels vers le crème).
- Silhouettes v3 vérifiées sur Shopify : assets/vaure-seances.js MD5 a65e46fc… OK.

### Section « film » sur l'accueil (19/11)
- `sections/vaure-pilates-film.liquid` (MD5 93b41beb…), placée après le coffret (index.json b1eca68b…). Brouillon 199730561406, rien de publié.
- Le teaser v2 joué au défilement (scène collée à l'écran sur 520vh ordi / 440vh téléphone, lissé) : mots qui sortent du flou, symbole qui écarte les mots puis atterrit sur la carte en verre, carte qui traverse la caméra, tunnel de cartes d'exercices (vraies silhouettes dessinées par le navigateur avec le moteur de l'appli : pont, squat, teaser, pike, 4 morphologies/coiffures), plongée dans une carte, jauge Jour 1 → 30, « 15 minutes par jour », symbole, transition en pixels → « Le défi 30 jours » + bouton « Être prévenue du lancement ».
- Mouvement réduit (prefers-reduced-motion) : affichage fixe de la fin. Aperçus : apercu_film_mobile.png, apercu_film_fin.png.

### Thème publié par Jairo + transitions entre sections (19/11)
- Jairo a publié « VAURE Pilates – brouillon » (199730561406, maintenant MAIN). Le connecteur interdit d'écrire dans le thème en ligne → copie créée : « VAURE Pilates – transitions » (gid 199815266686, non publié). Toute nouvelle modif se fait sur cette copie, puis Jairo la publie.
- Nouvelle section `vaure-pilates-liens.liquid` (MD5 9029ac4e…), dernière de l'accueil (index.json 1b8a0d64…) : chaque section monte comme une carte arrondie qui s'élargit (clip-path), la précédente s'assombrit (voile), titres mot par mot qui sortent du flou, listes/chiffres/images qui montent en cascade. Rien si mouvement réduit. Aperçu : apercu_transitions.png.

### Logo Instagram (19/11)
- `pilates/logo_insta/` : 5 photos de profil 1080×1080 (PNG + SVG), symbole centré pour le cercle Instagram : chocolat (recommandé), crème, nuit, fluo, logo complet. Aperçu en cercle : apercu_cercle.png. Retour de Jairo sur le site : début correct, « à partir de la vidéo c'est génial ».

### Photos IA de Jairo intégrées (19/11)
- Jairo a publié « VAURE Pilates – transitions » (199815266686 = MAIN). Nouvelle copie de travail : « VAURE Pilates – photos » (gid 199816577406, non publiée). MD5 vérifiés : ambiance b7b6d914…, coffret a0e485ac…, produit a8b7f203…, index.json 82f389d8….
- Photos (générées avec ChatGPT, optimisées en WebP) : `pilates/photos_site/` → vaure-kit-vue-dessus.webp (coffret + fiche produit), vaure-pont-salon.webp (nouvelle section « ambiance » + fiche), vaure-bandes.webp (fiche). Le site les appelle par leur nom via `file_url` : Jairo doit les déposer dans Shopify > Contenu > Fichiers avec ces noms exacts, sinon images cassées.
- Nouvelle section `vaure-pilates-ambiance.liquid` entre le film et la section exercices : « Ton salon devient ton studio », photo du salon en léger zoom au défilement (ordi : texte à gauche sur chocolat, photo à droite ; téléphone : photo plein écran, texte en bas).
- La fenêtre d'envoi de fichiers (upload_file) a été refusée → dépôt manuel par Jairo.

## Section « Elle te ressemble » (accueil)
- sections/vaure-pilates-toutes.liquid (md5 473ec2d6…) : 3 cartes photo (squat bande moyenne, planche avant-bras, mountain climber sliders), défilement horizontal sur mobile, 3 colonnes décalées sur ordinateur.
- index.json (41c79926…) : vaure_toutes inséré après vaure_ambiance. Envoyé sur le thème 199816577406 « VAURE Pilates – photos » (non publié).
- Photos à téléverser dans Contenu > Fichiers : vaure-squat-bande.webp, vaure-planche-foulard.webp, vaure-sliders-genoux.webp.
- vaure-cercle-a-refaire.webp NON utilisée : le cercle n'est pas serré entre les genoux.

## Photos pièce par pièce
- coffret (md5 4ee3afde…) : bande « Pièce par pièce » avec 5 photos (vaure-tapis, vaure-cercle, vaure-ballon, vaure-brique-sliders, vaure-rouleau-dos .webp, 900x1125).
- produit (30ccfa9f…) : galerie de secours à 4 miniatures (pont, bandes, cercle, brique-sliders), recadrées en 4:5.
- Envoyé sur le thème 199816577406 (non publié). Les sliders du kit sont ovales : la photo du mountain climber les montre ronds, c'est à refaire un jour.

## Le produit correspond partout aux vraies photos
- 3D d'accueil (md5 99523459…) : sliders ovales, cercle fin avec poignées plates en suédine, ballon uni brillant, brique crème unie, tapis uni (logos retirés), rouleau court à reliefs.
- Appli : exercice « Retour au calme » refait, avec le rouleau en travers sous le haut du dos, une nouvelle icône et de nouvelles consignes.
  - Les fichiers locaux sont à jour.
  - Sur Shopify, assets/vaure-seances.js n'a PAS été réenvoyé : il est trop gros pour l'envoi, et theme_bash est refusé faute de permissions.
  - À la place, assets/vaure-rouleau.js (c83f11e5…) applique le correctif ; il est chargé après vaure-seances.js dans page.seances (7210e448…).
  - Si on réenvoie un jour le vaure-seances.js complet, le correctif devient inutile.
- produit (6d8772ec…) : carte « Le rouleau » corrigée.

## Silhouettes v2
- espace_seances/silhouette_v2.js remplace drawBody : corps plus pleins (buste, épaules arrondies, mollets), tête plus grande, cou court.
- Tenue chocolat comme sur les photos (brassière foncée, legging chocolat, liserés fluo, chaussettes blanches), visage épuré, articulations lissées.
- Ajoutée en fin d'index.html. Sur Shopify, elle est ajoutée au bout de assets/vaure-rouleau.js (af5fdb23…), déjà chargé par page.seances.
- Le film d'accueil (vaure-pilates-film) a sa propre copie du dessin, encore à l'ancienne version.
- photos_site/PROMPTS_EXERCICES.md : prompts pour 18 vraies photos d'exercices, en option.

## Vraies photos dans l'appli
- espace_seances/photos_exercices.js, aussi ajouté au bout de assets/vaure-rouleau.js (b041f204…) : la photo remplace le dessin pendant l'exercice. Si la photo est absente ou ne charge pas, le dessin reste.
- Photos branchées : pont, squat, planche, rouleau (CDN Shopify .../files/ + nom du fichier, donc à téléverser).
- Les 14 autres exercices attendent leurs photos : prompts dans photos_site/PROMPTS_EXERCICES.md. Pour en ajouter une : une ligne dans PH {id:[fichier, cadrage, ratio]}.

## Pousser à l'inscription (liste d'attente)
- sections/vaure-pilates-cta.liquid (0a07b80a…), en dernier dans index.json (8965a74b…).
- Une barre fixe en bas de l'écran, « Le kit VAURE · 39,90 € · Être prévenue », apparaît après le kit 3D. Elle se cache quand le formulaire est visible et en bas de page.
- La même section enrichit le bloc #vp-attente par script, sans réenvoyer la grosse section home :
  - ajoute la photo du kit et le prix dans le surtitre ;
  - ajoute 3 assurances vraies : prévenue en premier, exercices déjà gratuits, désinscription en un clic ;
  - ajoute un lien « commence le jour 1 » après l'inscription.
- Prix vérifié : le produit kit-pilates-vaure est à 39,90 €, encore en brouillon (DRAFT).

## Ouverture en photos (remplace le kit 3D)
- sections/vaure-pilates-3d.liquid (md5 3bbda3de…, nom de schéma « VAURE – ouverture », 25 caractères max) : plus de three.js.
- 3 vraies photos en fondu enchaîné au défilement, avec un léger zoom, synchronisées avec les 3 textes : pont-salon, puis kit vue de dessus, puis squat-bande.
- Une pastille en bas à gauche de la photo change avec chaque étape.
- Ordinateur : texte à gauche, photo à droite. Téléphone : texte en haut, photo en bas.
- Mouvement réduit : version fixe. Même id #vp-kit et classe .v3, donc la barre d'action continue de fonctionner.

## Accueil épuré (doublons retirés)
- index.json (ce6dfe79…) : section ambiance retirée, car elle doublait l'ouverture.
- cta (b90c1078…) masque en CSS les autres doublons :
  - .vsb, la 2e barre collante de « retouches » ;
  - le bandeau défilant et les 4 chiffres de « sport », ainsi que les barres 23 % ;
  - .pain et .compare dans home ;
  - le bloc photo et liste du coffret, pour ne garder que « Pièce par pièce ».
- Nouvel ordre : ouverture → pièce par pièce → film → elle te ressemble → appli → −95 % → défi 30 jours → FAQ → liste d'attente.

## Leviers repérés chez une marque qui vend bien (Milia Matcha), appliqués sans copier
- Leur site n'est pas accessible d'ici (DNS bloqué). Leviers repérés par recherche web :
  - barre d'annonce ;
  - livraison offerte dès un montant ;
  - packs et accessoires ;
  - abonnement avec remise ;
  - histoire de la fondatrice ;
  - carte cadeau ;
  - don à une association ;
  - « de retour en stock ».
- Fait : sections/vaure-pilates-annonce.liquid (0809a770…), placée en tête d'index.json (5d6a3441…). Bandeau défilant avec 4 infos vraies : lancement, exercices gratuits, retours 30 jours, 39,90 € une fois.
- En attente de décisions de Jairo : seuil de livraison offerte, pack, carte cadeau, vraie histoire de la fondatrice.

## Inspiré des mécaniques de vente de Milia Matcha (analysé avec Playwright, sans rien copier)
- Hôtes miliamatcha.com et www.miliamatcha.com ajoutés à l'environnement réseau, avec l'accord de Jairo.
- toutes (57dcbfc8…) : mosaïque 2 colonnes (téléphone) ou 3 (ordinateur) de 6 photos lifestyle, avec une pastille par photo.
  - Attention au bug corrigé : la classe d'apparition « in » entrait en collision avec .vto .in (padding). Elle s'appelle maintenant « vis ».
- produit (fce61300…), dans la zone d'achat :
  - avantages courts en 2 colonnes ;
  - prix dans le bouton (« Ajouter au panier · 39,90 € ») ;
  - bandeau défilant de réassurance ;
  - section « 3 étapes. 15 minutes. ».
- Pas d'avis, pas de compteur de clients : ce serait faux.

## Moins « site IA / dropshipping »
- annonce (d39d6283…) : une seule phrase fixe, plus de défilement.
- produit (d2be7f78…) :
  - bandeau défilant retiré ;
  - les 3 cases « paiement sécurisé / livraison suivie » remplacées par une ligne discrète ;
  - puces fluo remplacées par de petits tirets.
  - Il reste du CSS .vpp-tick mort : il ne sert plus, on peut le retirer.
- toutes (9fb63ecf…) : légendes de la mosaïque en texte simple, sans pastille ni point vert ; coins moins arrondis.
- cta (f0727770…) : le bloc « −95 % » (sport) est masqué et le constat .pain (25–35 € la séance) est réaffiché ; tirets au lieu des points verts.
- Produit renommé « Le kit VAURE » (au lieu de « Kit Pilates VAURE – Le studio à la maison »). Handle inchangé : kit-pilates-vaure.

## Page « Pourquoi VAURE » (/pages/notre-histoire, gid 710130893182)
- Réécrite à la 1re personne, signée « Léo, fondateur de VAURE » (prénom d'emprunt choisi à la demande du fondateur). Seul fait réel connu : il aime le sport. Rien d'autre d'inventé : ni date, ni anecdote, ni chiffre.
- Le texte présente le sport et la régularité, le prix et les horaires du studio, puis le kit et les exercices guidés. La liste « Ce que je te promets » est conservée.
- Correction au passage : « programme vidéo » devient « exercices guidés » (ce sont des animations, pas des vidéos).
- Menu vaure-pilates : ajout de « Pourquoi VAURE » entre « Les exercices » et « FAQ ». Les menus sont communs à tous les thèmes : c'est donc visible tout de suite sur le site en ligne.
- Détails validés par le fondateur (réponse « Voilà c bien » à l'exemple proposé) : muscu depuis des années ; Pilates découvert en cherchant un sport complet à faire chez soi.

## Site plus concret : « Une séance, minute par minute »
- sections/vaure-pilates-seance.liquid (54e2e167…), placée après vaure_appli dans index.json (819faf13…).
- Onglets Jour 1 / 10 / 18 / 25. Les données viennent de buildDay() dans l'appli : exercices, matériel, nombre de tours, temps d'effort.
- 12 min 30 d'effort, 14 min en tout avec les préparations.
- À faire si Jairo fournit les infos du fournisseur : fiche technique avec dimensions et matières (tapis, cercle, ballon, bandes, brique, sliders, rouleau).

## Accueil avec un fil logique
- Ordre : annonce → ouverture (promesse) → constat (prix et horaires du studio) → pièce par pièce (le kit) → appli → film → séance type → défi 30 jours → mosaïque « pour toutes » → FAQ → liste d'attente.
- index.json (3255f30c…) : appli placée avant film.
- cta (bcca65e6…) : un script déplace .pain juste après .v3, et .prog juste après .vse.
  - Chaque bloc est enveloppé dans un div qui reprend les classes de .vp (dont vp-js), pour garder les styles.
  - Testé sur une maquette (Playwright).

## Inspiré de makemymask.co (analysé avec Playwright ; hôtes ajoutés au réseau)
- Ce qu'ils font : produit et prix tout de suite, bouton direct, fondatrice experte, protocole en étapes, diagnostic, beaucoup d'avis.
- sections/vaure-pilates-offre.liquid (6fb834c2…) : carte produit avec photo, titre et prix lus dans all_products['kit-pilates-vaure'] (39,90 € par défaut), 3 chiffres clés et un bouton.
  - Le bouton passe tout seul à « Je veux le kit · prix » vers la fiche produit quand le produit est actif et disponible.
- sections/vaure-pilates-fondateur.liquid (525ada27…) : citation de Léo sur fond chocolat, lien vers /pages/notre-histoire.
- index.json (fd91d8a3…) : annonce → ouverture → [constat] → pièce par pièce → OFFRE → appli → film → séance → [défi] → mosaïque → FONDATEUR → FAQ → liste d'attente.
- cta (0d8f5388…) : photo du kit retirée du bloc liste d'attente, pour ne pas la montrer une 3e fois.

## Animations demandées (1 et 3), plus une
- seance (9289a9e5…) : la barre de temps se remplit segment par segment et les durées comptent jusqu'à leur valeur. Ça se joue à l'apparition et à chaque changement d'onglet.
- cta (eff87d47…) :
  - profondeur au survol des photos (mosaïque, pièce par pièce, offre) ; uniquement avec une souris, et désactivé si mouvement réduit ;
  - les chiffres 8 · 30 · 15 de l'offre comptent à l'apparition.
- Testé avec Playwright : compteurs 0,0,0 → 8,30,15, transform appliqué au survol, aucune erreur JS.

## « Ton niveau en 3 questions » (inspiré du diagnostic de makemymask)
- sections/vaure-pilates-niveau.liquid (472e33e9…), placée après vaure_toutes dans index.json (8837acb6…).
- Les 3 questions : sport actuel, Pilates déjà pratiqué, objectif.
- Niveau = Q1+Q2 : 0–1 débutante, 2–3 bases, 4 confirmée. Chaque résultat donne :
  - le jour de départ (1, ou 8 pour une confirmée) ;
  - la bande (légère, moyenne, ou forte pour le squat), cohérente avec les consignes de l'appli ;
  - la version de l'exercice ;
  - les jours qui correspondent à l'objectif (8–14 gainage, 15–21 bas du corps).
- Mention de sécurité incluse. Testé avec Playwright, aucune erreur.

## Photos d'exercices générées (Canva)
- Règle de l'outil : le prompt doit être écrit par l'utilisateur, mot pour mot. Jairo copie-colle donc le prompt, puis je génère.
- Le connecteur ne renvoie qu'une miniature de 200 px (l'original fait 2496×1664). Jairo télécharge depuis Canva et m'envoie le fichier ou une capture.
- Cercle : media Canva MAHboCBmNcE. Recadré depuis sa capture : photos_site/vaure-ex-cercle.webp (1090×722).
- Branché dans PH (cercle) dans photos_exercices.js, index.html et assets/vaure-rouleau.js (3fee58d0…).
- Jairo doit téléverser vaure-ex-cercle.webp dans Shopify Fichiers.

## Clarté / identité / conversion (principe Apple, Nike, Coca-Cola)
- cta (86af0707…) :
  - chaque bloc se termine par une action (.vnext) : constat → « Découvrir le kit » ; pièces → « Voir le kit et son prix » ; défi → bouton principal + « Commencer le jour 1 » ; mosaïque → « Trouver mon niveau » ; fondateur → bouton principal + « Lire l'histoire » ; FAQ → bouton principal + « Poser une autre question ».
  - Bouton principal : « Être prévenue du lancement » tant que le produit n'est pas disponible, puis « Je veux le kit · prix » automatiquement (all_products['kit-pilates-vaure']).
  - Liste d'attente, titre identitaire : « Deviens celle qui tient son rendez-vous. »
  - Le test de niveau reçoit l'id #vp-niveau.
- Idée unique de la marque : la régularité. 15 minutes par jour, chez toi.

## Relecture de l'accueil complet (maquette locale de toutes les sections, Playwright)
- theme_screenshot et la vitrine sont inaccessibles d'ici : connecteur sans permission, proxy en 403.
- cta (52bf18ea…) :
  - une seule typo de titres : Barlow Condensed en majuscules, appliquée aussi à offre, séance, niveau et « pièce par pièce » ;
  - l'italique du hero passe en chocolat (le fluo sur crème se lisait mal) ;
  - dégradé sous les légendes de la mosaïque ;
  - .promises masqué (réassurance en double, avec « paiement sécurisé ») ;
  - mise en page des assurances de la liste d'attente corrigée.

## Inspiration réseaux sociaux
- cta (55178f0f…) : « Pièce par pièce » en stories façon Instagram sur téléphone (≤ 900 px).
  - Cartes à 84 % de largeur, barres de progression en haut, passage automatique toutes les 3,6 s quand la section est visible.
  - Toucher à droite ou à gauche pour avancer ou reculer ; pause pendant le glissé ; aucun mouvement si l'animation est réduite.
- Correction ordinateur : les boutons de la FAQ prennent toute la largeur de la grille.
- Relecture ordinateur de chaque bloc : rien d'autre à signaler.
- produit (e0616908…) : titres h1/h2 en Barlow Condensed majuscules, comme sur l'accueil.

## Direction premium (« ça fait boutique à 17 € »)
- Titres en serif Fraunces (poids 400, italique em #7a4a35 ; #d9c6b5 sur fonds sombres) sur tout l'accueil et la fiche produit.
- Boutons chocolat pleins, angles 4px, plus de lueur fluo ; crème sur les sections sombres. Barre collante plus discrète (8px).
- Angles doux 6px partout (photos, cartes, quiz, FAQ). Repères/puces chocolat au lieu du fluo (appli, défi, film).
- Fiche produit : ticker retiré, puces en 2 colonnes, prix dans le bouton, bloc « 3 étapes. 15 minutes. », ligne de note sobre à la place des encadrés.
- Fichiers : sections/vaure-pilates-cta.liquid (d91a7866…), sections/vaure-pilates-produit.liquid (e265e14c…) — envoyés et vérifiés sur le thème non publié 199816577406.

## Titres qui ne disaient rien
- Coffret : « Pièce par pièce. Même chocolat, même crème. » → « Pièce par pièce. À quoi sert chacune. » + légendes réécrites pour dire l'usage de chaque pièce.
- Mosaïque : « Toutes différentes. Même kit. » → « Pour tous les corps. Chaque mouvement s'adapte. »

## Nettoyage des restes « bijoux » + réglages globaux du thème (thème 199816577406)
- snippets/vaure-extras.liquid : « Retirer ce bijou » → « Retirer cet article » ; version imprimable « VAURE – le Pilates à la maison » ;
  le message après inscription n'annonce plus le code VAURE10 (code réservé aux bijoux) → « C'est noté : tu seras prévenue en premier du lancement » ;
  messages au tutoiement ; bouton mode sombre retiré ; or #B08D57 → chocolat ; boutons flottants remontés quand la barre d'achat est visible ;
  sur l'accueil, le bandeau d'annonce du thème est masqué (on garde celui du lancement).
- snippets/vaure-theme-init.liquid : plus de mode sombre automatique (cassait les sections claires) ; titres du thème en Fraunces.
- config/settings_data.json : boutons principaux chocolat (plus de vert fluo) dans panier/contact/pages, angles 4–6 px, titres produits et boutons sans majuscules.
- sections/header-group.json : « Programme vidéo de 30 jours inclus » (faux : pas de vidéo) → « Le défi 30 jours guidé, inclus avec le kit ».
- Restent dans le thème mais NON affichés (aucun render) : vaure-popup (−10 % bijoux), vaure-black-friday (bijoux). À supprimer un jour.

## Google / onglet + pages (restes bijoux et infos fausses)
- snippets/meta-tags.liquid (md5 1747e240…) : titre de l'accueil « VAURE – Bijoux en acier faits pour durer » → « VAURE – Le Pilates à la maison : le kit et le défi 30 jours » ;
  description de l'accueil (et de toute page qui retomberait sur la description bijoux de la boutique) → texte du kit ; balise description toujours remplie.
- Produit : description SEO « programme vidéo » → « exercices guidés ».
- Pages : CGV « programme vidéo » → « programme d'exercices guidés » ; Pourquoi VAURE : phrase « chocolat et crème » remplacée, lien kit → /#vp-offre ;
  Suivre ma commande : « 11 à 21 jours » (ancien délai bijoux, non vérifié) retiré, renvoi vers Livraison, tutoiement ;
  Questions fréquentes : « Des accessoires se trouvent pas cher » → « On trouve des accessoires moins chers ailleurs. Pourquoi VAURE ? ».
- Vérifié : aucun produit actif (pas de bijoux visibles), menus utilisés = vaure-pilates / vaure-pilates-aide / vaure-maison (propres).
- Reste : la description de la boutique (Préférences Shopify) parle encore de bijoux → à changer par Jairo dans Boutique en ligne > Préférences. Même question FAQ sur l'accueil (vaure-pilates-home.liquid) à reformuler au prochain envoi.

## De la vie, sans effet « IA » (vaure-pilates-cta.liquid, md5 0000e87e…)
- Bandeau « Aujourd'hui, <vraie date> » juste après l'ouverture : séance du jour 1 réelle (respiration, bascule du bassin, enroulé de colonne, retour au calme · 14 min) + bouton « La faire maintenant ».
- Grain argentique léger sur les photos (mosaïque, pièces, offre, ouverture). Légendes de la mosaïque en écriture manuscrite (Caveat), légèrement penchées.
- Photos qui « respirent » (léger dézoom) en entrant à l'écran. Repères de l'ouverture en chocolat (plus de fluo).
- FAQ accueil : question reformulée en JS (« On trouve des accessoires moins chers ailleurs. Pourquoi VAURE ? »).
- Photos Pilates TOUJOURS absentes de Shopify Fichiers : envoi bloqué côté Claude (sortie de fichiers), Jairo doit les téléverser (12 fichiers envoyés en pièce jointe).

## Couverture « VAURE » façon magazine (EN ATTENTE, pas encore envoyée sur Shopify)
- sections/vaure-pilates-couverture.liquid (md5 cbf95ede…) : grand mot VAURE découpé dans une photo (background-clip:text), fond beige à grain, « Le kit Pilates / Respire · Gaine · Aligne / 8 pièces + le défi 30 jours guidé ».
- templates/index.json : section ajoutée après l'annonce (local seulement).
- Jairo veut le fond beige + studio avec vue montagnes (référence Instagram, non réutilisable : droits). Prompt Canva donné ; attendre sa capture, recadrer, remplacer vaure-pont-salon.webp dans la couverture, puis envoyer section + index.json.

## Plan d'amélioration exécuté (selon Scutify + Enora)
- Accueil raccourci : sections film (lourde) et sport (masquée) retirées de index.json (md5 da6a7579…). Couverture « VAURE » envoyée sur le thème mais PAS dans l'ordre (attend la photo montagnes).
- vaure-pilates-cta.liquid (md5 8192a5c4…) envoyé : ambiance beige clair (annonce, appli, défi, fondateur) + bloc « Ce que ça change » avec les 4 bénéfices émotionnels (méthode Scutify) après le constat.
- branding/Calcul_marge_VAURE.xlsx : calculateur de marge (kit 31 € + tapis + emballage + envoi + pub + frais + cotisations) sur 5 prix. Exemple (tapis 8, emballage 3, envoi 6, pub 12) : perte à 39,90 €, équilibre vers 70 €.
- Médiateur de la consommation : obligatoire même en micro-entreprise ; choisir un médiateur référencé CECMC (ex. CM2C, Médicys), signer, puis l'indiquer dans les CGV.
- Non supprimés : snippets vaure-popup / vaure-black-friday (non affichés ; suppression risquée sans vérifier tous les templates).

## Direction « montagne » choisie par Jairo (hiver : neige, silence, blanc opaque, cocooning / été : hauteur, air pur) — kit marron/beige
- Couverture VAURE en ligne (md5 4e2a9665…) : lettres remplies d'un paysage de montagnes dessiné (brume, crêtes beige → bois), fond blanc neige #F6F3EE, phrase « Le calme d'un matin en montagne, dans ton salon. ». À remplacer par la vraie photo (prompt Canva donné) quand Jairo l'envoie.
- Nouvelle section vaure-pilates-chiffres (md5 6f66913a…), chargée après la barre d'action : crête de montagne en séparateur + 3 chiffres sourcés (91 % / 48 % FFEPGV×Ipsos déc. 2024 ; 20 % des femmes SPF 2021) qui comptent à l'écran + « Pourquoi le Pilates ? muscles profonds, centre, posture ».
- index.json (md5 0e408008…) : couverture après l'annonce, chiffres en fin (inséré par JS après les 4 bénéfices).
- Barre flottante conservée (Jairo l'aime).
- Couverture retirée de l'accueil (index.json md5 2174e0c5…) : sans vraie photo elle faisait vide. À remettre avec une photo libre de droits (Unsplash/Pexels) : Pilates au premier plan, montagnes derrière.
- Ressenti de marque : phrases sensorielles au-dessus des 4 bénéfices (vaure-pilates-chiffres md5 04f1412a…). Planche de tournage (branding/Planche_de_tournage_VAURE.pdf, 10 photos liées aux émotions) et onglet « Ressenti de marque » dans Livrables_branding_VAURE.xlsx.
- Refus de prendre des photos Pinterest (même modifiées) : droits d'auteur. Solutions : photos de Jairo avec le vrai kit ou Unsplash/Pexels.
- « Les gens ne lisent pas » (Enora) : 4 repères + bouton dès l'ouverture (8 pièces · défi 30 jours · 15 min/jour · 39,90 €), paragraphes longs masqués (appli, mosaïque, séance, bénéfices). chiffres md5 81e7ee1b…
- Fiche produit (local, md5 11cd54ec…) : tons neige/brume, bloc des 4 bénéfices avec ressenti, textes des cartes masqués. PAS encore envoyée sur Shopify (attend le « go »).
- Photos de Jairo (générées sur ChatGPT par lui) : vaure-silhouette-rideau.webp (couverture VAURE + bénéfice Liberté) et vaure-fierte-epaule.webp (bénéfice Fierté). Code en ligne (chiffres md5 c46041f4…, couverture e13f3068…, couverture remise dans l'accueil). Images à téléverser par Jairo dans Contenu > Fichiers avec ces noms exacts ; sans elles, les cartes n'affichent pas d'image et les lettres VAURE restent marron.
- Photo vaure-apaisement-tapis.webp (retouchée : recadrage mains/jambes, moins orange, grain) ajoutée au bénéfice Apaisement (chiffres md5 f07f6031…). À téléverser par Jairo.
- Photo vaure-confiance-dos.webp (nuque/épaule de dos, légèrement désaturée + grain) dans le bénéfice Confiance (chiffres md5 358f3afc…). Les 4 bénéfices ont une photo. À téléverser par Jairo.
- Une seule ouverture : section 3d (Tout le studio) retirée de l'accueil ; couverture VAURE + 4 repères + bouton ; le coffret (photo du kit + contenu) réaffiché juste après ; constat, 4 bénéfices et chiffres replacés juste après le kit (JS dans vaure-pilates-chiffres md5 8425197f…). index.json md5 6752e741…

## « Grande marque », pas mono-produit dropshipping (sans mentir : pas de « suisse », pas de faux produits)
- Journal : 8 anciens articles bijoux dépubliés (réversible). 3 vrais articles Pilates publiés par « Léo » : debuter-pilates-maison, accessoires-pilates, 15-minutes-par-jour (sources OMS / SPF citées).
- Menu principal vaure-pilates : Le kit · La méthode · Les exercices · Le journal · La maison VAURE · Aide.
- Accueil : bloc « Le journal — Comprendre avant de bouger » (3 articles numérotés N°01-03) avant la citation du fondateur (chiffres md5 899d077a…).

## Logo final : piste D « vaure. » (validée par Jairo)
- Une ligne = crête de montagne + femme en pont (tête = point doré). Fichiers : scutify/pilates/branding/logo_D/ (empilé, horizontal, symbole, icônes, jingle 16:9 / 9:16).
- En ligne sur le thème : snippets/vaure-logo.liquid (md5 d75e3706…, en-tête, ancien logo à point fluo remplacé), favicon SVG + police Inter Tight dans vaure-theme-init (68185c3d…).
- Accueil : couverture refaite (18c37bc7…) — règle « 1 phrase forte + 1 bouton » : ligne animée (allongée → pont → montagne), « Ton studio de Pilates, à la maison. », 4 repères + bouton, photo silhouette.
- Ouverture minimaliste rejetée par Jairo (« je préférais au début ») : couverture remise à la version grand VAURE + silhouette (md5 e13f3068…). Le logo « vaure. » reste dans l'en-tête et le favicon.

## Sourcing Scutify (fiches produits)
- `scutify/pilates/sourcing/Fiches_sourcing_Scutify_VAURE.xlsx` : 19 fiches (1 produit = 1 onglet) prêtes à copier dans le formulaire https://www.scutify.app/demande-sourcing?origine=accompagnement (champs : nom, email, nom du produit, lien, pays FR, image, commentaire ≤ 300 caractères).
- 8 pièces du kit + 11 nouveaux produits (serviette reformer, tubes 11 pièces, haltères néoprène, anneau lesté, chaussettes antidérapantes, barre portable, ballon 65 cm, planche 6-en-1, sac tapis, bracelets lestés, bande longue).
- Non envoyé : nom et email à remplir par Jairo ; liens issus de la recherche Alibaba, non ouverts un par un.
- Restyle « pro » façon CAVATTI : maquette locale en cours, rien d'envoyé au thème.
- Fiches mises à jour : nom « Jairo d'Avico », coloris demandés beige ou marron. Les 19 formulaires ont été remplis dans le navigateur sans les envoyer ; aperçu dans `sourcing/Apercu_19_formulaires_Scutify.pdf`. L'envoi attend l'adresse email exacte.
- Dropshipping (pas de minimum) : commentaires réécrits (prix à l'unité, frais et délai d'envoi en France ; beige ou marron, sinon le plus clair). Toujours pas envoyé : email manquant.
- 29/11 : demandes 1 à 5 envoyées à Scutify (kit 14 pièces, cercle, bandes tissu, tapis TPE, rouleau EVA). Scutify bloque après 5 demandes par email : « Trop de demandes récentes avec cet email — réessaie demain ». Reste 6 à 19, à envoyer 5 par jour (email de Jairo : ne pas l'écrire dans le dépôt).
- Confirmations des demandes 1 à 5 : `sourcing/Confirmations_Scutify_1-5.pdf`.

## 30/11 — Site « pro, cocooning, moderne épuré » + boutique multi-produits (thème non publié 199816577406)
- Photos : les 16 photos sont maintenant DANS le thème (assets/, envoyées depuis GitHub) → `asset_url` partout. Plus besoin que Jairo les téléverse.
- Envoi des fichiers au thème : themeFilesUpsert type URL (raw GitHub du commit). Attention : en cas d'erreur de réglage, l'envoi URL échoue sans message → vérifier le checksum.
- Palette : blanc chaud #F8F4EE / noir chaud #1E1712 (70 %), cacao #3A2820 (20 %), bronze #B08657 (10 %). Polices : Inter Tight (titres, logo) + Inter (textes). Couleurs du thème surchargées dans snippets/vaure-theme-init.liquid.
- Logo : « VAURE » seul en capitales espacées (le symbole ligne/montagne retiré, jugé « ne veut rien dire »). Favicon : cercle fin (le cercle de Pilates) + V.
- Accueil : ouverture sombre (grand VAURE rempli de la photo, lumière chaude qui respire, 3 produits qui flottent), bande de mots, 4 garanties vraies, nouvelle section « La collection » (vaure-pilates-boutique : kit 39,90 € + tapis, cercle, ballon, bandes, brique/sliders, rouleau « prix dévoilé au lancement », filtres, cœur « envies », liste « bientôt »). Doublons du kit masqués (rangée pièce par pièce, offre).
- Constat et FAQ réparés (la grille .grid du thème Horizon cassait la mise en page → classe vg2).
- Menu : « Le kit » → « La boutique » (/#vp-boutique). Bandeau : « La collection VAURE arrive bientôt » / « Exercices guidés offerts ». Titre SEO accueil : accessoires de Pilates.
- Pages : exercices et défi (vert fluo → bronze), journal (texte bijoux retiré), 404 (bijoux + t-shirts de démo retirés).
- 30/11 : PLUS DE KIT (décision Jairo) : carte kit, filtre « Le kit », coffret, offre, ligne « 39,90 € » du constat, puces et boutons « kit » retirés ou remplacés par « la collection ». Produits vendus à l'unité.
- 30/11 10 h : demande 6 (brique EVA) envoyée. 7 à 10 refusées (limite 5 / 24 h glissantes) → reprogrammées le 30/11 à 20 h.
- Pages Notre histoire et Questions fréquentes réécrites sans kit (vente à l'unité, « Je dois tout acheter ? Non »). Défi : « tous tes accessoires ».
- Leçons vidéo pricing (Matteo Courquin) appliquées à la collection : boutons explicites « Recevoir l'alerte par e-mail », tapis mis en avant « Pour bien débuter » (pas de faux « plus populaire »), tableau « Quel accessoire pour quoi ? », réassurance vraie sous le tableau. Non applicable : prix en gros (pas encore connus), mensuel/annuel, avis (aucun vrai avis).
- Typo en contraste (reel Coach Tijoux) : titres Inter Tight 700, 2e partie <em> en 300 bronze ; ouverture « Le Pilates à la maison » 800 + phrase en 300. Toujours 2 polices (Enora).
- branding/typo_instagram/ : 3 posts modèles (photo, conseil, chiffre) avec la paire Inter Tight 800 + 300, planche + PNG.
- 30/11 « trop IA » → version normale : ouverture = photo (pont dans le salon) + titre + phrase + 2 boutons, garanties simples ; plus de lettres géantes, halo, cartes flottantes, bande qui défile ; titres d'une couleur ; accueil réduit (retirés : coffret, offre, appli, séance, mosaïque, test niveau, retouches, liens).
- Carnet VAURE (idée reel POMA, mise en page portfolio) : section vaure-pilates-carnet après la collection, 3 doubles pages 01/02/03, grandes photos, sans animation.
- 30/11 Coaching mis de côté (Jairo : « déjà vendre le produit ») : textes exercices/défi retirés de l'ouverture, collection, carnet, annonce, bénéfices (réécrits produit), FAQ, inscription ; défi, séance du jour et comparatif masqués ; bandeau du haut sans exercices ; menu sans La méthode / Les exercices. Les pages exercices et défi existent toujours (non liées).
- 30/11 « ça donne pas envie, il faut confiance et sympa » : ouverture chaleureuse (« Ton coin Pilates, à la maison », pastille « La collection arrive bientôt », 2 boutons, 3 garanties cochées vertes, note « Pas besoin de grand espace » sur la photo) ; fonds crème/sable, blocs Léo et inscription en clair, boutons chocolat arrondis, photos arrondies.
- 30/11 « trop IA, froid, sec ; les produits dès le début = dropshipping » : la marque d'abord. Ouverture = grande photo (silhouette) + « Un moment pour toi, chez toi. » + lien histoire. Ordre : ouverture → mot de Léo → dans la vraie vie → bénéfices/chiffres → Nos essentiels (produits) → FAQ/inscription. Bloc prix du studio masqué. Cause principale « IA » = photos générées : il faut de vraies photos (Jairo, Unsplash/Pexels) — récupération Unsplash refusée côté Claude.
- Ouverture affinée : zoom très lent sur la photo, texte qui apparaît en douceur, libellé « Pilates à la maison », repères « 15 minutes · Un tapis · Ton salon », dégradé pour la lecture, bandeau du haut en sable, barre flottante cachée tant qu'on est sur la photo.
- 30/11 20 h : demandes 7 à 10 envoyées et confirmées (petit ballon, sliders, serviette reformer, élastiques à tubes). Confirmations 6 à 10 : sourcing/Confirmations_Scutify_6-10.pdf. Reste 11 à 19.
- Logo : le E de VAURE remplacé par 3 traits horizontaux (demande Jairo), snippets/vaure-logo.liquid.
- Logo : trait du milieu du E plus court (36 au lieu de 50). Tout le site dans le style du logo : titres en capitales espacées, repères = 3 traits, boutons droits en capitales, photos et cartes à angles droits, favicon 3 traits.
- 01/12 Logo officiel : branding/logo_officiel_VAURE/ (SVG en contours + PNG, icône E 3 traits, favicon, profil Instagram, planche, LISEZ-MOI). Site : vaure-logo.liquid en contours (plus de police à charger), favicon = icône E 3 traits.
- 01/12 19 h 23 : demande 11 (haltères) envoyée et confirmée. 12 à 15 programmées à 20 h 15, 16 à 19 le 2/12 vers 20 h 25.
- 01/12 20 h 15 : demandes 12 à 15 envoyées et confirmées. Confirmations 11 à 15 : sourcing/Confirmations_Scutify_11-15.pdf. Reste 16 à 19 (2/12 20 h 25).
- 02/12 Retour Scutify reçu (7 produits, prix TTC livrés, valables jusqu'au 15/12, délai 6-12 j) : kit beige 10 pièces 457,84 € (à clarifier : 1 ou 10 kits), cercle 22,02, bandes 17,92, brique 14,72, ballon 12,68, sliders 13,61, tubes 23,88. Couleurs vives sauf le kit beige. Analyse + prix proposés : sourcing/Analyse_retour_Scutify_02-12.xlsx (le PDF Scutify n'est pas dans le dépôt : il contient des infos personnelles).
- 02/12 20 h 25 : demandes 16 à 19 envoyées et confirmées → les 19 demandes Scutify sont parties. Confirmations : sourcing/Confirmations_Scutify_16-19.pdf.
- 03/12 Site d'un élève Scutify (neymogaming.com) analysé : repris la mécanique « Notre histoire » en blocs alternés photo/texte (pas ses prix barrés, ni ses % sans source, ni ses avis). Nouvelle section vaure-pilates-histoire + templates/page.histoire.json, page notre-histoire passée sur ce modèle.
- 02/12 Reel « 20 signes d'un site fait par l'IA » : retirés flèches, points séparateurs, sous-titres/pastilles, fond crème (blanc), cartes et bordures colorées, mots « simple »/« vrai », numéros 01-04, phrases courtes, apparitions au défilement, grain sur photos, icône verte. Chiffres gardés (sourcés).
- 04/12 Fiches produits Shopify créées en BROUILLON (invisibles) avec photo, description, SEO : tapis, cercle, petit ballon, 3 bandes, brique, sliders, rouleau. Prix et coûts saisis selon le retour Scutify (cercle 44,90/22,02 ; ballon 24,90/12,68 ; bandes 34,90/17,92 ; brique 29,90/14,72 ; sliders 26,90/13,61). Tapis et rouleau : pas de prix (en attente de Scutify, tag a-verifier-scutify). Le brouillon « Le kit VAURE » existait déjà.
- 05/12 Retours Scutify 03 et 04/12 analysés (tapis 36,23 ; rouleau 21,26 ; serviette 20,99 ; chaussettes 11,80 ; anneau lesté 46,00 ; barre 32,11 ; ballon 65 cm 25,16 ; haltères 1 kg 37,38). Verdict par produit : sourcing/Analyse_retours_Scutify.xlsx (onglet « Les 15 produits »).
- 06/12 Décision Jairo : on prend le KIT CHOCOLAT 8 pièces (≈31 € à reconfirmer, tapis inclus ou non à vérifier) vendu 49,90 €. Shopify : brouillon « Le kit VAURE » à 49,90 €, coût 31 €, photo, contenu. Site : section collection = bloc kit 49,90 € + « Ce qu'il y a dedans » (cartes « Dans le kit », tapis retiré), barre flottante « Le kit VAURE, 49,90 € », bouton d'ouverture « Voir le kit ».
- 06/12 Version « très propre, sans image » + couleur Pantone 2027 Aqua Splash (14-4812, ~#85CED1) : ouverture typographique sur fond aqua, aucune image (accueil, kit, bénéfices, Notre histoire), carnet photo retiré de l'accueil, kit en panneau aqua clair, contenu en liste nette.
- 06/12 Charte VAURE (Aqua Splash) : branding/charte_2027/charte_VAURE.png/.pdf/.html — logo, 5 couleurs (Aqua Splash #85CED1, aqua clair #E8F6F6, chocolat #1E1712, blanc, gris chaud #4C4540), titres Inter Tight 500 capitales espacées, texte Inter 400, exemples, règles.
- 06/12 Logo : Jairo aime le E mais « ça ne va pas avec le reste » → V, A, U, R redessinés avec la même règle que le E (trait de même épaisseur, bouts coupés net). 4 propositions : branding/logo_officiel_VAURE/logo_geometrique_propositions.png (générateur generer_logo_geometrique.py). Attente du choix.
- 06/12 Jairo : « tout le texte comme le E » → logo tout en traits séparés (A fin, B normal, C E aqua) + comparaison avec lettres reliées : branding/logo_officiel_VAURE/logo_tout_en_traits.png. Attente du choix.
- 06/12 100 variantes du logo (V/A/U/R/E reliés ou en traits, épaisseurs, espacements, E aqua) : branding/logo_officiel_VAURE/100_logos/ (4 planches PNG + PDF, numéros 1 à 100, paramètres dans logos100.json). Attente du choix de Jairo.
- 06/12 LOGO FINAL = n° 1 des 100 + barre du A décollée des jambes (comme le E) : branding/logo_officiel_VAURE/final_n1/ (SVG chocolat/blanc/noir/aqua, PNG, icône Instagram, favicon, présentation, LISEZ-MOI). Site : snippets/vaure-logo.liquid + favicon dans vaure-theme-init. Charte mise à jour (branding/charte_2027).
- 06/12 4 bénéfices émotionnels (méthode Scutify 4 étapes) pour le kit chocolat 49,90 € : branding/4_benefices_emotionnels_kit_VAURE.docx (prix du studio, horaires, bazar d'accessoires, peur de débuter).
- 06/12 Bénéfices réécrits « moins IA » (ton parlé, détails concrets) dans le docx.

## 06/12 – PowerPoint des 4 bénéfices émotionnels
- `scutify/pilates/branding/VAURE_4_benefices_emotionnels.pptx` (7 diapos, aqua #85CED1 + chocolat, logo final n°1) : couverture, les 4 phrases, 1 diapo par bénéfice (situation / émotion / produit / phrase), règles suivies. Généré par `generer_powerpoint_benefices.js` (pptxgenjs).
- Correctif : les PNG `vaure-logo-chocolat.png` et `vaure-logo-blanc.png` (final_n1) étaient rognés en haut et en bas ; refaits en 2400×576.
- Jairo : « on n'a pas encore créé de logo, prends juste la couleur ». Logo retiré du PowerPoint, remplacé par le nom VAURE en texte simple (couleurs inchangées). Le logo reste dans le dossier branding et sur le thème (non publié) en attendant.
- Site aussi : `snippets/vaure-logo.liquid` affiche maintenant le nom VAURE en texte (Inter Tight 500, capitales espacées), plus de logo dessiné. Favicon = simple rond aqua #85CED1 (dans vaure-theme-init).
- Correction (Jairo : « reviens comme avant, je parle du fichier ») : site remis comme avant (logo n°1 + favicon E). Dans le PowerPoint seulement, plus aucune marque VAURE (ni logo ni nom en titre/pied de page), juste les couleurs.
- Jairo (photo de la fiche Scutify) : « aucun nom de marque, juste tu réponds 4 fois à ça ». Nouveau fichier `scutify/pilates/branding/4_benefices_emotionnels.pptx` (5 diapos : couverture + 1 diapo par bénéfice reprenant mot pour mot les questions Étape 1 à 4 de la fiche, avec la réponse). Aucun « VAURE » nulle part. L'ancien VAURE_4_benefices_emotionnels.pptx est supprimé. Script : generer_4_benefices.js.
- Réponses simplifiées (version courte validée par Jairo) mises dans 4_benefices_emotionnels.pptx, titres « Bénéfice 1 » à « Bénéfice 4 ».
- Relecture selon la fiche Scutify : étape 3 = le PRODUIT (le kit et ses pièces nommées), étape 4 = situation + émotion + produit en une phrase « de magasin ». Réponses corrigées dans 4_benefices_emotionnels.pptx (toujours sans nom de marque).

## 06/12 – Fichier complet des livrables d'Énora (séance branding du 27/11)
- Jairo a envoyé les fiches Scutify « Branding » et « Bénéfices émotionnels » + les notes Gemini de la séance du 27/11 : « fais tout ce qu'a demandé Énora ».
- `scutify/pilates/branding/Branding_livrables_Enora.pptx` (15 diapos, aqua) : liste d'Énora avec état, qui on est (cible, valeurs, personnalité, ton, unicité), forces = arguments directs, SWOT, 4 bénéfices émotionnels, 4 fonctionnels (avec « à vérifier »), 4 statistiques sourcées, concurrents (graphique des prix), 3 noms .com, 3 logos (n°1, 8, 9), 3 palettes, 2 typographies (Inter Tight / Inter), questionnaire (13 questions mises à jour pour le kit sans programme), ce qu'il reste à faire pour Jairo.
- Mis à jour pour l'offre actuelle : kit chocolat 8 accessoires à 49,90 €, sans tapis ni défi 30 jours.
- Non revérifié : disponibilité des .com (réseau bloque RDAP/whois) → reste « libres le 29/11, à revérifier GoDaddy + INPI ».
- Script + images : `branding/livrables_enora/`.
- Version propre à envoyer à Énora : branding/Branding_Jairo_pour_Enora.pptx + .pdf (écrite à la 1re personne par Jairo, sommaire au lieu de la liste « toi », plus de notes « Énora : », prochaines étapes). Script : livrables_enora/generer_version_enora.js.
- 06/12 « Fais tout » : capture refyn.png faite (branding/concurrents_captures/). Bloqués : autres sites concurrents, INPI et RDAP (hôtes ajoutés à l'environnement avec accord, mais l'accès a ensuite été refusé par le contrôle de sécurité de la session) ; Gmail sans permission (pas d'envoi à Énora, pas de recherche de son adresse) ; Google Forms impossible sans connecteur. Texte du mail et étapes Google Forms donnés à Jairo.
- 06/12 (Jairo a débloqué l'accès) : captures de 5 sites concurrents (refyn, gaia-core, osmose, fitcore, betterme) dans branding/concurrents_captures/ ; Nature & Découvertes (404) et Decathlon (anti-robot) écartés. Les 3 .com vérifiés libres le 06/12 (registre Verisign : 404), vaure.com pris. INPI : bloqué par Cloudflare (anti-robot), non contourné → Jairo cherche lui-même sur data.inpi.fr.
- Document pour Énora : diapo 10 « Leurs sites en un coup d'œil » ajoutée (16 diapos), sommaire à jour.
- Étude de marché (Scutify_Mes_concurrents_VAURE_Pilates.xlsx) mise à jour à l'offre actuelle (kit chocolat 49,90 €, sans tapis ni défi).
- Dossier à envoyer : branding/Dossier_Enora/ + Dossier_Enora.zip (PDF, pptx, étude de marché, questionnaire à copier dans Google Forms, mail, captures, 3 logos).
- Jairo : « pas 3 logos, 3 noms différents » → diapo « 3 logos, 3 noms » : VAURE (Pilates), VAURIVA (même dessin à traits fins), STUDIO GALBE (GALBE en Inter Tight 300 + E à 3 traits, STUDIO au-dessus). Dossier_Enora (Logos/, PDF, pptx) et zip mis à jour.
- 07/12 Jairo : « les 3 logos doivent être différents » → 3 styles : VAURE géométrique traits fins ; vauriva minuscules Inter 600 + anneau de Pilates aqua ; Studio Galbe monogramme SG dans un rond + Caladea (empattements) + « Pilates à la maison ». Script livrables_enora/names3b.js. Dossier et zip à jour.
- 07/12 « faut faire beaucoup mieux » pour les 2 autres : Vauriva = symbole aqua d'une femme en teaser (posture en V) + « vauriva » Inter Display 500 ; Studio Galbe = rond fin avec deux courbes de taille (galbe) + GALBE en Caladea capitales espacées + « STUDIO » entre deux filets. Script livrables_enora/names3c.js.
- 08/12 motionsites.ai regardé (hôte ajouté à l'environnement) : bibliothèque payante de prompts/code de landing pages animées (surtout SaaS, tech, 3D, fonds sombres). Catégorie Health & wellness vide, 2 modèles boutique. Licence : utilisable dans ses propres sites si acheté, interdit de revendre/partager le code et d'aspirer le site (donc pas de copie automatique). Avis : style « très IA » que Jairo a rejeté ; ne garder que des mécaniques (vidéo en fond de couverture, grand titre qui apparaît en douceur, bandeau défilant).

## 08/12 — Site « vivant » (Jairo : « là c'est trop mort »)
- `sections/vaure-pilates-couverture.liquid` réécrite : fond aqua qui respire (3 taches floues animées), 4 accessoires dessinés au trait qui flottent + suivent la souris et le défilement, titre qui monte mot par mot, boutons avec remplissage au survol, repère « Défiler », bandeau chocolat qui défile avec des faits vrais (8 accessoires, couleur chocolat, 49,90 €, pas d'abonnement).
- `snippets/vaure-anime.liquid` (nouveau, appelé à la fin de `vaure-theme-init`) : apparition douce au défilement (classes vaz/vaz-on, pas bloquées par la règle 140), barre de lecture aqua en haut, ombre de l'en-tête au défilement, petites montées au survol, halo aqua qui respire sur le kit, prix qui compte jusqu'à 49,90 €. Rien n'est caché si le JS ne charge pas ; tout s'arrête avec « réduire les animations ». En bas de page tout s'affiche quoi qu'il arrive.
- Correctif : espaces entre les mots du titre (marge par mot).
- Envoyé sur le thème non publié 199816577406, md5 vérifiés. Mécaniques inspirées de motionsites.ai, aucun code ni visuel copié.

## 08/12 (suite) — « Très vivant »
- Couverture : taches aqua plus amples et plus rapides, accessoires qui se dessinent au trait à l'ouverture, 2 petites formes en plus, lumière blanche qui suit la souris, mots du titre qui sortent du flou, texte qui s'éloigne au défilement.
- `vaure-anime.liquid`, 2e couche : chaque titre h2 monte mot par mot, la citation de Léo s'allume mot après mot pendant la lecture, photos du kit qui s'ouvrent en rideau + zoom, trait aqua qui se trace sous les sections, grande bande « Un moment pour toi · Chez toi · Quand tu veux » qui glisse avec le défilement avant l'inscription, bandeau chocolat qui penche selon la vitesse, halo aqua + point qui suivent la souris (grossit sur les liens), cartes qui s'inclinent en 3D, boutons aimantés. Souris uniquement pour halo/inclinaison/aimant ; tout coupé avec « réduire les animations ».

## 08/12 — Images du kit à créer (Jairo : « pour le moment met pas d'image, prends le kit et crée de nouvelles images, donne-moi le prompt et le kit »)
- Rien de changé sur le site.
- `pilates/images_a_creer/` (+ .zip) : kit_reference/ (kit complet sans tapis + 6 découpes : ballon, cercle, 3 bandes, brique, sliders, rouleau, tirées de kit_vaure_sans_logo_fond_blanc.jpg) et PROMPTS_images_kit.txt (bloc commun anti « look IA », sans logo ni tapis chocolat, + 10 prompts : vue du dessus, fond aqua, salon, femme avec cercle, bandes, ballon, brique+sliders, rouleau, séance finie, kit rangé).

## 08/12 — Lien couleurs du kit ↔ site (Jairo : « fait le site et le lien entre les couleurs et le site »)
- Pas de photo sur l'accueil (elles étaient déjà toutes cachées).
- Nouvelle section `sections/vaure-pilates-couleurs.liquid` (après la boutique dans index.json) : « Les couleurs du kit sont celles du site. » 6 bandes de couleur (chocolat, chocolat foncé, taupe, lin, crème, aqua), chacune avec les pièces qui la portent dessinées au trait et où on la retrouve sur le site ; elles montent en rideau, les dessins se tracent, s'élargissent au survol ; sur téléphone, bandes horizontales.
- Nouveau `snippets/vaure-couleurs.liquid` (rendu à la fin de vaure-anime) : boutons et bandeau = chocolat #5B2E1C, barre du kit = #513D2F, petits titres taupe (#85694F lisible), bordures lin #D1C8BB, fonds crème #EFE3D3 / #F7F1E8 en alternance, trait des sections taupe → aqua.
- Teintes relevées sur le visuel IA du kit : à ajuster à la réception de l'échantillon.
- 08/12 : Jairo « tu fais n'importe quoi » → section « Les couleurs du kit » retirée de l'accueil (fichier gardé, plus affiché). Le site garde seulement les couleurs du kit (snippet vaure-couleurs).

## 08/12 — « Ok fait le site » : pages intérieures au niveau de l'accueil
- Nouveau `snippets/vaure-pages.liquid` (rendu à la fin de vaure-anime ; pas sur l'accueil, la fiche produit ni « Notre histoire ») : bandeau aqua vivant en haut de chaque page (petit titre de rubrique, h1 déplacé dedans et qui monte mot par mot, taches qui bougent, cercle/ballon/bande qui se dessinent et flottent) ; textes en Inter 17px chocolat, h2 Inter Tight majuscules numérotés 01, 02… avec trait aqua ; liens chocolat soulignés aqua ; accordéons ; cartes du journal (bord lin, trait aqua au survol) ; formulaire de contact (focus aqua, bouton chocolat) ; boutique vide (« Aucun produit trouvé ») remplacée par « Le kit arrive bientôt. 49,90 € » + les 6 types d'accessoires + boutons Être prévenue / Voir le kit.
- Page Shopify « Utilisation et entretien » : partie « Le tapis » retirée (pas dans le kit), « échauffement du programme » → « quelques minutes d'échauffement ».
- À noter : vieilles pages bijoux encore dans Shopify (a-propos, faq, a-offrir, coffret, huiles-d-olives, mentions-legales « culinary consulting »), non liées au menu.
- Retouches : cadre double du journal retiré, « Produits » → « La boutique », page Contact sans « le programme ».
- 08/12 « Go » : pages bijoux déjà en brouillon (rien à faire). « 14 jours pour changer d'avis » → « 30 jours » (boutique ×2 + bandeau header-group), aligné sur CGV/Retours (30 j). CGV §2 : phrase « programme d'exercices guidés inclus » remplacée (pas de programme).
- 08/12 « continue sur le site » : « Notre histoire » animée sur place (son bandeau .vhs .top reçoit la classe vph : taches, accessoires au trait, titre mot par mot ; bulles renommées .vb pour ne pas toucher .vhs .bl) ; boutons du thème (panier vide, 404) et boutons de fin d'histoire en chocolat ; bandeau d'annonce du haut des pages en chocolat/crème (vaure-couleurs). Note : la fiche /products/kit-vaure n'existe pas encore (404) — le produit sera à créer au lancement.

## 08/12 — Fiche produit du kit réécrite (`sections/vaure-pilates-produit.liquid`, template product.vaure)
- Avant : bouton vert fluo, police Outfit, photo avec tapis, « défi 30 jours », « programme », « appli », « 8 pièces dont le tapis » → tout faux par rapport à l'offre actuelle.
- Maintenant : panneau aqua où ballon, cercle, 3 bandes, brique, sliders, rouleau se dessinent au trait et flottent (les vraies photos du produit s'afficheront à la place quand elles seront ajoutées dans Shopify) ; titre mot par mot ; 49,90 € « une seule fois, pas d'abonnement » ; liste du kit ; bouton chocolat (Ajouter au panier si dispo, sinon « Être prévenue du lancement ») ; Paiement sécurisé / 30 jours / Livraison suivie ; « Ce qu'il y a dedans » (6 cartes, tailles de l'accueil) ; « Ce que ça change » (4 bénéfices émotionnels Scutify) ; « Avant de commander » (dont « Le tapis est inclus ? Non ») ; encadré sécurité.
- Bandeau de l'accueil : « 8 accessoires assortis » → « Tous les accessoires assortis ».
- ⚠️ Compte du kit : ballon + cercle + 3 bandes + brique + 2 sliders + rouleau = 9 objets, mais les docs disent « 8 accessoires/pièces » (accueil vaure-pilates-home « 8 pièces », article journal « Les 8 accessoires »). À confirmer avec la fiche fournisseur.
- Produit Shopify « Le kit VAURE » existait déjà (DRAFT, handle kit-pilates-vaure, 49,90 €, template vaure, 1 image IA vue du dessus). Fiche : photos masquées par défaut (réglage de section « Montrer les photos du produit »), dessins au trait à la place. Description du produit vidée (la fiche affiche déjà la liste) ; ancienne description : « Tout ce qu'il faut pour pratiquer le Pilates chez toi, dans une seule couleur chocolat qui va avec ton salon. » + liste + note interne « Le contenu exact (tapis inclus ou non) est à confirmer avec le fournisseur avant la mise en vente. »
- 08/12 « Go » (chiffre du kit) : plus aucun « 8 » sur le site. Articles Pilates (Shopify) : « Les 8 accessoires… » → « Les accessoires du Pilates… », section « Le programme » remplacée par « Le plus important » (régularité), tapis précisé « pas inclus dans le kit » ; « Débuter » : lien mort « Essayer le jour 1 » (/pages/les-exercices) → « Découvrir le kit VAURE » ; « 15 minutes » : défi 30 jours retiré → idée du kit, liens vers /#vp-boutique. Thème : titre d'article dans vaure-pilates-chiffres, bloc meta de vaure-pilates-home (15 min / 30 jours de programme / 8 pièces → 49,90 € une seule fois / 1 couleur chocolat / 0 abonnement). Articles bijoux laissés tels quels (non liés).
- 09/12 « Montre » : aperçu envoyé. Corrigé ensuite : lien « Lire l'histoire »/liens secondaires .vnext a.s qui prenaient le fond chocolat (règle limitée à .vnext a.p) ; « Ton tapis déroulé en dix secondes » → « Tes accessoires à portée de main » (cta) ; lead de vaure-pilates-home (tapis, 7 accessoires, 30 jours de défi) → « Tous les accessoires d'un cours de Pilates au sol… prix de deux séances en studio » ; légendes chiffres « Le jour 12, coché » / « Ton tapis » → « Une séance de plus » / « Tes accessoires ».
- 09/12 « faut animer la chose » : panneau du kit (boutique, accueil) passé en 2 colonnes, kit dessiné au trait à droite (se trace à l'arrivée, chaque pièce flotte), au-dessus sur téléphone. + vidéo de démonstration du site.

## 09/12 — DA « le moment à soi » (Jairo : « on n'achète pas le produit mais ce qu'il dégage, comme Apple, une vraie DA »)
- Principes : un écran = une idée ; phrases très grandes, beaucoup de vide ; un récit (la soirée de la cliente) au lieu d'une fiche ; signature = un grand cercle qui respire (inspire/expire, 8 s) ; la couleur suit l'heure et l'émotion (chocolat du soir → aqua → crème) ; le kit n'arrive qu'à la fin ; seulement sensations et faits vrais.
- Nouvelle section `sections/vaure-pilates-recit.liquid` juste après la couverture (index.json) : scène collée à l'écran pendant 6 écrans de défilement ; chapitres 22 h « La maison est calme. » / Soulagée « Tout est déjà là. » / Libre « C'est toi qui choisis l'heure. » / En confiance « Personne ne te regarde. » / Fière « Même rangé, c'est beau. » / « Un moment pour toi. Chez toi. » + 49,90 € une seule fois + Voir le kit. Mots qui montent/sortent, fond qui change de couleur, cercle qui grandit/rétrécit, points de progression. Sans JS / réduire les animations : chapitres empilés.
- vaure-anime : .vrc exclu des apparitions et du découpage des titres.
- Vidéo de démo (avant le récit) : pilates/video_site_VAURE_anime.mp4.
- Correctif : titres du récit et de la fiche produit écrasés par la règle globale « #MainContent h2 » (petits, majuscules) → sélecteurs avec #MainContent.

## Textes « émotion d'abord » (branding : on vend la sensation, pas le produit)
- Couverture : h1 « Respire. Aligne. Renforce. », texte « Ton rituel Pilates, chez toi… », bouton « Commencer ton rituel », bandeau défilant Respire / Aligne / Renforce / Ton rituel, chez toi / Un moment rien qu'à toi.
- Récit en 3 actes : 22 h → Acte 1 Respire (le calme) → Acte 2 Aligne (le contrôle) → Acte 3 Renforce (la force douce) → « Ton studio, chez toi. » → final « Tu n'achètes pas des accessoires, tu t'offres un rituel. 49,90 € une seule fois » + « Commencer ton rituel ».
- Bloc kit : h2 « Ton studio, chez toi. », phrase émotion d'abord puis la liste en preuve, « Les pièces de ton rituel ».
- Section « Pourquoi un studio chez soi » (4 lignes réécrites, mêmes faits).
- Fiche produit : lead « Tu n'achètes pas des accessoires : tu t'offres un rituel… », h2 « Les pièces de ton rituel. », légende Respire · Aligne · Renforce.
- Grand bandeau d'animation : « Ton rituel · Ton studio · Chez toi ».
- Adapté au vrai kit (pas de Reformer, pas de bois, pas de ressorts), aucune promesse médicale, pas de « fitness » ni « équipement de sport » en titre.

## Accueil plus court, récit sobre, une seule police, menu déroulant (09/12)
- Retours Jairo : page trop longue, passage qui défile « trop IA », texte partout, trop de polices.
- Récit réécrit : 3 actes Respire / Aligne / Renforce + « Ton studio, chez toi. » ; fonds unis, compteur 01/03, un dessin au trait par acte, fine barre de progression. Plus de cercle lumineux, de halo, de « Inspire/Expire », de points.
- Accueil raccourci : section chiffres désactivée (bloc journal + « Bouger un peu chaque jour »), détails du kit retirés du bloc boutique (cartes, tableau, « Bientôt »), grande bande de texte et halo de souris retirés.
- Une seule famille : Inter Tight (titres) + Inter (texte), titres sans majuscules forcées (vaure-couleurs).
- Menu « vaure-pilates » (API menuUpdate) : sous-menus La boutique / Le journal / La maison VAURE / Aide.
- Menu déroulant mis en forme (snippets/vaure-menu.liquid, rendu depuis vaure-anime) : panneau crème, nom de la rubrique + phrase, liens en grand avec flèche au survol, carte aqua avec dessin au trait (kit 49,90 €, article à lire en premier, notre histoire, contact sous 24 h ouvrées) ; menu téléphone en Inter Tight.
- Images du kit sur le site (visuels IA d'après le kit de référence, à remplacer par de vraies photos) : assets/vaure-kit-*.webp (8 pièces détourées), snippets/vaure-kit-composition.liquid (nature morte qui monte pièce par pièce), utilisé dans le bloc du kit (accueil, à la place du dessin au trait) et sur la fiche produit.

## Revue « comme une visiteuse » (09/12, Jairo : « le menu ça va pas du tout »)
- Menu refait (snippets/vaure-menu.liquid) : ordinateur = liens en grand + une seule carte (kit en image pour La boutique, phrase vraie sinon), plus d'icônes dessinées ni de phrase d'intro ; téléphone = vraie hiérarchie (rubrique 26 px, liens 16 px), rien ne flotte par-dessus le menu ouvert.
- Articles : retirés « Les bijoux du Journal » (t-shirts d'exemple !) et la lettre sombre (templates/article.json) ; titres d'article sans majuscules forcées ni double numéro « 01 / 1. ».
- Boutons flottants : plus de « haut de page » ; sur téléphone, plus de bouton contact flottant (il est dans le menu et le pied de page).
- Accueil téléphone : « Notre histoire » reste un bouton en contour.
- Menu ordinateur : carte à droite des liens, fond crème continu (le fond « header__underlay » du thème laissait une bande blanche), images de la carte au-dessus du texte. Commentaires d'article vides masqués.

## Plus de fluidité et de vie (09/12)
- snippets/vaure-fluide.liquid (rendu depuis vaure-anime) : défilement doux Lenis 1.1.13 (MIT, hébergé dans assets/vaure-lenis.min.js, ordinateur seulement, coupé si « réduire les animations » ou menu/panier ouvert), ancres qui glissent, profondeur des pièces du kit au défilement, apparition douce des pages.
- Menu : trait animé sous les rubriques, liens qui arrivent un par un, lien survolé mis en avant, carte qui bouge au survol ; sur téléphone, carte du kit en bas du menu.
- En-tête : réapparaît quand on remonte (enable_sticky_header = scroll-up) au lieu de rester collé.
- 2026-12-09 Menu : correction de la visibilité des liens (spécificité), petits dessins au trait animés dans les cartes Journal / Maison / Aide. QA ordinateur + téléphone OK, Lenis actif.
- 2026-12-10 Dossier Énora : toute mention de notre site retirée (Jairo n'a pas encore parlé du site à Énora) : « le site actuel », « arguments pour le site », « FAQ / sur le site ». PDF, pptx et zip régénérés. Les mentions restantes concernent les sites des concurrents.
- 2026-12-10 Dossier Énora aligné sur la séance du 27/11 (notes Gemini) : tapis « s'achète à part » comme elle l'avait conseillé. Rien sur le site.
- 2026-12-10 Version Énora : diapos couverture, sommaire, questionnaire et prochaines étapes retirées (12 diapos). Questionnaire sorti du dossier (branding/Questionnaire_a_copier_dans_Google_Forms.txt), mail ajusté. Le script generer_version_enora.js produit toujours 16 diapos : retirer 1, 2, 15, 16 après génération.
- 2026-12-10 Dossier Énora « impossible à ouvrir » : pptx regénéré proprement par le script (diapos 1, 2, 15, 16 sautées dans generer_version_enora.js au lieu d'être supprimées dans le XML), PDF 12 pages vérifié, zip refait sans dossier imbriqué. Fichiers aussi envoyés un par un.
- 2026-12-10 Zip du dossier Énora supprimé (impossible à ouvrir chez Jairo) : envoi en PDF séparés (branding 12 p., étude de marché 3 p. en PDF).
- 2026-12-10 Étude de marché revue selon les notes du 27/11 : chiffre non vérifié (3,9 M pratiquants) retiré, faiblesses centrées sur la qualité perçue, tapis « à part », mission et proposition de valeur sur la spécialisation (conseil Énora : valeur = durabilité, qualité, spécialisation, pas le prix), fautes Refyn corrigées. PDF refait.
- 2026-12-10 4_benefices_emotionnels.pptx : couverture retirée (4 diapos, une par bénéfice).
- 2026-12-10 4_benefices_emotionnels.pdf ajouté (4 pages).
- 2026-12-10 4 bénéfices émotionnels : seulement les réponses (questions Scutify retirées), pptx + PDF.
- 2026-12-10 Analyse fruggies.com (hôte ajouté à l'environnement avec accord) : en-tête en pilule flottante, menu déroulant avec cartes produits, hero vidéo plein écran + titre 2 couleurs, bandeau logos presse, bloc problème + chiffre sourcé, blocs image/texte en cartes arrondies, procédé expliqué, bandeau de garanties défilant, étapes en 4 cartes photo, fondateurs, abonnement, avis, FAQ, Instagram. Police unique (Haffer). À reprendre pour VAURE : mécaniques seulement, sans faux avis ni logos presse.
- 2026-12-10 Nouvel accueil construit sur la structure Fruggies (mécaniques seulement) : sections/vaure-pilates-accueil.liquid (ouverture titre 2 couleurs + kit sur carte aqua, garanties qui défilent, problème 20 % SPF, le kit #vp-boutique, une pièce un geste, 4 étapes, Léo, liste d'attente #vp-attente, FAQ 2 colonnes, journal). index.json ne contient plus que cette section. vaure-anime ignore .vfr. Pas d'avis, pas de logos presse, pas de chiffres clients.
- 11/12 Choix validés avec Énora : nom VAURE + palette bleue (aqua #85CED1, aqua clair #E8F6F6, blanc, gris chaud #4C4540, chocolat #1E1712). Variables globales vaure-couleurs passées en bleu (choco → #1E1712, crème → #E8F6F6 / blanc), menu et pages aussi.
- 11/12 Audit « 3 piliers » (reel Melvin sur Fylal) appliqué à l'accueil : titre bénéfice « Tout le Pilates. Un seul kit. » + phrase prix de deux séances ; palette bleue ; moins d'animations (taches de l'ouverture figées) ; angle cadeau dans la FAQ. Projection client : prompts ChatGPT dans images_a_creer/PROMPTS_photos_en_situation.txt (6 photos en situation). Preuve sociale : aucune pour l'instant (pas de faux avis).
- En attente du « envoie » de Jairo (envoi refusé) : accueil (corrections + bleu), vaure-couleurs, vaure-menu, vaure-pages, cart.json, search.json.
- 11/12 « Recopie presque le site fruggies » : construction seulement (pas leurs textes, photos, couleurs ni logo). Accueil : ouverture pleine largeur (aqua clair à gauche, aqua à droite), bloc kit avec image à gauche, les 6 pièces dans une carte vitrée sur un fond aqua pleine largeur. vaure-menu : en-tête en pilule blanche flottante (flou derrière, coins ronds), testé sur l'aperçu par injection CSS, ordinateur + téléphone + menu « La boutique » ouvert : OK. Rien envoyé sur Shopify, en attente du « envoie ».
- 12/12 Demande Jairo : fond blanc + texte bleu, moins chargé (comme Fruggies : fond blanc, une seule couleur de texte). Bleu VAURE texte #174E5C, texte secondaire #3D6F76, accent titres #3FA3A9, boutons #174E5C (survol #2E7F84), traits #D6ECED, zones image aqua très clair #E8F6F6. Accueil : plus de moitié aqua plein écran, plus de bloc sombre vitré, plus de bloc Léo foncé ; cartes blanches à fin contour. Marron UI retiré partout (menu, couleurs, pages, extras, theme-init, anime, boutique, histoire, recherche, panier, produit) ; les photos des pièces restent chocolat (c'est le produit). config/settings_data.json : schémas de couleurs du thème passés en blanc/bleu. Testé par rendu local injecté dans l'aperçu (ordi + téléphone). Rien envoyé : attente du « envoie ».
- 12/12 Logo : lettres en bleu VAURE #174E5C, le E en bleu clair #3FA3A9 (snippets/vaure-logo.liquid, logo de l'en-tête). Fichier : branding/logo_officiel_VAURE/final_n1/vaure-logo-bleu.svg. À envoyer avec le reste au « envoie ».
- 12/12 Suite du site en blanc/bleu : derniers tons beige/bronze retirés (theme-init, pages, menu, histoire, boutique) ; bulles de titres de page sans taches de couleur ; bouton « Une question ? » en pilule bleue ; tous les boutons du site en pilule, sans majuscules (vaure-couleurs) ; settings_data : coins boutons 40, champs 12, cartes 16. Vérifié par injection CSS sur l'aperçu (boutique, FAQ, panier, recherche, notre histoire). Les t-shirts du panier, le pied de page et les bandes beiges viennent des fichiers pas encore envoyés (cart.json, settings_data) : réglés au « envoie ».
- 12/12 « Fais comme si le kit était déjà là » : site passé en mode vente. Nouveau snippets/vaure-ajout-panier.liquid (formulaire /cart/add, variante du kit 58499531571582, via all_products['kit-pilates-vaure']). Accueil : ouverture « Je commande mon kit » + « Découvrir le kit » ; bloc kit « Ajouter au panier » + « Voir le détail » ; liste d'attente remplacée par « Ton rituel Pilates commence ici » (#vp-commander, ancre #vp-attente gardée) ; FAQ cadeau = livraison à son adresse. Panier vide : Ajouter le kit / Voir le kit. Histoire : « Le kit VAURE est là ». Fiche produit : si indisponible → « Momentanément indisponible · nous écrire ». Bandeau : « Le kit VAURE · 49,90 € · Livraison suivie · 30 jours pour changer d'avis ». Menu Shopify vaure-pilates modifié (données boutique) : « Être prévenue du lancement » → « Commander le kit » (/#vp-commander), « Le kit VAURE, 49,90 € » → /products/kit-pilates-vaure. IMPORTANT : le produit kit-pilates-vaure est encore en BROUILLON ; à passer en Actif par Jairo avant de publier, sinon l'ajout au panier ne marche pas.
- 12/12 « Rendre le site moins IA » : police unique Instrument Sans partout (fini Inter/Inter Tight, la police par défaut des sites générés) ; accueil réécrit : un seul titre en 2 couleurs (ouverture), plus d'étiquettes en majuscules ni de listes à coches, boutons sans flèche dans un rond, liens soulignés simples, chaque image une seule fois (bloc kit = la grille des pièces, étapes en texte numéroté 01-04, Léo sans image, bandeau d'achat simple). Textes plus concrets, sans slogans. Bandeau qui défile sans icônes. theme-init : couleurs des schémas (rgb) passées en blanc/bleu → pied de page blanc. Nombre de pièces non écrit (8 ou 9 pas confirmé).
- 12/12 Textes courants en police plus fine : Hanken Grotesk 300 (p, li, petites lignes, pied de page) ; titres, boutons et menus restent en Instrument Sans. Espaces insécables avant « : » dans l'accueil.
- 12/12 Photos en situation (déjà dans le thème, utilisées sur Notre histoire) ajoutées à l'accueil : ouverture = squat avec bande (vaure-squat-bande), étapes 01-04 = tapis assise / pont / sliders / rouleau sous le dos, grande photo planche (vaure-planche-foulard) avec légende. Étape 4 devient « Termine en douceur ». Les rendus d'objets ne restent que dans « Ce qu'il y a dans la boîte » et le journal.
- 12/12 Vidéo envoyée par Jairo (studio de yoga vide, 720x1280, 14 s) : pas en ouverture (c'est un studio, pas la maison, et le kit n'y est pas) mais à côté du constat « Le studio coûte 25 à 35 € » (bloc .pb2), en boucle, sans son. Compressée en assets/vaure-studio-vide.mp4 (416 Ko, 540x960, sans audio) + image d'attente assets/vaure-studio-vide-image.jpg. Si mouvement réduit : image fixe. À envoyer avec le reste (2 nouveaux fichiers assets). Droits de la vidéo à vérifier par Jairo (banque d'images ?).
- 12/12 Retouche des photos (scratchpad grade.py) : couleur moins saturée (x0,86), dominante orange/grise ramenée vers le neutre, noirs un peu levés, grain fin → rendu plus « vraie photo », moins plastique. Fichiers assets/vaure-photo-*.webp (squat-bande, apaisement-tapis, pont-salon, sliders-genoux, rouleau-dos, planche-foulard, gainage-lateral = photo envoyée par Jairo, gainage latéral). Accueil et Notre histoire utilisent ces versions. Grande photo de l'accueil = gainage latéral, légende « Gainage, équilibre, posture : le Pilates au sol fait travailler tout le centre du corps. » Photo envoyée = nom de fichier type Freepik : licence/attribution à vérifier par Jairo. Avant/après : images_a_creer/avant_apres_retouche_photos.jpg.
- 12/12 Animations (accueil) : photo d'ouverture qui se dévoile + léger zoom arrière, photos des étapes qui se dévoilent de bas en haut, grande photo qui s'élargit + léger effet de profondeur au défilement, vidéo qui se dévoile, « 20 % » qui compte de 0 à 20, cartes des pièces qui se soulèvent au survol, liens au soulignement animé, réponses de la FAQ en fondu. Filet de sécurité corrigé (n'affiche tout d'un coup que si rien ne s'est déclenché en 3 s ; avant il coupait les apparitions au bout de 4 s). En-tête pilule : se resserre et prend une ombre quand on descend (vaure-menu). Tout est coupé si l'appareil demande moins de mouvement. Aperçu : shopify/apercu_accueil_anime.mp4.
- 12/12 Vouvoiement partout (« on ne tutoie jamais la personne ») : thème (accueil, produit, panier, recherche, histoire, boutique, défi, menu, pages, extras, meta-tags, anime, blog.json, cart.json, page.seances + vaure-seances.js / vaure-rouleau.js, identifiants d'exercices intacts). En boutique (déjà en ligne) : pages Notre histoire, Livraison, Retours (+ SEO), Utilisation et entretien, Questions fréquentes, Contact (+ SEO), Suivre ma commande ; articles du journal (débuter, accessoires, 15 minutes) ; fiches brouillons tapis, cercle, brique (+ SEO), rouleau. Au passage : « tapis » retiré de la liste du kit dans Notre histoire et la FAQ précise que le tapis n'est pas inclus ; liens « Être prévenue du lancement » du défi et de la boutique → fiche du kit ; « une séance t'attend toute l'année » remplacé (pas de programme annuel). Thème toujours pas envoyé : attendre « envoie ».
- 12/12 Nouvelle ouverture de l'accueil (« dès la première page il faut que ce soit incroyable ») : grand panneau arrondi avec fond travaillé (dégradé bleu pâle, 3 halos qui dérivent lentement, grain fin), photo du squat dans une arche avec liseré blanc et cercle fin derrière, ballon / cercle / brique du kit (détourés) qui flottent autour avec ombre, étiquette en verre dépoli « Le kit VAURE 49,90 € ». Entrée animée : les mots du titre montent un par un, l'arche se dévoile de bas en haut, puis les pièces arrivent ; sur ordinateur, les pièces suivent un peu la souris. Mobile : visuel en haut, titre et bouton dessous. Mouvements coupés si « réduire les animations ». Aperçus : pilates/images_a_creer/apercu_ouverture_ordi.png, apercu_ouverture_mobile.png, apercu_ouverture_animee.mp4. Pas encore envoyé dans le thème.
- 12/12 Ouverture allégée : plus de prix dès le début (étiquette « 49,90 € » retirée, bouton « Commander le kit » sans prix, ligne « Sans abonnement · Livraison suivie · Retours » retirée car déjà dans le bandeau juste dessous). Le prix reste dans « Ce qu'il y a dans la boîte » et en bas de page. Aperçus mis à jour (la vidéo montre encore l'ancienne étiquette).
- 12/12 Ouverture : photo du squat retirée (« enlève cette image horrible »). L'arche devient une vitrine du kit : fond dégradé bleu pâle avec lumière en haut, socle blanc, ballon au centre, brique à droite, sliders devant, cercle qui flotte en haut à droite ; les pièces flottent doucement et arrivent l'une après l'autre. Supprimé les anciennes règles de la photo (elles coupaient les ombres en rectangles). Vidéo d'aperçu supprimée (plus à jour). La photo du squat reste dans les fichiers du thème et sur Notre histoire.
- 12/12 Ouverture refaite en style éditorial (« ça fait trop IA ») : plus de dégradés, halos, verre dépoli, arche ni objets flottants. Fond blanc, très grand titre sur 3 lignes à gauche, phrase + « Commander le kit » / « Voir le détail » à droite, puis les 6 pièces alignées dans une grille à filets fins, numérotées 01 à 06 comme un catalogue (ballon, cercle, 3 bandes, brique, 2 sliders, rouleau). Entrée : les lignes du titre montent, puis les pièces arrivent une à une ; au survol, la pièce monte légèrement. Mobile : les pièces défilent au doigt.
- 12/12 Photos envoyées par Jairo (Unsplash, licence libre usage commercial) : femme allongée en blanc → ouverture (assets/vaure-photo-allongee-blanc.webp, panneau arrondi à droite du titre, se dévoile de haut en bas) ; gros plan de dos en studio → grande photo plus bas à la place du gainage latéral (assets/vaure-photo-dos-studio.webp). Le gainage latéral reste dans les fichiers.
- 12/12 Nouvelle partie « Ce que ça change pour vous. » sur l'accueil, juste après le constat du prix des studios : les 4 bénéfices du document de Jairo (Soulagée / Libre / Fière / En confiance), réécrits au « vous », chacun avec une phrase et une ligne de preuve (49,90 € une fois vs 25-35 € la séance ; se range dans un placard ; une seule couleur ; brique et ballon pour se placer). Le chiffre « 8 accessoires » du document n'est pas repris (nombre non confirmé).
- 12/12 Bénéfices réécrits en phrases plus fortes, qui deviennent le texte principal (grand) : titre « Le Pilates, à votre façon. » ; « Le matériel du studio chez vous. Pour moins cher que deux séances. » ; « 22 h, en pyjama ? C'est l'heure parfaite. » ; « Enfin du matériel de sport qu'on a envie de laisser dans le salon. » ; « Personne ne vous regarde. Vous essayez, vous recommencez, vous progressez. » Les émotions (Soulagée, Libre…) passent en petit au-dessus.
- 12/12 Photo de tapis chocolat roulés (envoyée par Jairo) → étape « 01 Déroulez votre tapis » de l'accueil (assets/vaure-photo-tapis-roules.webp). Placée seulement là, car le tapis n'est pas dans le kit. Origine de l'image à vérifier (si générée par IA ou banque d'images : OK ; si c'est la photo d'une autre marque : à retirer).
- 12/12 Photos « trop IA » retirées (même femme en tenue chocolat dans un salon parfait) : accueil, les 4 photos des étapes → une seule photo (tapis roulés) à gauche et les 4 étapes en liste numérotée à droite ; Notre histoire, squat / pont / planche → photo allongée en blanc, photo de dos en studio, tapis roulés. Les anciens fichiers restent dans assets/ mais ne sont plus utilisés. Reste à vérifier : ombre derrière le rideau en haut de Notre histoire, et les photos de la fiche produit du kit dans Shopify.
- 12/12 Le kit plus visible + plus d'animations (« on voit pas assez le kit ») : l'ancienne carte « Ce qu'il y a dans la boîte » devient « Le kit, pièce par pièce. » (id vp-boutique conservé). Sur ordinateur, grand visuel fixé à gauche (fond bleu pâle, grand numéro en fond, nom de la pièce, compteur 01/06, barre de progression) qui change de pièce pendant qu'on lit la liste à droite ; sur téléphone, chaque pièce a sa grande image. Caractéristiques reprises des fiches brouillons (ballon 25 cm + tube de gonflage, cercle 38 cm deux poignées, brique 22,8 × 15,2 × 7,2 cm 180 g, bandes 3 tensions) ; dimensions des sliders non reprises (incohérentes avec la photo). Bloc prix 49,90 € + panier + mention tapis non inclus sous la liste. Ajouté : grand texte « Ballon · Cercle · Bandes · Brique · Sliders · Rouleau » qui glisse au défilement, photo d'ouverture qui bouge légèrement au défilement, traits des étapes qui se dessinent, survols. Corrigé : .vfr overflow:hidden → clip (sinon le visuel ne reste pas fixé). Vidéo : pilates/images_a_creer/apercu_accueil_anime.mp4.
- 2026-12-12 : planche de référence du kit (images_a_creer/reference_kit_pour_gpt.png) + prompt photo réaliste pour ChatGPT (images_a_creer/prompt_photo_kit_gpt.md : vue de dessus + vue 3/4 salon, checklist pièces/proportions). Rien envoyé sur le thème.
- 2026-12-12 : prompts aussi en .txt séparés (prompt_1_vue_de_dessus.txt, prompt_2_salon.txt) pour copier sans coupure.
- 2026-12-12 : photo du kit (générée par l'utilisateur avec ChatGPT, d'après la planche) ajoutée : assets/vaure-photo-kit-salon.webp, mise en grande photo d'ouverture de l'accueil à la place de la femme allongée (p_kit). Rouleau montré en cylindre : à confirmer avec le vrai produit. Pas encore envoyé sur le thème.
- 2026-12-12 : l'utilisateur n'aime pas la photo du kit en ouverture → ouverture remise avec la femme allongée ; photo du kit déplacée en haut de « Le kit, pièce par pièce » (.kx-ph : photo + liste « Dans la boîte » + tapis non inclus). Rien envoyé sur le site.
- 2026-12-12 : demande « fiche produit parfaite + journal + pas le produit dès le début ». Accueil : rangée des 6 pièces retirée de l'ouverture, photo du kit retirée de l'accueil. Fiche produit refaite (sections/vaure-pilates-produit.liquid) : galerie 8 vues (photo kit + pièces détourées + ambiance, miniatures, flèches/glisser sur mobile), prix « payé une seule fois », « Dans la boîte » avec vignettes, quantité + ajout panier, tapis non inclus, 3 garanties, accordéons (détail du kit, livraison/retours, matières), « Chaque pièce a son rôle », « Ce qui change chez vous », comparatif studio/salon, questions + sécurité, barre d'achat collante (déplacée dans body). Journal : nouvelles sections vaure-pilates-journal (liste) et vaure-pilates-article (lecture), templates blog.json et article.json pointés dessus ; images de secours en attendant les photos de l'utilisateur. Rien envoyé sur le site.
- 2026-12-12 : demande « des pourcentages qui s'animent, créer une vision ». Nouveau snippet vaure-vision (accueil avant « Le kit, pièce par pièce » + fiche produit à la place du comparatif studio) : phrase « Imaginez, dans un mois… » qui s'allume mot à mot au défilement ; chiffres qui comptent (15 min, 2 séances de studio > prix du kit, 0 € d'abonnement, 100 % chez vous) ; calculateur studio sur un an (séances/semaine × 52 × 25/30/35 €) face au kit 49,90 €, avec mention que le kit ne remplace pas un professeur. Aucune promesse sur le corps. Vidéo : images_a_creer/apercu_chiffres_animes.mp4. Rien envoyé sur le site.
- 2026-12-12 : menu téléphone corrigé (snippets/vaure-menu.liquid) : le flou de l'en-tête en pilule enfermait le menu dans la pilule (bords beiges) → flou retiré quand le menu est ouvert, menu pleine largeur ; carte du kit en bas du menu refaite (photo du kit, coins arrondis, bouton en pilule, lien vers la fiche produit) ; carte « La boutique » du menu ordinateur → fiche produit. Aperçus accueil complet + menu téléphone. Rien envoyé sur le site.
- 2026-12-12 : menu téléphone en accordéon (vaure-menu) : 4 grandes rubriques avec un + ; on touche une rubrique, ses liens sortent (une seule ouverte à la fois, + qui devient −). Carte du kit en dessous. Rien envoyé sur le site.
- 2026-12-12 : revue « vitrine » de l'accueil : grande photo dos-studio (gros plan fessier) retirée. Aperçu mobile découpé en 5 (images_a_creer/vitrine_mobile_1..5.jpg). Prompt pour une vraie photo d'ouverture sans personne (salon le matin, tapis déroulé, kit à côté) : images_a_creer/prompt_photo_vitrine_gpt.md. Rien envoyé sur le site.
- 2026-12-12 : l'utilisateur pense que le « rouleau » est en fait des poids de chevilles. Remplacé partout sur les pages actives (accueil, fiche produit, panier, boutique, journal, article, pages, meta, défi, kit-composition) ; étape 4 de l'accueil → « Rangez tout » ; texte géant « Rouleau » → « Poids ». Nombre (un ou paire) et poids non écrits, à confirmer. Planche de référence ré-étiquetée, prompts photo mis à jour + prompt pour corriger la photo du kit (le cylindre). RESTE : page séances (vaure-seances.js, exercice « retour au calme sur le rouleau »), anciennes sections non utilisées, article « accessoires-pilates » en ligne qui parle du rouleau (contenu de la boutique, pas touché). Rien envoyé sur le site.
- 2026-12-12 : confirmé par l'utilisateur : ce sont 2 poids de chevilles (une paire, on en voit 2). « 2 poids de chevilles » / « la paire » partout (accueil, fiche produit, panier, boutique, pages, meta, kit-composition), planche et prompts mis à jour. Poids (kg) encore inconnu, non écrit. Rien envoyé sur le site.
- 2026-12-12 : message complet pour le fournisseur (scutify/pilates/message_fournisseur.md, anglais + traduction) + image numérotée images_a_creer/reference_fournisseur.png (6 pièces, la 6 = 2 poids de chevilles ?). Questions : contenu exact, poids des chevillères, tailles, matières/phtalates/REACH, couleur, emballage, prix 10/50/100, délais, échantillon.
- 2026-12-12 : 2 liens Alibaba reçus (n° 1601939863869 et 1602002610947) ; pages illisibles ici (french.alibaba.com hors réseau, version anglaise = page anti-robot, non contournée). Demande de référencement écrite : scutify/pilates/demande_referencement_alibaba.md (message pour les 2 produits + message si 2e fournisseur + traduction).
- 2026-12-13 : aperçus à jour (vitrine_mobile_1..5, fiche_mobile_1..3, accueil et fiche ordi). Fiche produit : espace sous le bloc d'achat rétabli (.vpp .in écrasait le padding). Rien envoyé sur le site.
- 2026-12-13 : 3 devis de sourcing reçus (Jairo d'Avico, 02/03/04-12) : 15 produits numérotés dans scutify/pilates/sourcing_produits_numerotes.md. Alerte : kit actuel pièce par pièce = 80,95 € livré (sans chevillères) > prix de vente 49,90 € ; quasi aucune pièce en chocolat. En attente du choix de l'utilisateur.

### 13.12.2026 — Sourcing en images
- `scutify/pilates/images_a_creer/sourcing_produits_numerotes.png` : planche des 15 produits numérotés (photos tirées des 3 PDF de sourcing, prix TTC livré).
- `scutify/pilates/images_a_creer/sourcing_kit_n1_detail.png` : les 10 pièces du kit n°1 (noms associés aux photos d'après la liste du devis, à confirmer).
- Rien mis sur le site, aucun produit Shopify touché. En attente des numéros choisis.

### 13.12.2026 — Kit réduit à 4 pièces (choix de l'utilisateur : n° 2, 3, 4, 5 du sourcing)
- Nouveau contenu du kit : 1 cercle 38 cm, 3 bandes en tissu, 1 brique, 1 petit ballon 25 cm. Sliders et poids de chevilles retirés.
- Fichiers modifiés (en local seulement, rien envoyé sur Shopify) : accueil (kit pièce par pièce 4 pièces, « Quatre pièces », texte géant, carte journal), produit (galerie 6 photos, « Dans la boîte » 4 cases en 2 colonnes, cartes en 4 colonnes, détail du kit), panier, boutique, journal, article, défi (semaine 3 et 4 sans sliders), vaure-pages, meta-tags, vaure-kit-composition (2 images retirées, cadre carré).
- Reste à adapter : la page séances (`assets/vaure-seances.js` : exercices avec sliders et rouleau), la photo du kit (`vaure-photo-kit-salon.webp` montre encore sliders + cylindre).
- Alerte prix : 22,02 + 17,92 + 14,72 + 12,68 = 67,34 € TTC à l'unité, au-dessus du prix de vente 49,90 €. Couleurs du sourcing : pas de chocolat pour ces 4 produits.

### 13.12.2026 — Vente à l'unité + planche d'entraînement 7 en 1
- Décision utilisateur : on vend le kit ET chaque pièce séparément ; ajout de la planche d'entraînement 7 en 1 (sourcing 07.12, n° 16, 74,61 € TTC, 52×41×11,5 cm, rose/violet/noir, corde fournie).
- Nouveau `snippets/vaure-pieces.liquid` (« Ou pièce par pièce. ») : cercle, 3 bandes, brique, petit ballon (« Bientôt à l'unité », pas de prix inventé) + planche (carte bleue « Nouveau », « Bientôt »). Rendu sur l'accueil sous le bloc d'achat du kit (#vp-pieces) et dans la section boutique (non utilisée par un template).
- Nouvel asset `assets/vaure-photo-planche-noire.webp` : photo fournisseur 400 px, provisoire, à remplacer par une vraie photo.
- Aucun produit Shopify créé, rien envoyé sur le site.
- `sourcing_produits_numerotes.md` : n° 16 à 19 ajoutés (devis 07.12).
- 13.12.2026 : l'utilisateur a envoyé une image de planche d'une autre marque (texte + visuels de programme autour). Recadrée sans le texte, en référence seulement (scratchpad, pas dans le dépôt ni sur le site). Nouveau prompt `images_a_creer/prompt_planche_gpt.md` pour une photo VAURE originale.
- 13.12.2026 : 2e image d'une autre marque (pub avec une femme sur la planche) : pas utilisée ni retouchée (personne réelle + pub d'une autre marque). Prompt « photo d'ambiance avec la planche » ajouté dans prompt_planche_gpt.md.

### 13.12.2026 — PLUS DE KIT : vente à l'unité seulement (« Oublie le kit on vend à l'unité »)
- Pièces vendues : le cercle, les 3 bandes, la brique, le petit ballon, la planche 7 en 1. Handles Shopify à utiliser à la création : `le-cercle`, `les-3-bandes`, `la-brique`, `le-petit-ballon`, `la-planche-7-en-1`.
- `snippets/vaure-pieces.liquid` réécrit : la collection, lit chaque produit via all_products[handle] → prix réel + lien si le produit existe, sinon « Bientôt » sans prix. Paramètres titre / intro / exclure / id.
- Accueil : ouverture (texte « chaque pièce se vend seule », bouton « Voir la collection » → #vp-pieces), bandeau, constat, bénéfices, section #vp-boutique « Chaque pièce a son rôle. » + « Choisissez vos pièces. », bloc d'achat du kit supprimé, Léo, encart final, FAQ.
- Fiche produit (`vaure-pilates-produit.liquid`) rendue générique : textes par handle (case), galerie = médias Shopify sinon pièce détourée + photo allongée, « En détail » par pièce, « Complétez votre pratique » (autres pièces), plus de « Dans la boîte » ni « Tapis non inclus ».
- Vision : « 5 pièces », « Votre matériel VAURE, payé une seule fois » (plus de 49,90 €).
- Menu, panier vide, histoire, journal, article, défi, recherche, pages (boutique vide), meta-tags, bandeau d'annonce (header-group) : plus de kit ni de 49,90 €, liens vers /#vp-pieces.
- Preview local : `lq.py` (python-liquid) dans le scratchpad pour rendre la fiche produit par handle.
- Non touché : le produit brouillon « Le kit VAURE » dans Shopify (consigne « ne mets aucun produit »), `vaure-seances.js`, `vaure-ajout-panier` (plus utilisé sur les pages actives).
- Prix à l'unité : pas encore donnés par l'utilisateur.

### 13.12.2026 — Photos des pièces remplacées par celles du fournisseur
- Nouveaux assets `assets/vaure-photo-piece-{cercle,bandes,brique,ballon,planche}.webp` (800×800, carrés) tirés des PDF de sourcing : cercle noir, bandes noir/gris/gris clair, brique grise, petit ballon gris (étiquettes chinoises coupées), planche noire. Choix noir/gris pour un ensemble cohérent.
- Utilisés dans : `vaure-pieces` (cartes de la collection), fiche produit (photo principale, fond #FAFAFA ou noir pour la planche, image entière), accueil (« Chaque pièce a son rôle », vignettes du journal), panier vide (cercle à la place de la composition du kit).
- Plus aucune mention « chocolat » pour les pièces sur les pages actives.
- Photos 400 px à l'origine : un peu floues en grand, à remplacer par de vraies photos plus tard.

### 13.12.2026 — Animations ajoutées (« Ajoute de l'animation »)
- `vaure-pieces` : titre puis cartes qui montent l'une après l'autre au défilement (décalage 90 ms), inclinaison 3D légère qui suit la souris (ordinateur), zoom doux de la photo au survol, badge « Nouveau » qui pulse, reflet qui passe sur la carte de la planche, étiquette « Bientôt » qui se colore au survol. Filet de sécurité 4 s, tout coupé si « réduire les animations ».
- Fiche produit : photo principale qui apparaît en se resserrant, infos et vignettes qui montent en cascade, reflet sur le bouton « Ajouter au panier », cartes de réassurance qui se soulèvent au survol.
- Aperçu vidéo : `images_a_creer/apercu_animation_collection.mp4`.

### 13.12.2026 — « Ça fait trop IA » : plus sobre, plus naturel
- Animations gadget retirées : inclinaison 3D, badge qui pulse, reflets (carte planche + bouton d'achat), soulèvements au survol, cascade des infos produit. Reste : apparition simple des cartes au défilement (16 px, 0,6 s) et fondu de la photo produit.
- Textes : fin des répétitions « chaque pièce se vend seule ». Ouverture : « Des accessoires de Pilates simples et beaux, pour pratiquer chez vous quand vous en avez envie. » Contradictions corrigées (constat + mot de Léo critiquaient les accessoires « achetés un par un »). Panier vide, menu, journal, article, vision reformulés plus simplement.
- 13.12.2026 : photo de la planche changée → version rose du fournisseur (devis 07.12, i-002-006), `assets/vaure-photo-piece-planche.webp` (800×800, bords prolongés). Fiche produit : la photo remplit le cadre (pas de bandes).
- 13.12.2026 : planche en 3 coloris (rose, violet, noir). Assets `vaure-photo-piece-planche-{rose,violet,noir}.webp`. Fiche produit : une photo par coloris dans la galerie + pastilles « Coloris : … » ; le choix change la photo et part avec la commande via `properties[Coloris]` (marche avec un produit à variante unique ; si on crée de vraies variantes Couleur dans Shopify, les pastilles se masquent → à brancher sur les variantes à ce moment-là). Carte de la collection : 3 pastilles + « 3 coloris ». `vaure-photo-piece-planche.webp` n'est plus utilisé.
- 13.12.2026 : prix de vente de la planche fixé à **119 €** par l'utilisateur. Affiché sur la carte de la collection (prix prévu tant que le produit Shopify n'existe pas, avec « Bientôt »). Prix des cartes en money_without_trailing_zeros (119 € et pas 119,00 €). Produit Shopify à créer à 119 € (handle la-planche-7-en-1) quand l'utilisateur le dira. Marge estimée : 119 € TTC (99,17 € HT) − 74,61 € TTC d'achat (≈ 62,18 € HT) ≈ 37 € HT avant frais de paiement et pub.

### 13.12.2026 — « Améliore le site » : la collection en haut
- Accueil réordonné : ouverture → bandeau → **la collection** (section `.blk.col#vp-boutique`, snippet vaure-pieces, titre « La collection. ») → constat 20 % → bénéfices → vision → comment ça se passe → Léo → encart final → FAQ → journal.
- Section « Chaque pièce a son rôle » (défilé sticky .kx) supprimée : elle répétait la collection (4 grands blocs sur téléphone). Accueil mobile : 12 583 px → 10 460 px.
- Lien secondaire de l'ouverture : « Notre histoire ». Grand texte défilant : + « Planche ». FAQ : « Faut-il un tapis ? ».
- Cartes de la collection : mesures juste sous le texte, prix/étiquette en bas (moins de vide au milieu).

## 13.12.2026 — Brief « Taiga » → maquette accueil (rien envoyé sur Shopify)
- Taiga (500 €) non acheté : on garde notre thème, on reprend la direction du brief.
- Maquette autonome : `scutify/pilates/maquette_accueil/index.html` (+ `apercu_ordinateur.jpg`, `apercu_telephone.jpg`).
- Palette du brief : #FAF9F6 / #EDE5DA / #F4ECE2 / #552B1D + bois #B89470. Polices Cormorant Garamond (titres) + Jost (texte).
- Sections : hero « Le mouvement, chez soi. » (photo pont-salon) → bandeau → « Revenir à l'essentiel » → collection 5 pièces (prix à venir sauf planche 119 €) → planche 7 en 1 à la place des « kits » (vente à l'unité) → expérience 3 photos → newsletter → footer.
- Animations : apparition douce au défilement, léger zoom du hero, survol produit (zoom + bouton Voir).
- À valider par l'utilisateur avant de reporter dans le thème 199816577406.
- Même jour : l'utilisateur veut garder « les couleurs qu'on avait dit » → maquette repassée en blanc #FFFFFF + bleu-vert #174E5C, accent #5E9EA3, fonds clairs #F2F7F7 / #E4EEEF. (Version chocolat gardée seulement dans le scratchpad.)
- Même jour : l'utilisateur rappelle les 4 bénéfices émotionnels (PDF) + plateforme de marque (PPTX), copiés dans `maquette_accueil/sources/`. Intégrés à la maquette, adaptés à la vente à l'unité et au vouvoiement :
  01 « Le matériel d'un cours, chez vous. » (studio 25–35 €, payé une fois) · 02 « Quand vous voulez, même à 22 h en pyjama. » · 03 « Seulement ce qui vous manque. » (remplace « tout assorti chocolat », plus vrai depuis les photos noir/gris) · 04 « Les bases, tranquillement. »
  + bloc chiffre « 20 % des femmes font le renforcement musculaire recommandé » (SPF 2021, OMS 2020) + « Pas de faux avis, pas de fausse promo : un prix, un seul » dans le footer.
  Abandonnés car plus vrais : 8 accessoires, 49,90 €, « prix de deux séances », couleur chocolat, sliders et rouleau.
- Même jour, « Ok continue » (pas « envoie ») : maquette fiche produit `maquette_accueil/produit.html` (planche 7 en 1) : galerie avec miniatures et fondu, 3 coloris qui changent la photo, quantité, ajout au panier, réassurance (livraison suivie, 30 jours, paiement en une fois), accordéons Description / Caractéristiques / Conseils / Livraison et retours, bloc « Quand vous voulez, même à 22 h », 4 autres essentiels, barre d'achat fixe sur mobile quand on descend. Aperçus `apercu_fiche_planche_*.jpg`. Testé : clic Violet → libellé + photo changent.
- Même jour : « enlève les photos [IA] met ça » + 5 photos + vidéo studio vide (0_Yoga_Studio_720x1280.mp4).
  Retirées de la maquette : pont-salon, squat-bande, rouleau-dos, tapis-roules, planche-foulard, apaisement-tapis.
  Hero = vidéo (compressée sans son, `maquette_accueil/media/vaure-studio.mp4`, 786 Ko + poster) : ordinateur texte à gauche / vidéo à droite ; téléphone plein écran.
  Essentiel = allongee-blanc (Unsplash, Semen Zhuravlev) ; bénéfices = 1 grande photo gainage-lateral (nom de fichier type Freepik : crédit ou abonnement à vérifier) + liste 01–04 ; fiche produit bloc photo = dos-studio (Unsplash, Esma Eserghep).
  NON utilisées : les 2 photos 736 px (tapis roulés sombres, dos étiré) : format Pinterest, règle « pas d'images Pinterest ». À remplacer si l'utilisateur en a les droits.
- Même jour, « Top continue sur toutes les pages » (toujours pas « envoie ») : maquette complète générée par `maquette_accueil/gen.py` (python3 gen.py), même style partout.
  Pages : collection (filtres Tout / Petits accessoires / Planche + tri), produit.html (planche 119 €) + produit-cercle/bandes/brique/ballon (« Prix à venir », bouton « Me prévenir de sa sortie »), histoire (texte Léo existant, « couleurs qui vont ensemble » retiré), journal + article (3 vrais articles Pilates du blog), panier, contact (formulaire), livraison, retours, faq (réécrite pour la vente à l'unité), recherche, 404.
  Commun : menu mobile animé (carte planche), panier latéral qui s'ouvre à l'ajout (testé : Noir ×2 → 238 €), apparition douce au défilement, aucun débordement horizontal, aucune erreur JS.
  Aperçus : `maquette_accueil/apercus/`. Pages légales (mentions, CGV, confidentialité, cookies) : on garde les textes Shopify actuels, dans le gabarit « texte » (comme livraison) — non recopiés ici car ils contiennent des données personnelles.
  Corrigé aussi : page Livraison Shopify parle encore du « kit » et FAQ Shopify du kit 49,90 € → à remplacer par les nouveaux textes à l'« envoie ».
- Même jour, « met le logo qu'on avait dit » : logo final n°1 bleu (lettres #174E5C, E à 3 traits #3FA3A9, `branding/logo_officiel_VAURE/final_n1/vaure-logo-bleu.svg`) mis en SVG dans l'en-tête et le pied de page de toutes les pages de la maquette (`maquette_accueil/logo_inline.svg`, couleur des lettres = couleur du texte, E en bleu clair ; en blanc sur la vidéo et sur le pied de page bleu, E #9CCBCE). Favicon E 3 traits. gen.py mis à jour.
- Même jour, « Je veux que tu crées une vraie identité visuelle » : charte complète `branding/identite_VAURE/` (gen_identite.py → identite.html, rendu.js → VAURE_identite_visuelle.pdf + pages/01–10.png + apercu_10_pages.jpg).
  Concept « Trois traits, une méthode » : le E = Respire · Gaine · Aligne (signature). Logo n°1 bleu (règles : zone = hauteur du E, min 80 px / 20 mm, versions bleu / blanc / sur photo, interdits). Couleurs : Bleu VAURE #174E5C, Bleu clair #5E9EA3, Lagon #3FA3A9 (E et 3 traits), Brume #E4EEEF, Écume #F2F7F7, Blanc, texte encre #1D3A42 ; proportions 60/20/13/5/2. Typo : Instrument Serif (titres, italique sur le mot clé) + Jost (textes, menus, boutons). Éléments : repère 3 traits, numéros 01–04 en serif, 10 pictogrammes maison au trait (pictos.svg.txt), angles droits, ni ombre ni dégradé. Photo : à faire / à éviter. Ton : on dit / on ne dit pas. Applications : 3 modèles Instagram, boîte, carte merci, étiquette produit, e-mail d'expédition.
  Maquette du site passée sur cette identité : titres en Instrument Serif (au lieu de Cormorant), repère 3 traits devant chaque surtitre. Aperçus refaits.
- Même jour : 3 photos ajoutées (l'utilisateur confirme que les droits sont vérifiés) → `shopify/assets/vaure-photo-dos-etire.webp` (femme de dos qui s'étire, fond sombre), `vaure-photo-gainage-vert.webp` (taille, brassière vert clair), `vaure-photo-salon-soir.webp` (salon le soir, plante).
  Accueil : nouvelle section « La signature — Trois traits, une méthode » (Respire · Gaine · Aligne) avec dos-etire, placée entre « Revenir à l'essentiel » et la collection ; bénéfices 01–04 avec gainage-vert. Fiches produits (bloc « même à 22 h ») et article « 15 minutes » : salon-soir. Histoire bloc 03 : dos-etire. Charte page 7 : dos-etire.
  Corrigé : sur l'accueil, le pied de page du site avait remplacé celui du panier latéral (ancien pied de page resté en bas) → remis en ordre.
- Même jour : 2 photos de plus → `vaure-photo-bande-tapis-vert.webp` (bande verte, casque, boisson sur tapis) : page Contact + couverture de l'article « Les accessoires du Pilates » ; `vaure-photo-objets-marques.webp` (tapis, anneau, barres et bracelets lestés avec logo VAURE) : UNIQUEMENT dans la charte page 10 (« marquage ton sur ton, image d'intention »), PAS sur le site : ces objets ne sont pas vendus (anneau sans poignées ≠ notre cercle, pas de tapis, pas de barres ni bracelets) → ce serait annoncer des produits inexistants.
- Même jour, « Ne met pas 2 fois la même image sur le site » : vérifié par script, chaque photo d'ambiance n'est plus utilisée qu'une fois (photos produit exceptées). Fiches cercle/bandes/brique/ballon : bloc « même à 22 h » sans photo (la photo reste sur la fiche planche). Histoire : bloc 02 = dos-studio, bloc 03 texte seul. Journal : cartes numérotées 01/02/03 sans photo. Article : bande-tapis-vert. Contact : encadré « Une vraie personne vous répond » à la place de la photo. 404 : sans photo.
  Liste des photos à trouver ou à faire photographier : `maquette_accueil/PHOTOS_A_FAIRE.md`.
- Même jour : 4 photos validées par l'utilisateur → `vaure-photo-repos-sol.webp` (Histoire bloc 03), `vaure-photo-fente-tapis.webp` (fiche cercle), `vaure-photo-bande-cheville.webp` (fiche bandes), `vaure-photo-tapis-fauteuil.webp` (fiche ballon). gen.py : dictionnaire EDPH = photo du bloc « même à 22 h » par fiche. Toujours 1 seule utilisation par photo (vérifié). Restent sans photo : fiche brique, cartes journal, Contact, 404.

## 2026-12-13 — Textes Shopify : FAQ, Livraison, CGV (vente à l'unité) + défi retiré
- Page « Questions fréquentes » réécrite : plus de kit / 49,90 € / sliders / rouleau. Vente à l'unité (cercle, 3 bandes, brique, petit ballon, planche 7 en 1 à 119 €), autres prix « affichés dès leur sortie ».
- Page « Livraison » : « Le kit VAURE est livré… » → « Votre commande est livrée avec suivi, en un seul colis. »
- CGV : §2 « Les accessoires de Pilates VAURE sont vendus à l'unité… », §6 « L'article doit être retourné complet… ». Données légales inchangées.
- Défi 30 jours : pages « Le défi 30 jours » et « Les exercices » laissées non publiées ; aucune mention dans la maquette. À retirer du thème (template page.defi, vaure-seances.js, liens) au moment de l'« envoie ».
- Encore à corriger (mentionnent le kit/sliders/rouleau) : Retours, Utilisation et entretien, Pourquoi VAURE (lien vers le kit), Contact ; menu vaure-pilates (lien kit 49,90 €).
- Page « Retours et remboursements » : « Renvoyez le kit complet » → « Renvoyez l'article complet, non utilisé, dans son emballage d'origine. » (reste inchangé)
- Pages « Utilisation et entretien » (plus de sliders/rouleau ; « La brique et la planche »), « Pourquoi VAURE » (vente à l'unité, lien → /collections/all « Découvrir les accessoires »), « Contact » (« une question sur un accessoire ») corrigées.
- Journal (3 articles publiés) : liens « Découvrir le kit » → /collections/all ; article accessoires sans sliders/rouleau ; « l'idée du kit » → « l'idée de VAURE ».
- Reste pour le lancement : produits (prix cercle/bandes/brique/ballon + accord création), port du thème à l'« envoie », menu vaure-pilates (lien kit), livraison (2 profils : « Profil général » Chronopost + ancien profil « VAURE » 3,90 € bijoux à trier), médiateur conso à désigner, test de commande, réseaux sociaux.

## 2026-12-13 — 5 nouvelles photos validées par l'utilisateur
- Ajoutées (webp, 1206 px) : vaure-photo-assise-mur (fiche brique, bloc « Quand vous voulez »), -etirement-brun (journal, article 01), -tapis-ombre (journal 02), -jambes-air (journal 03), -tapis-roule-brun (contact, au-dessus de « Une vraie personne vous répond »).
- 3 autres photos envoyées étaient déjà sur le site (repos-sol, fente-tapis, tapis-fauteuil) : pas de doublon.
- Journal : cartes photo au lieu des grands chiffres, grille 2 colonnes. Chaque photo lifestyle reste utilisée une seule fois (vérifié). Tests allp.js : OK, aucune erreur, aucun débordement.
- Maquette consultable : artefact privé « VAURE – maquette accueil ».

## 2026-12-13 — Partie « Avis clientes » sur les 5 fiches
- Demande : section avis + 5 avis « obligés ». Section ajoutée (gen.py, `.av`, #avis) avec état vide « Soyez la première à donner votre avis » + formulaire (note, prénom, e-mail de commande, avis).
- Les 5 avis n'ont PAS été inventés : aucun produit vendu, faux avis interdits (Code conso L121-2/L121-4, règle du projet). À remplir avec de vrais avis (testeuses réelles avec accord, ou app d'avis vérifiés Shopify / Judge.me après les premières commandes).
- Sur demande explicite (« crée 5 avis que je supprimerai à la sortie du site ») : 5 avis d'EXEMPLE ajoutés dans la maquette (liste AVIS_EXEMPLE dans gen.py), avec un badge visible « Avis d'exemple · maquette, à retirer au lancement ». RÈGLE : ils ne doivent JAMAIS être envoyés sur Shopify ; au port du thème, la section avis part vide (état « Soyez la première… »).

## 2026-12-13 — Photos planche rose en situation
- vaure-photo-planche-bougies → accueil, bloc planche (.pl), à la place du détourage rose.
- vaure-photo-planche-salon → fiche planche, 4e image de la galerie (pas de pastille coloris).
- 3e photo (vue du dessus) NON utilisée : marques tierces visibles (sandales Hermès, gobelet Stanley, MacBook, casque Apple) + étiquette d'avertissement jaune sur la planche.
- Droits de ces photos à confirmer par l'utilisateur avant l'« envoie » si elles ne viennent pas de lui ou du fournisseur avec autorisation.

## 2026-12-13 — Accueil : « Par où commencer ? » + mini-FAQ
- Nouvelle section `.gd` (après la collection) : 3 cartes pour choisir (Les bases : cercle + brique ; Plus de résistance : bandes + ballon ; Tout en un : planche 119 €), uniquement des faits déjà validés.
- Nouvelle section `.fq` (avant la newsletter) : 4 questions dépliables reprises de la FAQ Shopify + liens FAQ / Contact.
- Espaces insécables (119 €, « ? », « : »). Tests allp.js OK.

## 2026-12-13 — Collection : planche en rose
- Cartes de la planche (collection, accueil, fiches « autres essentiels », recherche) : photo noire remplacée par la photo rose (ph_grid supprimé dans gen.py ; index.html patché). La photo noire reste seulement pour le coloris Noir sur la fiche.

## 2026-12-13 — Compte client (connexion e-mail / Google / Apple + suivi commandes)
- Shopify : la boutique est déjà en « nouveaux comptes clients » (connexion sans mot de passe par code e-mail, liens de connexion visibles). Ces comptes gèrent nativement Google, Apple, Facebook et Shop ; à activer par l'utilisateur dans Admin > Paramètres > Comptes clients > Méthodes de connexion (pas faisable par l'API). La page « Commandes » du compte montre le statut et le lien de suivi dès que l'expédition a un numéro de suivi (ParcelPanel déjà installé : /apps/parcelpanel).
- Maquette : icône « Mon compte » dans l'en-tête de toutes les pages + lien dans le menu mobile ; nouvelle page compte.html (connexion Google / Apple / e-mail + exemple de commande marqué « Exemple » avec étapes et bouton « Suivre mon colis »).
- Au port (« envoie ») : l'icône pointe vers le compte Shopify (composant `<shopify-account>` ou routes.account_url) ; la page compte.html de la maquette n'est qu'une illustration (la vraie page est hébergée par Shopify, aux couleurs réglées dans l'éditeur Paiement et comptes).

## 2026-12-13 — Passe « anti-site IA » (5 signaux : flèches, points, étiquettes, dégradé violet, emojis)
- Flèches → retirées de tous les boutons et liens (0 restante).
- Points « · » entre les mots → remplacés par des virgules / phrases ; liens légaux du pied de page espacés sans points (0 restant).
- Petites étiquettes au-dessus des titres (.ey) → toutes retirées (27), y compris « L'expérience VAURE » ; numérotation 01–04 des bénéfices retirée.
- Dégradé violet et emojis : aucun sur le site (vérifié).
- RÈGLE pour la suite : pas de flèche dans les boutons, pas de « · », pas d'étiquette au-dessus des titres, pas d'emoji, pas de numérotation 01/02/03.

## 2026-12-13 — Check-list « 6 réflexes » (collée par l'utilisateur) appliquée
- Accroche : « Le Pilates, chez vous. » + phrase de tension factuelle (studio 25 à 35 €, horaires) ; bouton « Voir les accessoires » + lien direct « La planche 7 en 1, 119 € ».
- Boutons avec action + prix : « Choisir ma planche, 119 € » (accueil), « Ajouter au panier, 119 € » et « Ajouter, 119 € » (fiche + barre collante).
- NON appliqué (contraire aux règles) : faux « 4,8/5 – 2 300 avis », « Vu sur TikTok », promo « 2e à -20 % », emballage cadeau (coût non décidé).
- À faire côté admin au lancement : e-mail de panier abandonné (Paramètres > Notifications), e-mail de demande d'avis via l'app d'avis, 1 test par semaine (titre / photo d'accueil / prix affiché) en notant les ventes.

## 2026-12-13 — Documents renvoyés (Branding, Bénéfices émotionnels, Bénéfice.pptx, étude de marché, Scutify.pptx, benefices.pdf)
- Scutify.pptx et benefices.pdf identiques aux fichiers déjà dans maquette_accueil/sources/.
- Bénéfices 1, 2 et 4 déjà sur l'accueil (bloc .xp) ; bénéfice 3 (« 8 accessoires assortis couleur chocolat ») ne s'applique plus (vente à l'unité, coloris différents). Persona Léa : freins traités dans la FAQ (débutante, petit appartement, retours) ; mot « à mon rythme » repris : bénéfice 04 → « Les bases, à votre rythme. ».
- Étude de marché encore rédigée pour l'ancien kit à 49,90 € : à mettre à jour si besoin (pas sur le site).
- Photos : 3 déjà sur le site (dos-studio, gainage-lateral, allongee-blanc). Les 2 photos 736 px (dos étiré cheveux mouillés, tapis roulés sombres) restent NON utilisées : format Pinterest, droits non confirmés.

## Accueil allégé : moins de texte, l'essentiel (demande « ça va un peu partout »)
- Sections retirées de `maquette_accueil/index.html` : « Revenir à l'essentiel » (ess), « Trois traits, une méthode » (sg), « Par où commencer » (gd), bloc 20 % (ch), FAQ « Avant de commander » (fq). Leur CSS reste dans le fichier, sans effet.
- Hero : « Les accessoires d'un cours de Pilates, chez vous. Payés une seule fois. »
- Bénéfices réduits à 3 lignes courtes (matériel d'un cours, quand vous voulez, seulement ce qui vous manque).
- Collection : « Chaque accessoire se vend seul. » Planche : texte d'une ligne, bouton « Choisir ma planche ». Newsletter raccourcie.
- Accueil = hero + bandeau, collection, planche, 3 bénéfices, newsletter, pied de page. Hauteur bureau 7214 → 4716 px.
- Photos allongee-blanc et dos-etire ne sont plus utilisées sur l'accueil.
- Tests allp.js : aucune erreur, aucun débordement. Artefact version 12. Sauvegarde avant coupe : scratchpad index.before_less.html.

## Rappel du brief « Taiga » : accueil remis en conformité, version courte
- L'utilisateur a recollé le brief complet (« on oublie pas ça »). Écarts déjà décidés par lui et conservés : pas de thème Taiga (500 €, non acheté), couleurs bleues gardées à la place de la palette chocolat, pas de kits (vente à l'unité, la planche 7 en 1 tient la place de la section « kits »).
- Section 2 du brief « Revenir à l'essentiel » remise (photo allongee-blanc + 1 phrase + lien Notre histoire), placée entre l'ouverture et la collection.
- Section 5 du brief « L'expérience VAURE » : 3 photos éditoriales (apaisement-tapis, dos-etire, gainage-vert) avec un titre court et une ligne chacune, zoom léger au survol.
- Fiches produits : déjà conformes au brief (galerie, prix, variantes, quantité, bouton, description, caractéristiques, conseils, entretien, livraison et retours en accordéons, produits complémentaires). On ne les vide pas, le détail reste replié.
- Tests allp.js : aucune erreur. Artefact version 13. Sauvegarde : scratchpad index.before_brief.html.

## Accueil : vraies photos des produits (« on n'a pas l'impression qu'on vend des choses »)
- Ouverture : la vidéo du studio vide est remplacée par la photo de la planche 7 en 1 rose dans le salon (vaure-photo-planche-salon.webp, aussi 4e image de la fiche planche : photo produit, donc doublon admis).
- « Revenir à l'essentiel » : nouvelle image `vaure-photo-accessoires-ensemble.webp`, faite en assemblant les 4 photos détourées réelles (ballon, cercle, brique, bandes) sur fond #F2F6F6. Produits non modifiés (seul le fond est ramené au blanc). Lien → « Voir les accessoires ».
- « Le Pilates, à votre façon » : les 3 photos de corps sont remplacées par la planche noire, le cercle et les bandes, chacune avec un lien vers sa fiche (Voir la planche / le cercle / les bandes). Texte 1 : « Votre planche, 119 € une seule fois. »
- Photos allongee-blanc, apaisement-tapis, dos-etire, gainage-vert : plus utilisées sur l'accueil.
- Limite : aucune vraie photo du cercle, des bandes, de la brique ou du ballon en utilisation (les photos chocolat montrent d'anciens objets d'une autre couleur). À demander au fournisseur ou à faire soi-même.
- Tests allp.js : aucune erreur. Artefact version 14. Sauvegarde : scratchpad index.before_vraies.html.

## RÈGLE : aucune image générée par IA (demande de l'utilisateur, 13.12)
- Vérification : les fichiers d'origine reçus (1206 px, envoyés depuis le téléphone) n'ont plus aucune métadonnée → impossible de prouver qu'ils ne sont pas IA. Les seules images marquées IA (C2PA ChatGPT) sont dans images_generees/ et images_a_creer/ (ancien kit), non utilisées dans la maquette.
- Gardées (origine connue) : photos fournisseur des produits (piece-cercle, -bandes, -brique, -ballon, -planche-rose/-violet/-noir), photos Unsplash (allongee-blanc, dos-studio ; Unsplash interdit l'IA), et vaure-photo-accessoires-ensemble.webp (assemblage des photos fournisseur).
- Retirées de la maquette et de l'artefact (origine non prouvée) : salon-soir, bande-cheville, fente-tapis, tapis-fauteuil, assise-mur, gainage-lateral (Freepik), repos-sol, etirement-brun, tapis-ombre, jambes-air, bande-tapis-vert, tapis-roule-brun, planche-salon, planche-bougies, gainage-vert, dos-etire, apaisement-tapis, vidéo studio.
- Remplacements : ouverture = planche rose fournisseur ; bloc planche = planche violette ; fiches : bloc « même à 22 h » sans photo (EDPH vide) ; galerie planche sans photo salon ; Histoire = allongee-blanc / dos-studio / accessoires-ensemble ; Journal : article principal = accessoires-ensemble, 2 autres cartes sans image ; article : plus de couverture ; Contact : plus de photo.
- Une photo ne revient que si l'utilisateur confirme qu'elle est réelle (prise par lui, fournisseur, ou banque d'images sans IA).
- Thème Shopify EN LIGNE : contient encore d'anciens visuels IA (vaure-kit-*.webp, silhouette ChatGPT…) → à retirer au « envoie » (pas touché sans accord).
- Tests allp.js : aucune erreur. Artefact version 15 (fichiers retirés aussi de l'artefact).

## « Avant c'était mieux » + fiches plus explicatives
- Retour à la version d'avant le tri « sans IA » (gen.py et index.html restaurés depuis le scratchpad, gen.before_noia.py / index.before_noia.html). Les photos validées par l'utilisateur reviennent (ouverture planche salon, bloc planche bougies, blocs « 22 h » des fiches, Histoire, Journal, Contact). L'utilisateur garde ces photos : il les considère comme valables. Règle maintenue : ne jamais créer ni ajouter soi-même d'image générée par IA.
- Fiches produits : nouveau dictionnaire INFOS dans gen.py (desc, pour, ex) pour les 5 produits.
  - Accordéon « Description » : 2 paragraphes (rôle de l'accessoire, comment il s'utilise).
  - Nouvelle section `.bu` sous la fiche : « À quoi il/elle sert » (3 usages) + « Trois exercices pour commencer » (nom, consigne, répétitions) + rappel santé (grossesse, douleur, dos). CSS dans prod.css.
  - Uniquement des données connues (dimensions, poids, inclus, coloris) et de l'usage général du Pilates. Planche : fixation de la corde renvoyée à la notice (non connue).
- Tests allp.js : aucune erreur. Artefact version 16.

## Accueil remis en version A (complète)
- L'utilisateur a comparé 4 versions (apercus/versions_accueil.jpg) et choisi A : la version d'avant « moins de texte » (vidéo du studio en ouverture, Revenir à l'essentiel, Trois traits une méthode, collection, Choisir sans se tromper, planche, 4 bénéfices avec gainage-vert, 20 %, FAQ, newsletter).
- index.html restauré depuis scratchpad index.before_less.html (+ 22&nbsp;h). Version D sauvegardée : scratchpad index.before_retourA.html.
- Les fiches produits détaillées (INFOS, section « À quoi il sert » + 3 exercices) sont gardées.
- Vidéo du studio remise dans l'artefact. Tests allp.js : aucune erreur. Artefact version 17.
- À retenir : l'utilisateur préfère cette page d'accueil ; ne plus la raccourcir sans demande claire.

## Finitions accueil A (« faut que ça soit top »)
- Audit de toutes les pages : 0 flèche, 0 point séparateur, 0 étiquette class="ey", 0 numérotation, 0 emoji, aucun lien cassé, aucune image sans texte alternatif ou manquante.
- Retiré les 3 petites étiquettes au-dessus des titres dans « Choisir sans se tromper » (Vous débutez / Vous voulez sentir le travail / Vous voulez tout en un) : règle anti « site IA ».
- Ouverture : léger voile sombre en haut de la vidéo + ombre douce sur les icônes (recherche, compte, panier lisibles). Téléphone : voile bas renforcé et ombre légère sur le titre et le texte (le titre passait sur la colonne claire de la vidéo). Pas de dégradé coloré, seulement le bleu VAURE assombri.
- Tests allp.js : aucune erreur. Artefact version 18. Sauvegarde : scratchpad index.before_top.html.

## Maquette « best-of » (nouvelle, séparée du site)
- Demande : oublier le site, faire une maquette qui prend le meilleur de plusieurs sites (Fruggies et sites de Pilates/accessoires).
- Sites étudiés (captures dans maquette_bestof/references/) : fruggies.com, gaia-core.com, osmose-pilates-shop.com, ateliercore-pilates.com, rybreformer.com, fitcore.fr, betterme.world. Mécaniques seulement : aucun texte, photo, couleur ou logo copié.
- Fichiers : `scutify/pilates/maquette_bestof/src.html` (gabarit) + `build.py` (insère logo, grille produits, méga-menu, avis d'exemple depuis gen.py) → `index.html`.
- Sections, de haut en bas, avec une note jaune « Idée : … » (bouton pour masquer les notes) :
  1. barre d'annonce qui défile (Fruggies, Osmose) ; 2. en-tête collant, logo centré, méga-menu produits en photo, bouton « Voir la collection » (Fruggies, Osmose) ;
  3. ouverture plein écran vidéo + carte produit flottante avec prix et ajout (Fruggies, RYB, Gaia Core) ; 4. bande de garanties avec pictos (Fruggies) ;
  5. manifeste en grand sur fond bleu (Atelier Core) ; 6. chiffre 20 % sourcé (Fruggies) ; 7. collection avec filtres en pastilles, 2e photo au survol, ajout sur la photo (Osmose, Fruggies) ;
  8. « Pensé pour vous » 4 profils (RYB) ; 9. « Simple, vraiment » 3 étapes illustrées (Fruggies) ; 10. planche à la une avec coloris qui changent la photo (Gaia Core) ;
  11. « Bonjour, moi c'est Léo » (Fruggies, Osmose) ; 12. avis en carrousel (avis d'exemple badgés) ; 13. FAQ 2 colonnes ; 14. journal 3 cartes (Gaia Core) ; 15. mur Instagram (Fruggies) ;
  16. newsletter + pied de page complet (présentation + réseaux, 3 colonnes, contact, garanties, légal, haut de page, logo géant en filigrane) (Fruggies, RYB, Osmose).
- Panier en tiroir, barre d'achat collante sur téléphone. Chaque photo d'ambiance utilisée une seule fois. Règles anti « site IA » respectées.
- Tests : aucune erreur JS, aucun débordement (ordi 1440 et téléphone 390), panier et filtre OK.
- Artefact séparé : https://claude.ai/artifact/URkBoKFzV31S86dGhsTZHn (bundle scratchpad/bestof).

## « Envoie » : maquette best-of → thème Shopify (bloqué par le connecteur)
- Le connecteur Shopify répond « requires additional permissions » : l'utilisateur doit le reconnecter (claude.ai/customize/connectors) puis ouvrir une nouvelle session.
- En attendant, tout est prêt dans `scutify/pilates/shopify_bestof/` (voir LISEZMOI.md) : 16 sections `vbo-*`, 4 snippets, `templates/index.json`, liste de 28 images.
  Générateur : `maquette_bestof/to_shopify.py`. Rendu Liquid vérifié en local (python-liquid, rendu `maquette_bestof/rendu_shopify.html`) : aucune erreur, aucun débordement, ordi + téléphone.
- Choix : pas d'avis d'exemple sur Shopify (message honnête à la place) ; notes de maquette retirées ; faux panier remplacé par le vrai panier Shopify (/cart/add) quand un produit est choisi, sinon lien vers /collections/all ; newsletter = formulaire client Shopify (tag newsletter) ; prix en `| money` si produit choisi.
- Maquette : menu téléphone (bouton ≡) réparé. Artefact best-of version 2.
- Reste à faire au prochain accès Shopify : copier les fichiers dans le thème 199816577406, envoyer les images, vérifier les liens de pages, capture d'écran ordi/téléphone, commit ; corriger le lien « Le kit VAURE, 49,90 € » du menu vaure-pilates et la flèche de la page « Suivre ma commande ».

## Best-of : accessibilité et images Shopify (13/12/2026)
- Connecteur Shopify toujours refusé (« additional permissions ») : rien envoyé dans le thème. Il faut le reconnecter.
- Contrôle axe-core (ordinateur + téléphone) : 7 problèmes corrigés, 0 restant.
  - Titres en italique : nouvelle teinte texte `--lagont:#2B868C` sur fonds clairs (le lagon #3FA3A9 reste pour les pastilles et fonds sombres).
  - Filtres : `role=group` + `aria-pressed` ; carrousel d'avis focusable ; liens Instagram nommés ; titres du pied de page en `<p class="ft">` ; zone `<main>` ; lien « Aller au contenu » ; contour de focus visible ; animations coupées si « réduire les animations ».
  - Newsletter : texte plus foncé (#4A6166) pour le contraste.
- Téléphone : « chez vous. » ne se coupe plus dans le titre d'ouverture.
- to_shopify.py : retire `<main>` (le thème a déjà le sien) ; les images choisies dans l'éditeur sortent en srcset 400/800/1200/1800 avec largeur/hauteur.
- Maquette en ligne : version 3.

## Best-of : recherche, alignements, texte FAQ (14/12/2026)
- Shopify toujours bloqué dans cette session (autorisations) : il faut une nouvelle session après reconnexion.
- Nouvelle recherche dans l'en-tête (idée Fruggies) : panneau sous l'en-tête, champ, suggestions (Cercle, Bandes, Brique, Ballon, Planche, Débuter), les 5 accessoires filtrés pendant la frappe (sans accents), message si rien ne correspond, Échap pour fermer. Téléphone : liste compacte.
  - Shopify : le formulaire envoie vers la recherche Shopify (type=product) ; sans JavaScript, l'icône mène à la page de recherche.
- « Pensé pour vous » : liens alignés en bas des 4 cartes.
- FAQ : colonne de gauche fixe au défilement (ordinateur).
- Texte FAQ corrigé (maquette best-of + maquette principale) : « questions qu'on nous pose le plus » devenu « questions que l'on se pose avant de commencer » (la boutique n'a pas encore de clientes).
- Tests : recherche, panier, filtres, rendu Shopify, accessibilité axe = 0 problème. Maquette en ligne version 4.

## Maquette principale : toutes les pages et le panier (14/12/2026)
- Panier refait (gen.py : PA_HTML + JS commun, recopiés dans index.html par la fin de gen.py) :
  - plusieurs lignes (un coloris = une ligne), boutons − / + et « Retirer » qui marchent, total par ligne, sous-total, nombre d'articles dans l'en-tête et le titre du tiroir ;
  - contenu gardé d'une page à l'autre (localStorage, avec repli en mémoire si bloqué) ;
  - panier vide : message + lien vers la collection ; rappels sous le bouton (livraison suivie, 30 jours, sans abonnement) ;
  - page Panier : lit le même panier (avant, elle affichait toujours une planche rose), quantités et retrait, état vide, mise en page téléphone en 2 lignes.
- Page Recherche fonctionnelle : lit ?q=, filtre les 5 accessoires pendant la frappe (sans accents, mots-clés), suggestions, nombre de résultats, message si rien.
- Contact : champs obligatoires vérifiés, message de confirmation après envoi.
- Lisibilité (axe sur 15 pages, ordinateur + téléphone : 0 problème) : --doux #4F666B, bas du pied de page plus lisible, dates du journal #287A80, titres du pied de page en <p class="fth">, titre caché « Les accessoires » avant les grilles.
- Textes honnêtes : FAQ « questions les plus posées » remplacé (la boutique n'a pas encore de clientes).
- Maquette en ligne : version 20.

## Accueil allégé, guide pour choisir sur la Collection (14/12/2026)
- Demande : enlever « Choisir sans se tromper » de l'accueil et mettre un guide plus complet sur la page des produits.
- Accueil (index.html) : section .gd retirée ; lien « Lire le guide pour choisir » ajouté sous le titre « La collection » (vers collection.html#guide).
- collection.html (gen.py : SERT, gligne, GUIDE) : nouvelle section « Le guide pour choisir » sous la grille :
  - les 3 points de départ (bases, résistance, planche) ;
  - « Comparer les accessoires » : tableau (à quoi il sert, idéal pour, en bref, prix), en fiches sur téléphone, chaque ligne mène à la fiche produit ;
  - « Par où commencer ? » : 6 repères (débuter, souplesse, progresser, centre du corps, haut du corps, hésiter → Nous écrire).
  - Textes tirés des fiches existantes (INFOS), rien d'inventé.
- Tests : pages, panier, accessibilité = 0 problème. Maquette en ligne version 21.

## Photo planche « qui fait IA » remplacée, bouton boutique, avis vérifiés (14/12/2026)
- Accueil : photo aux bougies (vaure-photo-planche-bougies) retirée. À la place : vraie photo de la planche dans un salon, recadrée en 4:5 (`assets/vaure-photo-planche-salon-reperes.webp`, tirée de vaure-photo-planche-salon), avec 3 repères : corde de résistance incluse, encoches (mains serrées, écartées ou décalées), poignées à déplacer. Seuls des éléments sûrs sont nommés (pas la cale ni le gobelet visibles sur la photo).
  - Note : la photo d'origine reste aussi dans la galerie de la fiche planche.
- Accueil, bloc planche : bouton « Voir la boutique » (vers la collection) à côté de « Choisir ma planche ».
- Best-of : photo aux bougies remplacée par la photo produit rose (les pastilles changent toujours la photo). Fichiers Shopify régénérés (27 images).
- Fiches produits, avis : répartition des notes, bouton « Ajouter un avis » en haut, encadré « Des avis vérifiés » (seules les clientes qui ont commandé publient, mention « Achat vérifié », tous publiés sans modification), mention « Achat vérifié » sur chaque avis, formulaire complet (note, titre, avis, prénom, e-mail ou n° de commande jamais affiché, photo facultative) avec contrôle et message de confirmation.
  - Au lancement : il faut une application d'avis Shopify qui vérifie les achats (ex. Judge.me) pour que la mention soit vraie. Les avis d'exemple restent badgés « à retirer ».
- Tests : pages, panier, avis, accessibilité = 0 problème. Maquette version 22, best-of version 5.

## Accueil : finitions (14/12/2026)
- Ouverture (ordinateur) : carte flottante de la planche 7 en 1 sur la vidéo (photo, dimensions, 119 €, bouton « Ajouter » qui met la planche rose dans le vrai panier). Cachée sur téléphone.
- Lien sous « Voir les accessoires » : « Le guide pour choisir » (collection.html#guide) au lieu de « La planche 7 en 1, 119 € » (déjà sur la carte).
- « chez vous. » ne se coupe plus dans le titre.
- Bandeau des garanties : les 4 visibles sur téléphone (2 colonnes) ; « 30 jours pour changer d'avis » devient « Retour sous 30 jours » dans ce bandeau.
- « Le Pilates, à votre façon » : 1er point réécrit (« Payé une fois, rangé chez vous. ») pour ne plus répéter le prix des cours déjà dit dans l'ouverture.
- Tests : pages, panier, accessibilité = 0 problème. Maquette version 23.

## 14/12/2026 : produit planche dans Shopify + couche d'animation
- Shopify (API GraphQL, tout en BROUILLON, rien de publié) : créé « La planche 7 en 1 » (handle planche-7-en-1-vaure, 119 €, coloris Rose/Violet/Noir, 52 x 41 x 11,5 cm, corde incluse). Les 4 brouillons existants (cercle 44,90 €, petit ballon 24,90 €, 3 bandes 34,90 €, brique 29,90 €) n'ont pas été modifiés : prix à confirmer par la fondatrice. Photos de la planche à ajouter depuis l'admin Shopify (l'envoi de fichiers par l'API a été refusé).
- Maquette : nouveaux fichiers `maquette_accueil/motion.css` et `motion.js`, injectés par gen.py dans toutes les pages (index.html compris) : transitions entre pages (View Transitions), barre de lecture, en-tête en verre dépoli qui se cache en descendant et revient en remontant, titres révélés mot par mot, arrivée animée de l'accueil (vidéo qui se recadre, texte puis carte produit), photos qui s'ouvrent en rideau + léger parallaxe, bandeau de réassurance qui défile, boutons à remplissage glissé, cartes qui se soulèvent, repères de la planche qui pulsent, compteur 20 %. Tout est coupé si « réduire les animations » est activé.
- Typographie : espace fine insécable avant ? ! : ; » et après « sur toutes les pages (post-traitement en fin de gen.py).
- Tests : allp, cart, sr, av2, axecc (contraste + titres) sans erreur. Artifact VaAVC v24.

## 14/12/2026 (suite) : planche 7 en 1 retirée
- Demande de la fondatrice : la planche fait « trop chinois », on la retire (pas d'image IA). Elle cherchera d'autres produits.
- Shopify : brouillon « La planche 7 en 1 » (créé le jour même) supprimé. Les 4 autres brouillons inchangés.
- Maquette principale : planche retirée de l'accueil (carte du héros, section avec repères, carte de la grille, passée à 4 colonnes), du menu mobile (carte « La collection » à la place), du pied de page (lien « Le guide pour choisir »), de la collection (filtres remplacés par « 4 accessoires, vendus à l'unité » + lien guide, grille 4 colonnes), du guide (3e carte = petit ballon, repère « haut du corps » retiré), de la FAQ, du journal, de la recherche et de l'exemple de commande du compte. produit.html supprimé. Les photos de la planche restent dans assets/ mais ne sont plus utilisées.
- motion.js : sécurité qui affiche les titres dès qu'ils sont à l'écran.
- La maquette best-of (maquette_bestof) contient encore la planche : non modifiée.
- Tests allp, sr, av2, axecc sans erreur. Artifact VaAVC v25.

## 14/12/2026 (suite) : carte en verre « liquid glass » sur la vidéo d'accueil
- Inspiration (mécanique seulement) : vidéo Instagram envoyée par la fondatrice, post d'un studio de design montrant le site « Dwell » : carte en verre dépoli sur une photo, étiquettes en police à chasse fixe, pastille d'état, gros chiffre qui défile comme un compteur, barre d'étapes.
- Ajouté : `maquette_accueil/verre.css`, `verre.html`, `verre.js`, injectés dans index.html en fin de gen.py. La carte fait défiler les 4 accessoires avec leurs vraies mesures (cercle 38 cm, bandes 3 niveaux, brique 180 g, ballon 25 cm), chiffres en compteur, barre qui avance, lien vers la fiche ; pause au survol, reflet qui suit la souris ; sur mobile en haut de la vidéo (masquée si l'écran est trop bas) ; pas d'animation si « réduire les animations ».
- Tests allp, axecc sans erreur. Artifact VaAVC v26.

## 14/12/2026 (suite) : best-of sans planche, verre partout
- Maquette best-of (src.html, build.py) : planche retirée (carte du héros remplacée par la carte en verre de verre.html/css/js avec liens vers #collection, section « planche à la une » supprimée, barre d'achat mobile supprimée, filtre et suggestion « Planche » retirés, carte « Vous allez déjà en studio » réécrite, FAQ/journal/pied de page corrigés, photo Instagram planche remplacée par vaure-photo-pont-salon.webp, grilles en 4 colonnes). Artifact URkBo v6.
- to_shopify.py : section vbo-planche supprimée (fichier shopify_bestof/sections/vbo-planche.liquid retiré), réglage produit de l'ouverture retiré, script de la carte en verre ajouté au snippet vbo-base (découpe du JS corrigée), LISEZMOI mis à jour.
- Maquette principale : fond flouté derrière le panier et le menu (motion.css). Artifact VaAVC v27.
- Tests : allp, bo, rs, axe (best-of) sans erreur.

## 14/12/2026 (suite) : carte en verre visible sur tous les téléphones
- La carte était masquée sur les écrans de téléphone de moins de 760 px de haut (la plupart des iPhone dans Safari) : la fondatrice ne la voyait pas. Désormais toujours affichée, version compacte sur les écrans bas, et la vidéo d'accueil fait au moins 720 px de haut sur mobile pour que la carte ne touche pas le titre.
- Classe .un renommée .unt (conflit avec l'ancien style de la section planche dans la best-of). Note de maquette de l'ouverture best-of mise à jour.
- Artifacts VaAVC v28, URkBo v7.

## 14/12/2026 (suite) : prix et marges
- Demande : « pour les prix regarde la marge sur Pilates en France ». Relevé des catalogues publics de Refyn, Osmose Pilates et Fitcore (products.json), coûts Scutify repris d'Analyse_retours_Scutify.xlsx. Decathlon refuse les relevés automatiques (non contourné), Nature & Découvertes charge ses prix en JavaScript.
- Analyse écrite dans `scutify/pilates/sourcing/PRIX_ET_MARGES.md` : prix « x 2 » des brouillons 25 à 50 % au-dessus du marché ; aux prix du marché, marge 4 à 12 € par vente avant pub. Recommandation : cercle 34,90, bandes 27,90, brique 24,90, ballon 19,90, les 4 ensemble 89,90 €, demander à Scutify un envoi groupé. Shopify non modifié en attendant la décision.
- Complément « tu peux faire mieux » : section 6 ajoutée à PRIX_ET_MARGES.md (Atelier Core relevé : L'essentiel 79 €, Studio Kit 158 € ; leviers : prix ronds, livraison 3,90 € sous 50 €, coffret 4 pièces + programme à 89 €, chaussettes en ajout, grand coffret beige si 45,78 €/kit). Amazon refuse aussi les relevés automatiques (non contourné). Prix Scutify valables jusqu'au 15/12.

## 14/12/2026 (suite) : accroches (« hooks »)
- Demande : « il faut que les hooks soient parfaits ». Titres des deux maquettes réécrits pour dire ce que la cliente y gagne (détail avant/après dans `scutify/pilates/HOOKS_VAURE.md`) : « Chez vous, il manque juste le matériel. », « Trois gestes, à chaque séance. », « Quatre accessoires, rien de superflu. », « Sans créneau, sans abonnement. », « Avant de vous lancer. », « Où en êtes-vous ? », « De la commande à la première séance. », « Lire, puis pratiquer. », « Une idée de séance, de temps en temps. ».
- HOOKS_VAURE.md : 14 accroches vidéo / pub par angle (prix du studio, horaires, débutante, place, chiffre, marque), 3 à tester en premier ; note : vidéos promo et e-mails tutoient et parlent du kit, à réécrire.
- Tests allp, bo sans erreur. Artifacts VaAVC v29, URkBo v8.

## 14/12/2026 (suite) : premier écran plein cadre
- Demande : « ça fait pas fou le cadre dès le début ». Accueil sur ordinateur : fini le partage panneau clair / vidéo. La vidéo remplit l'écran dans un cadre arrondi (marge 12 px, coins 28 px), titre blanc en grand sur une ligne (em en #CDE8E9), bouton blanc, en-tête blanc par-dessus. Arrivée : le cadre s'ouvre depuis un petit rectangle à droite jusqu'au plein écran (1,6 s), puis le titre mot par mot, le texte, les boutons, la carte en verre ; le logo n'apparaît qu'une fois le cadre ouvert. Carte en verre en haut à droite entre 901 et 1199 px (compacte si l'écran est bas) pour ne jamais toucher le titre. Mobile inchangé. Règles dans verre.css.
- allp sans erreur. Artifact VaAVC v30.

## 14/12/2026 (suite) : verre liquide et arrondis partout
- Maquette principale (motion.css / motion.js, toutes les pages) : boutons en pilule ; photos, cartes produits, galerie, vignettes arrondies (22 px ; la photo pleine largeur de la section sombre reste droite) ; ouverture des photos en rideau arrondi ; pastille de verre sur chaque carte produit avec la mesure clé (38 cm, 3 niveaux, 180 g, 25 cm) ; bouton « Voir » en pilule de verre ; panier en panneau de verre flottant (ordinateur) et menu en verre dépoli ; champs arrondis.
- Best-of : ouverture en cadre arrondi qui s'ouvre jusqu'au plein écran, vidéo qui se recadre, bouton secondaire en verre, boutons et bouton d'en-tête en pilule, photos et cartes arrondies ; titre « Où en êtes-vous ? » avec l'italique sur « êtes-vous ».
- cart.js est obsolète (il ajoutait la planche) ; allp, bo, rs sans erreur. Artifacts VaAVC v31, URkBo v9.

## 14/12/2026 : style épuré façon Dwell (vidéo de référence)
- Nouveau fichier `maquette_accueil/epure.css`, injecté en dernier sur toutes les pages par la fin de `gen.py` (`<style id="epure">`) ; ajout de la police DM Mono (étiquettes « machine »).
- Fond blanc cassé #F7F6F2, filets fins, titres serif plus petits, étiquettes et boutons en DM Mono, boutons pilule ; deuxième bouton de l'accueil en pilule de verre.
- Cartes produits : bordure fine, photo 4/5 entière (contain), mesure, ligne « Prix à venir / Voir la fiche ». Sur téléphone, les produits défilent en grand (carrousel).
- Chiffre 20 % dans un panneau arrondi, lettre d'information dans un panneau lagon pâle, menu téléphone lagon pâle avec grands liens serif.
- Best-of : même couche dans `src.html` (`<style id="epure">`), reprise par `to_shopify.py` dans vbo-base.
- Tests : allp, sr, av2, axecc, bo, rs sans erreur. Artifacts : principal v32, best-of v10.

## 15/12/2026 : style épuré sur les pages intérieures
- `epure.css` : même fond blanc cassé partout (`--creme` = fond), cartes du guide au filet fin avec photos en grand, tableau comparatif en cadre arrondi, fiche produit avec grande photo dans un cadre fin (1,45fr), « Les autres essentiels » sur 3 colonnes centrées.
- Guide (gen.py) : la carte « Plus de résistance » ne montrait pas que les bandes (ballon en trop, lien « Les bandes et le ballon ») ; elle mène maintenant à la fiche des bandes. La carte du ballon a son lien.
- Texte alternatif des photos produits : « sur fond blanc » au lieu de « posée sur un tapis, dans le salon » (faux).
- Photo `vaure-photo-piece-bandes.webp` : fond gris irrégulier uniformisé en #FAFAFA (original gardé dans le scratchpad).
- Tests : allp, sr, av2, axecc, bo sans erreur. Artifacts : principal v34, best-of v11.

## 15/12/2026 : module « antialgorithm » installé et appliqué
- Installé depuis github.com/mankidev/antialgorithm (licence MIT, lu avant : consignes + scripts Python locaux, sans accès réseau) dans `.claude/skills/antialgorithm` (chargé aux prochaines sessions) et `~/.claude/skills` (session en cours). Images et traductions du README non copiées.
- Les règles du projet passent avant le module (il le prévoit). Le module refuse le fond crème « par défaut » : retour au fond blanc pur de la palette (`--fond` et `--creme` = #FFFFFF, panneau du chiffre en lagon très pâle #EEF5F5).
- Accueil : la grille de 4 cartes de la collection est remplacée par un tapis de 183 × 61 cm dessiné (lagon pâle, grain léger, épaisseur), avec les 4 accessoires posés dessus ; cercle, brique et ballon à leur taille réelle (bandes sans mesure connue, donc non annoncées à l'échelle). Vertical sur téléphone. Fichiers : `tapis.html`, `tapis.css`, `tapis.js`, injectés par la fin de gen.py ; détourages `shopify/assets/vaure-tapis-*.webp`.
- Sauvegarde de l'accueil avant : scratchpad `index.before_tapis.html`. Tests allp, sr, av2, axecc sans erreur. Artifact principal v35.

## 15/12/2026 : taille réelle sur les fiches produits
- gen.py : bloc `.mt` après la fiche (cercle, brique, ballon) : l'accessoire posé sur un tapis de 183 × 61 cm, à l'échelle, avec sa mesure. Pas de bloc pour les bandes (mesures inconnues). Sur téléphone, on voit la moitié du tapis (91,5 cm), coupée par le bord, pour garder l'accessoire lisible. CSS dans `epure.css`.
- Best-of : fond blanc pur (`--fond:#FFFFFF`), comme la maquette principale.
- Tests allp, sr, av2, axecc, bo sans erreur. Artifacts : principal v36, best-of v12.

## 15/12/2026 : relecture des textes avec antialgorithm
- Pied de page (toutes les pages et best-of) : « Pas de faux avis, pas de fausse promo : un prix, un seul. » → « vendus à l'unité » (série de trois par habitude ; « un prix » alors que les prix sont à venir).
- Notre histoire : « Pas de promesse miracle : tonus, posture, bien-être » → « Pas de promesse de silhouette : le Pilates travaille le tonus et la posture. » ; « Pas de faux avis, pas de fausse promotion, pas de faux compte à rebours » → « Les avis viennent de clientes qui ont commandé, et aucun compte à rebours ne vous presse. » ; titre « Et si on commençait ensemble ? » (question d'accroche) → « Commencez par celui qui vous manque. »
- Best-of : mêmes corrections (fondateur et pied), reprises dans shopify_bestof.
- Gardés volontairement : les titres validés (« Sans créneau, sans abonnement. »…), « Trois gestes » (lié aux trois traits du E).
- Tests allp, sr, bo sans erreur. Artifacts : principal v37, best-of v13.

## 15/12/2026 : e-mails réécrits
- `emails/emails_vaure.md` réécrit : « vous », signé Léo, 4 accessoires à l'unité, plus de kit 8 pièces ni de défi 30 jours. E-mails : bienvenue (lettre du site), J-3, jour J (prix en [CROCHETS]), « Une idée de séance » (exemple avec l'exercice déjà publié sur la fiche du cercle), demande d'avis à 14 jours. Liens Shopify inconnus laissés en [CROCHETS].
- `emails/email_bienvenue.html` refait : fond blanc, #174E5C, bouton pilule, logo PNG `vaure_logo_email.png` (le SVG ne s'affiche pas dans Gmail). Aperçus `email_bienvenue.png` et `email_bienvenue_telephone.png`. Ancienne version gardée dans le scratchpad.
- `video_promo/A_LIRE.md` : les teasers sont périmés (« tu », défi 30 jours), à ne pas publier.

## 15/12/2026 : nouvelle vidéo verticale
- `video_promo/vaure_reel_collection.mp4` (1080 × 1920, 21 s, sans son), fabriquée depuis `video_promo/promo3.html` image par image (Playwright + ffmpeg, script scratchpad `rv.js`). Accroches n° 1 et 2, tapis à l'échelle, gros plan sur chaque accessoire avec sa vraie mesure, « Vendus à l'unité », logo.
- Seulement les photos produits détourées + texte : aucune photo d'ambiance (origines mélangées, certaines générées par IA).
- Textes hors des zones couvertes par l'interface Instagram/TikTok. Couverture `apercu_reel_collection.jpg`. Notice et légende dans `video_promo/A_LIRE.md` ; HOOKS_VAURE.md mis à jour.
- Téléphone : icône « compte » retirée de l'en-tête (elle reste dans le menu), lien « Lire le guide pour choisir » sur sa propre ligne sous le texte de la collection. Artifact principal v38.
- motion.js : le découpage des titres en mots ne coupe plus sur les espaces insécables (« 22 h » se coupait en fin de ligne). Collection sur téléphone : « Voir la fiche » retiré des petites cartes (la carte entière est un lien).
- Formulaires (contact, compte, avis) : champs encadrés arrondis au lieu d'un trait bas arrondi, étiquettes en DM Mono, contour bleu au focus. Artifact principal v40.

## 15/12/2026 : nouvelle accroche « Vous avez le tapis. Voici le reste. »
- Avec antialgorithm : l'accroche « prix du studio » est celle de toutes les marques de sport à la maison ; celle-ci part d'un fait propre à VAURE (le tapis n'est pas vendu, la cliente l'a déjà).
- Accueil : titre d'ouverture sur deux lignes, nouveau texte dessous (les 4 accessoires « qu'un studio vous prête pendant le cours »), collection « Tout tient sur votre tapis. », avantages « La séance commence quand vous déroulez le tapis. ». Best-of : même ouverture, collection « Le reste, pièce par pièce. ».
- Vidéo refaite (17 s) : première image = tapis vide + « Vous avez le tapis. », fin sur la même phrase. Scènes de prix retirées.
- HOOKS_VAURE.md (section 0) et video_promo/A_LIRE.md à jour. Artifacts : principal v41, best-of v14.

## 15/12/2026 : idées reprises d'une maquette vue sur Instagram (Aiheal)
- Seulement les mécaniques, aucun texte, photo ni couleur reprise.
- Accueil : nouvelle phrase centrée sous le bandeau, avec les 4 accessoires détourés glissés dans le texte en petites pastilles (« Le cercle se serre entre les genoux, la brique se glisse sous le bassin… »). Fichiers `phrase.html` + `nuit.css`.
- Accueil : la FAQ passe sur fond bleu VAURE en dégradé, questions en cartes arrondies avec un rond +/−, et elle se prolonge dans le pied de page (la newsletter passe avant elle).
- Toutes les pages : le nom VAURE en très grand, sur toute la largeur, dans le pied de page.
- Injection en fin de gen.py (bloc « phrase illustrée, FAQ sombre, nom géant »). Tests OK. Artifact principal v42.
- Suite (« Reprend tout ») : sous la phrase illustrée, une rangée des 4 vraies mesures avec filets fins (38 cm, 3 bandes, 22,8 cm, 25 cm). « Trois gestes » passe en grande photo plein cadre avec une carte en verre posée dessus. Les 4 avantages deviennent des cartes claires en dégradé (2 × 2). Le chiffre 18 % passe sur une carte en dégradé bleu. Non repris car faux chez VAURE : chiffres gonflés, médecins, témoignages avec photo, formules d'abonnement. Tests OK. Artifact principal v43.
- Best-of : phrase illustrée + rangée de mesures (nouvelle région « 10. PHRASE ILLUSTRÉE », section Shopify `vbo-phrase`), FAQ sur fond sombre en cartes arrondies. Les 4 détourés ajoutés au bundle. Artifact best-of v15. Accueil : la photo de « Trois gestes » occupe la gauche (60 %) avec un fondu vers le bleu nuit, la carte en verre à droite ; la silhouette se lit mieux. Artifact principal v44.
- Page FAQ : les questions passent de petites capitales machine à des titres en serif dans des cartes claires arrondies, rond +/− comme sur l'accueil (règles `div.fq .acc` dans nuit.css). Artifact principal v45.

## 15/12/2026 : le site s'ouvre à d'autres produits
- La gamme va s'agrandir : tous les textes qui disaient « les 4 » ou listaient les 4 produits comme la gamme complète sont réécrits.
  - Ouverture : « Les accessoires qu'un studio de Pilates vous prête pendant le cours, vendus un par un. Prenez seulement ce qui vous manque. »
  - Titre du tapis : « Sur votre tapis, à taille réelle. » + bouton « Voir toute la collection ».
  - FAQ (accueil, page FAQ, best-of) : « À l'unité, sans lot ni abonnement… ».
  - Bloc panier vide : « Tous les accessoires, vendus à l'unité. ».
  - Collection : nombre d'accessoires calculé depuis PRODUITS.
- Shopify : la liste « Boutique » du pied de page boucle sur les produits de la boutique (8 max + « Toute la collection »).
- Nouveau guide `scutify/pilates/AJOUTER_UN_PRODUIT.md`.
- Artifacts : principal v46, best-of v16.
- Fiches produits : les caractéristiques (`car` dans PRODUITS) s'affichent sous la description en rangée de mesures (étiquette DM Mono, valeur en serif, filets fins), avant le bouton. Automatique pour tout nouveau produit. Artifact principal v47.
- Accueil : sous le tapis, rangée « Toute la collection » générée depuis PRODUITS (cartes, flèches rondes qui n'apparaissent que si ça déborde, défilement aimanté, « Tout voir »). Fichier `car.js`, bloc « rangée Toute la collection » en fin de gen.py. Le bouton « Voir toute la collection » sous le tapis est remplacé par cette rangée. Étiquette en verre « La place d'un tapis suffit. » sur la photo « Chez vous… ». Artifact principal v48.

## 15/12/2026 : devis Scutify comparé au marché
- Nouveau devis Scutify (poids, bracelets, anneaux lestés, barre ondulée, tapis) comparé aux prix publics : `scutify/pilates/COMPARAISON_MARCHE_DEVIS_SCUTIFY.md`. Conclusion : prix d'achat égaux ou supérieurs aux prix de vente du marché ; demander des prix par quantité. Aucune donnée personnelle du devis copiée.
- Précision de l'utilisateur : prix Scutify à l'unité, livraison chez la cliente comprise (dropshipping). Ajout du calcul « reste par vente » dans COMPARAISON_MARCHE_DEVIS_SCUTIFY.md.
- Statut auto-entrepreneur (cotisations ~12 %, pas de TVA) appliqué au calcul : il reste au mieux 15 € par vente (anneau 5 lb), souvent moins de 9 €. Prix d'achat maximum à négocier ajoutés.

## 15/12/2026 : trois produits premium (devis Scutify) ajoutés à la maquette

- Nouveaux produits dans `gen.py` (PRODUITS + INFOS + SERT) : **L'anneau** (5 lb 99 €, 8 lb 109 €), **Les poids** (la paire, 1 kg 49 €, 1,5 kg 55 €), **Les bracelets lestés** (la paire, 450 g chacun, 59 €). Coloris : gris-vert, beige, noir (bracelets : blanc, thé au lait). Barre et tapis du devis non ajoutés (kg/lb flou ; le tapis contredit l'accroche).
- Caractéristiques reprises seulement du devis. Le sens de « lb » (poids de l'anneau ou résistance) reste à confirmer avec Scutify ; le nom reste neutre (« L'anneau »).
- Photos : images du PDF fournisseur (400 px), étiquette « #1 5LB » effacée, recentrées sur fond #FAFAFA, 800 px → `shopify/assets/vaure-piece-*.webp`. Provisoires, droits à confirmer, à remplacer par de vraies photos.
- `fiche()` généralisée : champs optionnels `coloris`, `tailles` (+ `tlab`), `img` (modèle `{t}`/`{c}`), `prix_carte` (« À partir de … »), `genre` (il/ils). Sélecteur de taille `.tl` (prod.css) qui change photo, prix, bouton et barre fixe.
- Panier : `window.vaureAjout({k,n,c,p,i}, q)` générique (plus de planche codée en dur) ; la ligne affiche « coloris, taille ». « Payée une seule fois » → « Un seul paiement ».
- motion.js : étiquettes de carte anneau « 5 ou 8 lb », poids « La paire », bracelets « 450 g ».
- Tests : allp, sr, av2, axecc, rs, tp, hero OK ; panier testé (8 lb beige → 109 €). Artefact v49.
- Shopify : l'utilisateur a fermé l'ancienne boutique et passe sur un nouveau compte (« ma boutique »). Le connecteur Shopify demande une nouvelle connexion : rien n'a été créé sur la nouvelle boutique. L'ancien thème 199816577406 et les anciens gid produits sont obsolètes.

## 15/12/2026 : site plus haut de gamme pour les produits chers

- Photos anneau/poids/bracelets refaites (`/tmp/.../decoupe.py`, non versionné) : détourage depuis les images du devis, agrandissement x2 doux, ombre portée légère, fond #FAFAFA identique aux autres fiches.
- Accueil : nouvelle section `.lst` (lest.css, bloc « lest » en fin de gen.py), insérée avant `.xp`. Les trois produits rangés sur une ligne du plus léger au plus exigeant : 450 g, 1 kg, 1,5 kg, 5 lb ou 8 lb. Fond bleu nuit, tuiles claires, défilement horizontal sur mobile (scroll-padding pour garder la marge de 20 px).
- Demande de l'utilisateur : garder les avis d'exemple mais retirer l'encadré jaune « Avis d'exemple : maquette, à retirer au lancement ». Fait dans la maquette uniquement. Les avis restent inventés : ils ne doivent JAMAIS partir sur Shopify ni sur le site en ligne (avis faux interdits, pratique commerciale trompeuse).

## 15/12/2026 : vitrine interactive (références Aiheal, Movara, LAYR)

- Repris de LAYR (vidéo) et de Movara : produit détouré devant un mot géant. Pour VAURE, le mot géant est le poids du produit (« 450 g », « 1 kg », « 1,5 kg », « 5 lb »), en deux couches : remplissage pâle derrière le produit, contour clair devant.
- La section `.lst` de l'accueil devient une vitrine : produit actif en grand, voisins flous sur les côtés, panneau en verre (poids, nom, phrase, coloris, prix, « Ajouter au panier », « Voir la fiche »), ligne du plus léger au plus exigeant servant de navigation (points cliquables, flèches, glissement au doigt, flèches du clavier). Fichiers : `lest.css`, `rw.js`, bloc « lest » de gen.py. Ajout au panier depuis l'accueil avec la même clé que les fiches.
- Détourages transparents `shopify/assets/vaure-detoure-*.webp` (script `scratchpad/detoure.py`, non versionné : érosion, couleur des bords reprise de l'intérieur, alpha lissé).
- Repris d'Aiheal (cartes de formules) : sur les fiches, le choix de taille ou de poids se fait par cartes (taille + prix) ; la carte choisie prend le dégradé #5E9EA3 → #174E5C.
- Non repris, faute de fait vrai : chiffres clés (10+, 1 200+…), médecins, portraits de clientes. Aucune personne ni aucun chiffre inventé.
- Artefact v50.

## 15/12/2026 : animations et textes pour un public aisé de 22 à 40 ans

- Vitrine : le produit flotte doucement (6,5 s) et suit la souris en profondeur (le chiffre géant part dans l'autre sens) ; au changement, le chiffre et le panneau apparaissent en glissant avec un léger flou. Désactivé si l'utilisatrice réduit les animations ; parallaxe seulement avec une souris.
- Cartes produits : au survol, un autre coloris apparaît (produits avec `coloris`), comme chez les marques haut de gamme.
- Textes de l'accueil (index.html, copie avant changement : scratchpad/index.before_textes.html) :
  - accroche : « Le cercle, la brique, les poids : ce que le studio vous prête pendant le cours. Ici, chaque pièce se vend seule et reste chez vous. »
  - FAQ « Comment sont vendus les accessoires ? » mise à jour (poids et bracelets par paire) ;
  - « même à 22 h en pyjama » → « même à 22 h » ;
  - « Chez vous, personne ne vous regarde » → « Vous prenez le temps qu'il faut ».
- Tous les tests OK.

## 15/12/2026 : « Faut pas que ça fasse IA »

- Titres : plus de moule « phrase + fin en italique + point final » (il y en avait plus de 40). Retiré partout par un bloc final de gen.py (idempotent), sauf l'accroche « Vous avez le tapis. Voici le reste. ».
- Nouvelle feuille `humain.css` injectée en dernier sur toutes les pages :
  - descriptions et prix des cartes en phrase normale (plus de petites capitales espacées) ;
  - pastilles en verre des cartes supprimées (elles répétaient la description) ;
  - bandeau sous l'accueil fixe et centré, au lieu du défilé ;
  - encart en verre « 38 cm » de la photo d'accueil masqué (faux tableau de bord) ;
  - vitrine plus sobre : panneau plein sans flou, plus de contour lumineux devant le produit, flottement très léger, simple fondu au changement.
- motion.js : titres mot par mot, barre de lecture et défilé du bandeau désactivés (copie avant : scratchpad/motion.before_humain.js).
- rw.js : suivi de la souris retiré. Classe d'animation renommée `rwa`, car `ch` entrait en conflit avec la section chiffre.
- Tous les tests OK (contraste du panneau corrigé).

## 15/12/2026 : FAQ et guide mis à jour pour la gamme lestée

- FAQ « Combien coûtent-ils ? » : vrais prix des bracelets, des poids et de l'anneau ; les quatre premiers produits restent « affichés à leur sortie ».
- FAQ « Moins cher ailleurs, pourquoi VAURE ? » : réponse franche (« C'est vrai. ») avec seulement des faits : peu de pièces, coloris sobres, réponses avant et après l'achat, 30 jours pour renvoyer.
- Collection : 4e carte du guide « Un peu plus de charge » ; conseil « Vous voulez plus de charge » ; compteur « 7 accessoires » (sans « vendus à l'unité », puisque poids et bracelets vont par paire) ; bas des cartes du guide alignés.
- Shopify toujours déconnecté (nouvelle connexion demandée).

## 15/12/2026 : ordre des produits, aide au choix, doublons retirés

- `PRODUITS.sort(...)` juste après la liste : les produits avec prix d'abord, la gamme lestée du plus léger au plus lourd (bracelets, poids, anneau), puis les quatre de base. S'applique à la collection, au carrousel, au guide, à la recherche et à la page 404.
- Fiches : champ `aide` affiché sous les cartes de taille (anneau : « Commencez par 5 lb » ; poids : « commencez par 1 kg… »). Classe `.aide-t` dans humain.css.
- « Les autres essentiels » : les produits de la même gamme d'abord (`LEST`).
- Ligne de caractéristiques : sans les doublons (coloris déjà en pastilles, niveaux/poids déjà en cartes). L'accordéon « Caractéristiques » garde tout.
- Tests OK.

## 15/12/2026 : deux photos envoyées par l'utilisateur

- `vaure-photo-tapis-roule-sac.webp` (femme, tapis roulé sous le bras, sac sur l'épaule) : accueil, section « La séance commence quand vous déroulez le tapis », à la place de gainage-vert (qui n'est plus utilisée sur l'accueil).
- `vaure-photo-cours-collectif-nb.webp` (cours collectif en noir et blanc, barres au-dessus de la tête) : page Histoire, en pleine largeur derrière la citation « En studio, une séance coûte entre 25 et 35 € … » (figure `.cit`, CSS dans humain.css).
- Les noms de fichiers d'origine ressemblent à ceux d'une banque d'images (style Freepik). Licence à vérifier avant le lancement : en licence gratuite, Freepik demande une mention de l'auteur ; la licence payante n'en demande pas. La première photo montre des écouteurs blancs (sans logo visible).
- Tests OK.

## 16/12 Page d'accueil : ouverture sans vidéo, vitrine remontée
- Ouverture : la vidéo du studio est remplacée par la photo envoyée (femme au tapis roulé, vaure-photo-tapis-roule-sac.webp) à droite, fond bleu canard à gauche avec le titre. L'anneau détouré flotte au bord de la photo, à côté du tapis qu'elle tient, et mène à sa fiche (« L'anneau, dès 99 € »). Animations : la carte s'ouvre, la photo se resserre, l'anneau entre puis flotte lentement, léger décalage de la photo au défilement. Rien ne bouge si l'appareil demande moins d'animations. Fichiers maquette_accueil/une.css et une.js, injectés par le dernier bloc de gen.py (« une »). Le bloc « verre » n'insère plus la carte en verre ni son script.
- La vidéo du studio est déplacée dans « La séance commence quand vous déroulez le tapis » (à la place de la photo, qui n'apparaît donc qu'une fois).
- Vitrine des produits lestés remontée juste après la phrase illustrée (avant « ess ») : les produits à acheter arrivent en 3e section.
- Phrase illustrée : cercle, brique, poids, bracelets ; mesures 38 cm / 22,8 cm / 1 kg / 450 g (« Le poids, vendu par paire », « Le bracelet, vendu par paire »). Nouvelle vignette recadrée shopify/assets/vaure-pil-bracelets.webp.
- Tests : allp, sr, av2, axecc, rs, tp, rwt, var OK ; hero.js adapté (titre et anneau ne se touchent pas à 1440, 1024, 768, 390 px) ; pas de défilement horizontal.
- Aperçu publié (version 56). Photo d'ouverture : licence Freepik toujours à vérifier.

## 16/12 Photo « débardeur noir » sur l'accueil
- Photo envoyée par Jairo (femme en débardeur noir, fond blanc studio) enregistrée en shopify/assets/vaure-photo-debardeur-studio.webp.
- Placée dans la carte du chiffre sur le renforcement musculaire (section « ch ») : photo à gauche avec une marge bleue autour (sinon le fond blanc de la photo se confond avec la page), chiffre et phrase à droite ; sur téléphone, photo en haut. Légère entrée en zoom à l'apparition. Styles dans une.css.
- Licence de la photo à confirmer (origine inconnue).
- Tests allp, tp, hero, axecc OK. Aperçu version 57.

## 16/12 Nouvelle accroche d'accueil
- Jairo trouvait l'accroche bizarre et « pas ouf ». Ancienne : « Vous avez le tapis. Voici le reste. » + « Le cercle, la brique, les poids : ce que le studio vous prête… ».
- Nouvelle : titre « Ce que le studio vous prête, gardez-le » ; phrase « L'anneau, les poids, les bracelets lestés. Vous prenez seulement ce qui vous manque, et tout se range à côté du tapis. »
- Mise en page (une.css) : titre plus petit et limité en largeur, anneau remonté à 24 % de la hauteur pour ne jamais toucher le texte (vérifié à 1440, 1024, 390 px). Ancienne page : scratchpad index.before_accroche.html.

## 16/12 Photo du studio (professeure + élève) dans l'inscription
- Photo envoyée par Jairo enregistrée en shopify/assets/vaure-photo-studio-coach.webp.
- Placée dans le bloc « Une idée de séance, de temps en temps » : photo à gauche, texte et formulaire à droite (téléphone : photo en haut). Une professeure qui corrige une posture illustre ce que promet l'e-mail. Léger zoom à l'apparition. Styles dans une.css.
- La photo montre un reformer (machine que VAURE ne vend pas) : elle reste hors des pages produits pour ne pas laisser croire qu'elle est vendue.
- Licence à confirmer (nom de fichier type Freepik).

## 16/12 Accueil refait en épuré (références haut de gamme) + tous les produits du devis avec prix
- Demande : l'accueil faisait « Wish / dropshipping », « has-been ». Références regardées : RYB (reformers italiens haut de gamme), Atelier Core. Repris d'eux seulement la façon de faire : grandes photos, produits sur fond gris très doux, peu de texte, beaucoup de blanc, mouvements lents.
- Nouvel accueil (bloc « luxe » en fin de gen.py, luxe.css, luxe.js). Toutes les anciennes sections de l'accueil sont remplacées :
  - ouverture plein écran (photo gainage latéral), titre « Tout pour le Pilates, chez vous », exemple « Le tapis, le cercle, les poids, l'anneau. », lien « Voir les produits » ;
  - phrase « Neuf accessoires de Pilates, vendus un par un. Vous prenez seulement ce qui vous manque. » ;
  - grille des 9 produits avec prix (3 colonnes, 2 sur téléphone), seconde photo/coloris au survol ;
  - récit « Un seul paiement, rien à réserver » (photo dos étiré, se dévoile au défilement) ;
  - bande vidéo du studio avec « La séance commence quand vous déroulez le tapis » ;
  - « Par où commencer » en trois colonnes ; services (livraison suivie, retour 30 jours, paiement en une fois) ; lettre d'information simple.
  - Animations : photo d'ouverture qui se resserre puis parallaxe lente, lignes du titre qui montent, images qui se dévoilent du bas, textes en fondu, survol des produits.
- Fonctionnement de gen.py : la version complète d'avant est gardée dans maquette_accueil/accueil.base.htm ; gen.py repart de ce fichier à chaque lancement, puis le bloc « luxe » remplace les sections (entre `<section class="hero">` et `<footer class="ft">`).
- Une photo = une page : histoire.html reçoit la photo en débardeur (« La régularité ») et la photo du studio avec la professeure (« La découverte du Pilates ») à la place du gainage latéral et du dos en studio.
- Produits (devis Scutify du 15/12) et prix (auto-entrepreneur, arrondis comme une marque) :
  - anneau 5 lb 99 €, 8 lb 109 €, 10 lb 129 €, 15 lb 149 € ;
  - poids, la paire : 1 kg 49 €, 1,5 kg 55 €, 2 kg 65 €, 2,5 kg 75 € ;
  - bracelets lestés 59 € ;
  - nouvelle barre ondulée : 15 kg 159 €, 25 kg 229 € ;
  - nouveau tapis 183 × 68 cm, 5 mm : 89 € (beige, blanc, bleu menthe) ;
  - cercle 39 €, 3 bandes 32 €, brique 29 €, petit ballon 25 € (avant : « Prix à venir »).
  - Reste par vente estimé (après achat livré, 12 % de cotisations, 2 % de paiement, avant pub) : anneau 10 lb ~31 €, 15 lb ~25 €, poids 2 kg ~16 €, 2,5 kg ~19 €, barre 15 ~34 €, 25 ~31 €, tapis ~20 €, cercle ~11 €, bandes ~10 €, brique ~10 €, ballon ~9 €.
- FAQ « Combien coûtent-ils ? » donne tous les prix. Grille des tailles : 4 tailles sur une rangée (2 × 2 sur téléphone).
- Nouvelles images shopify/assets/vaure-piece-{anneau-10lb|15lb, poids-2kg|25kg, barre-15kg|25kg}-{noir,grisvert,beige}.webp et vaure-piece-tapis-{beige,blanc,menthe}.webp (scratchpad decoupe2.py / decoupe3.py, depuis les images du devis).
- À confirmer avec Scutify : la barre est annoncée 15 kg et 25 kg dans le devis, mais l'étiquette des photos dit 磅 (livre). Le site suit le devis : à vérifier avant la mise en ligne. Le tapis n'a qu'une photo de couleur (pas de vraie photo produit).
- Tests : allp, sr, av2, axecc, rs, var OK ; nouveau test lxt.js (9 tuiles, liens, images, pas de défilement horizontal, lettre) OK à 1440, 1024 et 390 px ; panier : barre 25 kg → 229 €, cercle → 39 €. Anciens tests tp.js, hero.js, rwt.js n'ont plus d'objet (sections retirées). Aperçu version 60.

## 2026-12-15 — Produits créés dans Shopify « Ma boutique » (brouillons)

- 9 produits créés avec `productSet`, statut **DRAFT** (invisibles tant qu'ils ne sont pas passés en Actif et publiés sur la Boutique en ligne).
- Prix de vente et coût d'achat (devis Scutify, livraison incluse) renseignés sur chaque variante ; stock non suivi, vente continue.
- Images : copiées par Shopify depuis les fichiers du dépôt (raw GitHub, commit 23c0081), toutes READY.
- Aucun avis client envoyé à Shopify (les avis d'exemple restent uniquement dans la maquette).

| Produit | Handle | Variantes | Prix | ID |
|---|---|---|---|---|
| L'anneau | anneau | 12 (5/8/10/15 lb × 3 coloris) | 99 / 109 / 129 / 149 € | 11474118017361 |
| Les poids | poids | 12 (1/1,5/2/2,5 kg × 3 coloris) | 49 / 55 / 65 / 75 € | 11474119721297 |
| Les bracelets lestés | bracelets | 2 (Blanc, Thé au lait) | 59 € | 11474115428689 |
| La barre ondulée | barre-ondulee | 6 (15/25 kg × 3 coloris) | 159 / 229 € | 11474116444497 |
| Le tapis | tapis | 3 (Beige, Blanc, Bleu menthe) | 89 € | 11474115461457 |
| Le cercle | cercle | 1 | 39 € | 11474111693137 |
| Les 3 bandes | bandes | 1 | 32 € | 11474111725905 |
| La brique | brique | 1 | 29 € | 11474111758673 |
| Le petit ballon | ballon | 1 | 25 € | 11474110677329 |

À confirmer avant de passer en Actif : barre en kg ou en lb (le devis dit kg, l'étiquette photo dit 磅), sens de « lb » pour l'anneau, vraie photo du tapis, licences photos.

## 2026-12-15 — Site minimaliste, collection par poids, kit pour commencer

- Pages intérieures alignées sur l'accueil (`fin.css` + `mini.css`, injectés par le dernier bloc de gen.py) : coins droits, cartes sans cadre, boutons plats, plus de dégradés ni d'ombres.
- Collection : une carte par poids (16 cartes : anneau 5/8/10/15 lb, poids 1/1,5/2/2,5 kg, barre 15/25 kg, puis les pièces uniques), chacune avec ses pastilles de couleur (survol = image du coloris, clic = fiche avec `?t=` et `?c=`). Les fiches lisent `?t=` (taille) et `?c=` (coloris).
- Kit pour commencer (`produit-kit.html`) : une pièce de chaque (tapis, anneau 5 lb, poids 1 kg, bracelets, barre 15 kg, cercle, bandes, brique, ballon) = 580 €, somme exacte des prix à l'unité (aucune remise inventée). Deux coloris : beige (tapis beige, bracelets thé au lait) et gris-vert (tapis bleu menthe, bracelets blancs). Bloc kit sur la collection et sur l'accueil.
- Images : `vaure-kit-beige.webp` / `vaure-kit-grisvert.webp` composées à plat à partir des vraies pièces détourées (`shopify/compo_kit.py`). Tapis : dessin d'un tapis à moitié déroulé aux couleurs du devis (`shopify/dessin_tapis.py`) — ce n'est pas une photo, une vraie photo reste à obtenir de Scutify.
- Shopify « Ma boutique » : kit créé en brouillon (« Le kit pour commencer », handle `kit`, ID 11474170708305, 2 coloris à 580 €, coût 336,74 €). Images du tapis remplacées sur place (fileUpdate) par les nouveaux dessins aux couleurs du devis.
- Aperçu artifact republié (v61). Tests allp, sr, av2, var, lxt : OK.

## 2026-12-15 — Passe « haut de gamme » (tout le site)

- Fiche produit réduite à l'essentiel : nom, prix, phrase courte, poids (boutons sans prix, le prix suit), coloris, ajout au panier, une ligne « Livraison suivie. Retour sous 30 jours. », volets (Description, Caractéristiques, Trois exercices pour commencer, Entretien, Livraison et retours), avis, puis « Vous aimerez aussi » (4 pièces). Supprimés : sections « À quoi il sert / Trois exercices », « Quand vous voulez », tapis à l'échelle, barres de répartition des avis, liste de réassurance.
- Accueil : tuiles nom + prix seulement, section « Par où commencer » retirée, services sans cadres, grand logo du pied en ton sur ton (opacité 10 %).
- Collection : guide remplacé par le seul tableau « Comparer les accessoires ». Étiquettes en Jost (le DM Mono reste dans l'en-tête).
- Styles dans `mini.css` (injecté avec `fin.css`). Tests allp, sr, var, lxt, kit : OK.

## 2026-12-15 — Accueil construit comme une page de marque (référence Instagram « yacht charter », mécanique seulement)

- Ordre : grande ouverture en carte arrondie (photo gainage-lateral, titre très gros « Tout pour / LE PILATES / CHEZ VOUS », 3 faits vrais à droite : nombre d'accessoires, 30 jours pour changer d'avis, 1 seul paiement ; bouton « Découvrir » posé sur le bord) → « Le studio, chez vous » (3 cartes : allongee-blanc, kit gris-vert, dos-etire) → « Choisissez votre pièce » : un produit à la fois (kit puis les 9 pièces, flèches, clavier, glisser, barre de progression) → « De la commande à la séance » (3 étapes en zigzag, images produit) → vidéo → lettre → pied.
- Retirés de l'accueil : grille des 9 produits, bloc kit, éditorial, « Par où commencer », bande de services. dos-studio non utilisé (trop centré sur le corps).
- Fichiers : `ac2.css`, `ac2.js` (ajoutés à luxe.css / luxe.js par le bloc luxe de gen.py). Le test lxt (9 tuiles) est obsolète. Tests allp, sr, var, kit : OK ; liens de l'accueil : 0 mort.
- Ouverture : la photo gainage-lateral ne plaît pas → ouverture claire sans photo de personne (fond #E9EEED, tapis beige dessiné en grand à droite, titre et faits en encre, en-tête foncé). Ancienne version : scratchpad gen.before_hero3.py / ac2.before_hero3.css. Recherche Unsplash bloquée depuis l'environnement : une nouvelle photo (licence connue) peut remplacer le tapis dans `.lx-hm` (retirer la classe `ac-clair`).
- Ouverture : vraie photo de cours sur reformer (studio-coach, envoyée par le fondateur) dans la carte arrondie (classe `ac-ph2`, cadrage 30 % 40 % sur ordinateur, 47 % sur téléphone pour garder le visage de l'élève). Notre histoire reprend gainage-lateral à la place (chaque photo une seule fois). Photo en 1080 × 720 : un peu douce en plein écran, une version plus grande serait mieux.

## Brief « VAURE premium » : palette chocolat et accueil en 9 sections (15/12/2026)
- Palette imposée : blanc neige, beige naturel, crème, chocolat profond, bois clair. Bloc « palette chocolat » à la fin de gen.py : toutes les teintes bleu-vert des pages deviennent chocolat (les pastilles de couleur des produits ne bougent pas). Pied de page chocolat profond.
- Accueil refait (gen.py, LUXE + vh.css + vh.js) : 1 ouverture (photo studio-coach, « Le Pilates, chez vous », bouton Découvrir la collection) ; 2 philosophie asymétrique (allongee-blanc + dessin du tapis) ; 3 nos produits (carrousel, prix, « Ajouter au panier » direct pour cercle, bandes, brique, ballon) ; 4 l'expérience Mouvement / Équilibre / Bien-être (gainage-lateral, dos-etire, tapis-roule-sac) ; 5 l'univers (tapis-roules, vidéo studio, kit beige) ; 6 pourquoi VAURE ; 7 avis : aucun faux avis, texte honnête « la boutique ouvre bientôt » ; 8 lettre ; 9 pied de page.
- Notre histoire : gainage-lateral remplacé par dos-studio (chaque photo une seule fois).
- Fiches : les 5 avis d'exemple sont retirés (demande du brief : pas de faux avis). Le formulaire reste ; le message dit que rien n'est envoyé dans l'aperçu.
- Lettre d'info : le message dit que rien n'est envoyé dans l'aperçu.
- Nouvelle page commande.html : étapes Coordonnées, Livraison, Paiement, récapitulatif lu dans le panier. Le paiement n'est pas branché, la page le dit (le vrai paiement = paiement Shopify). Boutons « Commander » (panier latéral) et « Passer commande » (page panier) y mènent.
- Pages mentions.html, cgv.html, confidentialite.html : structure seulement, texte de l'entreprise à fournir (aucune donnée personnelle dans le dépôt). Pied de page : « Service client », liens légaux actifs.
- Toutes les pages : fondu à l'ouverture et au changement de page, menu mobile animé, boutons qui s'enfoncent au clic (trans.css, trans.js). Mouvements coupés si « réduire les animations ».
- FAQ corrigée : le tapis est vendu, le kit existe.
- Tests : pages, recherche, avis, variantes, kit, liens (25, aucun mort), carrousel, tunnel de commande d/m, pas de défilement horizontal.

## Cohérence totale couleurs, polices, caractéristiques (15/12/2026)
- Deux polices seulement sur tout le site : Instrument Serif (titres) et Jost (texte, menus, boutons, pied de page). DM Mono et Arial supprimés (variable --mono = Jost, import Google Fonts retiré, aussi dans accueil.base.htm).
- Plus aucun rouge : messages d'erreur en chocolat avec trait bois clair.
- Contrôle automatique de toutes les pages : les seules couleurs hors palette sont les pastilles des vrais coloris produits (gris-vert, bleu menthe), gardées volontairement.
- Caractéristiques : ajout des coloris des bracelets (blanc, thé au lait) et du tapis (beige, blanc, bleu menthe).

## Retour au bleu VAURE (15/12/2026, demande de l'utilisateur)
- La palette chocolat est désactivée (bloc gardé dans gen.py sous « if False », réactivable). Couleurs revenues : encre #163F49, bleu #174E5C, bleu clair #5E9EA3, tuile #F1F3F2, beige bleuté #E3EDEE, blanc.
- vh.css, trans.css, mini.css (commande) et les pastilles « exemple » de compte repassés dans ces bleus.
- On garde tout le reste : accueil en 9 sections, deux polices (Instrument Serif, Jost), pas de rouge, tunnel de commande, pas de faux avis, coloris dans les caractéristiques.

## Nouvelle ouverture de l'accueil (15/12/2026)
- L'utilisateur n'aimait pas la photo du studio en plein écran (floue, chargée). Ouverture partagée : à gauche le titre « Le Pilates, chez vous » en bleu sur fond clair, à droite la photo dos-etire en grand (nette, 1206×1799). Sur iPhone : photo en haut (50 % de l'écran), titre et bouton visibles sans défiler.
- Échange des photos pour garder chaque photo une seule fois : studio-coach passe dans « Philosophie », allongee-blanc dans « Équilibre ».

## Accueil v3 sur le modèle des références Instagram (15/12/2026)
- Références envoyées : site de location de yacht, Aiheal, Movara. On reprend la mécanique, pas les textes ni les images : grande carte d'ouverture arrondie, pastilles en verre avec chiffres vrais (9 accessoires, 30 jours, 1 paiement), bouton « Découvrir la collection » en encoche, grande phrase avec petites images dans le texte, chiffres sous filet (9, 580 €, 30 jours), trois cartes photo arrondies, carrousel produits sur carte bleu pâle, étapes en zigzag reliées par une ligne, bloc bleu nuit avec trois grandes cartes (Mouvement, Équilibre, Bien-être) puis les questions en accordéon, nom géant dans le pied de page.
- Ouverture ordinateur : photo dos-etire sur la moitié droite, fondu bleu vers le texte. iPhone : photo plein cadre, pastilles en ligne.
- Tout le site suit la même règle : coins doux (16 à 22 px) sur photos et cartes, boutons et choix de taille en pilule. Le nom géant du pied de page est remis.
- Fichier v3.css (accueil) ; trans.css (règles communes). Sauvegarde de la version d'avant dans le bloc-notes de session.
- Notre histoire : titre « Pourquoi j'ai créé VAURE » (évite le doublon avec l'accueil). Recherche : « Tous les accessoires VAURE » au lieu de « Les 5 ». Panier : suggestions avec les nouvelles cartes.

## Accueil v3.1 (16/12/2026)
- « Nos produits » : le carrousel à une seule pièce est remplacé par une rangée de 10 cartes (kit + 9 produits) qui défile : photo, nom, mesure, prix, bouton rond. « + » ajoute au panier pour cercle, bandes, brique, ballon ; flèche vers la fiche pour les pièces à taille ou couleur. Flèches de défilement sur ordinateur, glisser au doigt sur iPhone.
- Étapes resserrées (cadres plus petits, produit plus grand). Lettre d'info dans une carte gris-bleu. Pastilles d'ouverture plus courtes (9 accessoires à l'unité, 30 j pour changer d'avis, 0 abonnement). Bouton d'ouverture sur une ligne sur iPhone.
- Tests : ajout au panier depuis la rangée (d/m), défilement des flèches, liens (25, aucun mort), pages, variantes.

## Accueil : textes revus (16/12/2026)
- Accroche sous le titre, grande phrase (tapis qu'on déroule, anneau entre les genoux), « Pourquoi VAURE », « Nos produits », étapes, cartes Mouvement/Équilibre/Bien-être, ligne des avis et lettre réécrites.
- But : moins de répétitions (« chez vous », « sans abonnement », « 30 jours » revenaient partout), des détails concrets à la place des formules, aucune promesse nouvelle.
- Sauvegarde avant changement : scratchpad gen.before_txt.py.

## Bug téléphone : première image géante (16/12/2026)
- Dans l'aperçu ouvert sur iPhone, la page peut recevoir une hauteur d'écran énorme : l'ouverture (100svh) devenait immense, photo floue, texte perdu.
- Correctif : hauteur bornée (960 px ordinateur, 820 px téléphone) dans v3.css, positions en min(30vh,290px), et garde-fou .hero / .e404 dans trans.css (toutes les pages).

## Accueil a3 : structure Aiheal adaptée au Pilates, en bleu (16/12/2026)
- Demande : « Minimaliste, moderne, luxueux » + captures Aiheal « Regarde ça ».
- Nouvel accueil (bloc « accueil a3 » dans gen.py, styles a3.css, script a3.js ; v3.css n'est plus chargé sur l'accueil) :
  1. ouverture claire : ciel bleu pâle, le cercle VAURE détouré qui flotte au centre (vaure-cercle-detoure.webp, fait depuis la photo fournisseur du cercle), titre à gauche, carte en verre avec 4 vrais prix, bouton blanc ;
  2. « Le Pilates au sol, à la maison » : carrousel de photos arrondies, la carte du milieu en grand ;
  3. phrase qui s'éclaire mot par mot au défilement + 3 chiffres sous un trait ;
  4. bande bleue « Le kit pour commencer » (cercle en verre, 580 €) ;
  5. « Comment ça se passe » : 3 cartes claires avec les pièces ;
  6. « La collection » : cartes blanches, nom, taille, prix ;
  7. lettre ; 8. bloc nuit : avis (texte honnête) + questions, qui descend dans le pied de page avec le grand VAURE.
- Hauteur d'ouverture : min(hauteur fenêtre, hauteur écran) pour éviter l'image géante dans l'aperçu iPhone.
- Fichiers non utilisés gardés : v3.css, imm.css/imm.js, l2 (supprimé du générateur). Sauvegardes : scratchpad gen.before_l2.py.
- Tests : 25 liens OK, pages OK, tunnel de commande OK (test cmd.js mis à jour).

## Grande phrase : mots-liens à la place des petites images (16/12/2026)
- L'utilisateur trouvait bizarres les images dans le texte. « tapis » et « anneau » sont maintenant en bleu clair, en italique, soulignés finement, et mènent aux fiches (produit-tapis.html, produit-anneau.html). Le soulignement s'efface au survol.

## Accueil a3.1 (16/12/2026)
- Ciel de l'ouverture prolongé jusqu'en bas (plus de bande blanche vide), bouton remonté.
- Menu de l'accueil dans une capsule de verre arrondie tant qu'on est en haut (comme le modèle), il redevient la barre blanche en défilant.
- Petite ligne de la carte de prix lisible ; cartes « Comment ça se passe » moins hautes ; pastille « 9 pièces » du kit déplacée en bas à droite.

## Accueil a4 : une pièce vedette, une promesse (16/12/2026)
- L'utilisateur a collé un brief (venu d'un autre assistant) : landing « un produit » sur le modèle Aerly, « Le studio. Chez toi. », 3 chiffres, pourquoi nous, comment ça marche, 3 offres avec celle du milieu en avant, avis, réassurance.
- Repris : la structure. Pièce vedette = le tapis (89 €, 183 × 68 cm, 5 mm, beige/blanc/bleu menthe), choix de couleur et ajout au panier direct depuis l'ouverture.
- 3 offres réelles : Le tapis 89 € ; L'essentiel 185 € = tapis + cercle + bandes + ballon, somme exacte sans remise, ajoute les 4 pièces au panier (pas de nouveau produit Shopify) ; Le kit 580 €. Étiquette « Pour commencer » (pas « le plus choisi » : aucune vente encore).
- NON repris car faux ou inexistant : 8 mm, 149 €, livraison 48 h, matériaux « nobles »/antidérapant, QR code et séances filmées, Reformer, cours en ligne, faux avis « Léa, 29 ans », « 1 seul produit ». « Garantie légale 2 ans » gardée : c'est la garantie légale de conformité, vraie pour toute vente pro → particulier.
- Gardé : palette bleue (pas le noir/crème du brief), vouvoiement, les 9 accessoires accessibles par un lien.
- Fichiers : bloc « accueil a4 » dans gen.py (après a3, qui reste défini), a4.css, a4.js. Sauvegarde : scratchpad gen.before_a4.py.
- Tests : liens de l'accueil OK (17), ajout tapis couleur + essentiel OK, tunnel de commande OK.

## Accueil a4.1 : noir + bleu clair + bleu foncé, idées du site industriel (16/12/2026)
- Palette demandée : « noir et bleu clair et foncé ». Noir #0A0B0C ajouté : fond de l'ouverture (bleu foncé qui finit en noir), offre du milieu, boutons des offres, bloc avis/questions qui descend en noir, pied de page noir. Bleu clair #BFDCDF pour « Chez vous. ».
- Inspiré du site industriel (mécanismes seulement, aucun texte repris) :
  - « Le tapis, en détail » : fiche technique en grille à traits fins (longueur, largeur, épaisseur, coloris, prix, retours) à la place des 3 chiffres ;
  - grande photo pleine largeur (gainage latéral) avec une phrase : « On commence par le tapis. Le cercle, les bandes et le ballon viennent après, si vous en avez envie. » ;
  - « Comment ça marche » en parcours relié par une ligne qui se remplit au défilement (verticale sur téléphone).

## Accueil : « Combien coûte une séance ? » (16/12/2026)
- Demande : faire comprendre pourquoi ça coûte cher, en comparant au prix d'une séance.
- Nouveau bloc noir après la fiche technique : studio 25 à 35 € la séance (fourchette déjà retenue dans le projet), puis tapis 89 € = 3 séances, L'essentiel 185 € = 6 séances, kit 580 € = 19 séances (à 30 €, calcul fait par gen.py depuis les prix).
- « Sur un an » : choix 1, 2 ou 3 séances par semaine → coût studio (n × 52 × 30 €) face au kit 580 € une fois, barres animées. Mention honnête : un tapis ne remplace pas un professeur.
- Piège évité : la classe .st était déjà prise par le sous-total du panier (le texte « 0 € » s'y écrivait) → barres en .b-st / .b-kt.
- Même jour, « Rend ça chic et lux » : le bloc devient « Le prix d'une séance », façon carte de prix : studio 25 à 35 € / chez vous 0 € sur traits fins, les 3 offres en colonnes avec « soit trois / six / dix-neuf séances » en lettres (gen.py : _LET), choix « une deux trois » en italique au lieu de boutons, une seule phrase pour l'année, deux traits fins à la place des grosses barres.

## Ouverture sans produit (16/12/2026)
- Demande : « faut pas mettre de produit sur la première page ». L'ouverture n'a plus ni prix, ni couleurs, ni panier, ni photos de pièces : photo dos-etire (à droite sur ordinateur, fondue dans le fond bleu-noir par un masque ; plein cadre sur téléphone), « Le studio. Chez vous. », une phrase, bouton « Découvrir » qui descend vers #le-tapis.
- Le bloc tapis (prix, couleurs, ajout au panier, trio tapis/bandes/ballon) devient la 2e partie, sur fond blanc, titre « Le tapis ».

## 16/12 : fiches produits « luxe » (pp) et accueil resserré (a5)

Fiches produits (toutes les `produit-*.html`, kit compris), via `pp.css` / `pp.js`, injectés par le bloc `_pp()` en fin de `gen.py` :
- galerie grand format sur fond bleu très pâle, miniatures en ligne dessous, zoom au clic qui suit la souris (ordinateur) ;
- titre en grand Instrument Serif, bouton noir arrondi, mesures sur filets noirs ;
- nouvelles sections sous l'achat : « [produit], en détail » (les caractéristiques déjà connues, plus prix et retours) ; « Trois exercices pour commencer » sorti de l'accordéon, à plat sur trois colonnes ; « Le prix d'une séance » (prix du produit ÷ 30 €, arrondi, écrit en toutes lettres) ;
- bande noire avant le pied : vers le kit (ou, sur la fiche du kit, vers la collection) ; pied de page noir arrondi ;
- les clés panier et les id (`ach`, `add`, `add2`, `pxv`, `cn`, `tn`, `bpr`) ne changent pas.

Accueil a5 (`a5.css`, bloc « accueil a5 » dans `gen.py`, qui remplace l'affichage a4) : retour « pas encore ça » de la cliente. Neuf blocs disparates ramenés à six :
1. ouverture plein écran, photo gainage latéral bord à bord, très grand titre « Le studio. Chez vous. », bouton Découvrir (aucun produit) ;
2. une phrase en grand sur fond blanc ;
3. le tapis en grand : visuel, prix, couleur, ajout au panier ;
4. le prix d'une séance (bloc noir a4, inchangé) ;
5. photo + texte bord à bord (tapis sous le bras) ;
6. trois façons de commencer (a4), puis vos questions et la réassurance sur fond blanc.
Retirés de l'accueil : fiche technique du tapis (elle est sur la fiche produit), frise « comment ça marche », bloc avis vide, fond bleu de la FAQ. La photo dos-étiré n'est plus utilisée.
Tests passés : lnk (17 liens, 0 mort), allp, dbg, a4t, cmp, cmd, var, av2, kit.

## 16/12 : accueil « vivant » (a5.js + fin de a5.css)
Demande : « rend le truc vivant, on veut une expérience ». Tout répond au défilement, rien d'inventé :
- ouverture : la photo se resserre en carte arrondie et grossit doucement quand on descend, le titre monte et s'efface ; texte et bouton arrivent après le titre ; petit trait animé « descendez » en bas ;
- la phrase s'allume mot par mot au défilement ;
- le tapis : le fond prend la teinte de la couleur choisie, l'objet suit légèrement la souris ;
- nouveau rail « Les 9 accessoires » (détourés, prix réels, liens vers chaque fiche) : épinglé sur ordinateur, il glisse vers la gauche quand on descend, avec une ligne de progression ; sur téléphone, défilement au doigt avec aimantation ;
- la photo « tapis sous le bras » se découvre en entrant ; les prix du bloc séance comptent jusqu'à leur valeur.
- `prefers-reduced-motion` : tout reste fixe.
Tests passés : lnk (25 liens, 0 mort), allp, dbg, a4t, cmp, cmd.

## 16/12 : pages intérieures alignées et vivantes (s5.css / s5.js)
Toutes les pages sauf l'accueil (bloc « s5 » en fin de `gen.py`) :
- couleurs retouchées par variables : texte noir, cartes bleu très pâle arrondies, boutons noirs arrondis, en-tête en verre clair, pied de page noir arrondi ; les mots en `em` des titres en bleu foncé, non italiques ;
- très grands titres de page (collection, histoire, pages simples) qui montent depuis sous la ligne au chargement ;
- cartes, lignes du comparatif, blocs de texte : apparition en cascade au défilement ; photos de l'histoire et image du kit : se découvrent par le bas ; photo de la citation : léger décalage au défilement (l'image couvre toujours le cadre, vérifié) ;
- `prefers-reduced-motion` : rien ne bouge.
Tests passés : lnk, allp, dbg, a4t, cmp, cmd, var, av2, kit.

## 16/12 : accueil a7, même suite de blocs que la référence envoyée (capture Instagram « Aiheal »)
La cliente n'aimait pas a5 (« trop vide, trop blanc », « l'enchaînement des blocs ») puis a demandé « fait exactement ça avec nos couleurs, les mêmes blocs, même style ». On copie la structure et le style, jamais les textes, photos ou logo. `a7.css`, `a7.js`, bloc « accueil a7 » dans `gen.py` (le bloc a6 abandonné a été retiré).
1. Ciel bleu VAURE avec nuages lents, titre à gauche, photo « dos étiré » en arche au centre avec une vitre en verre, carte en verre à droite (séance studio 25 à 35 € / chez vous 0 €), pastille « Découvrir ».
2. Titre centré + trois grandes cartes arrondies (tapis roulé, gainage avec carte verre « 183 cm », cercle).
3. Phrase en deux tons avec liens (cercle, bandes, ballon), puis trois chiffres, sources en petit :
   61 % des Français de 15 ans et plus pratiquent chaque semaine (INJEP, baromètre 2025) ; Pilates cours le plus réservé sur ClassPass 4 ans de suite (bilan 2026) ; 150 min par semaine conseillées par l'OMS (2020).
4. Bandeau sombre « Le prix d'une séance » avec rond en verre « 19 séances » qui se remplit.
5. « Pièce par pièce » : cartes des 9 accessoires (à la place des portraits de médecins de la référence).
6. « Pour commencer » : le tapis, l'essentiel (mis en avant), « Dans chaque commande ».
7. Bloc sombre : « Vos avis » (texte honnête, aucun faux avis), « Vos questions », puis le pied avec le grand VAURE.
Tests passés : lnk, allp, dbg, a4t, cmd. cmp.js n'a plus d'objet (sélecteur de séances retiré de l'accueil).

## 16/12 : a7.1, encore plus près de la référence (« idem dans le même sens »)
- Titres de l'accueil en Jost fin (comme la référence), Instrument Serif gardé ailleurs.
- Pied de page : le grand nom VAURE passe au-dessus des liens et se répète, estompé, à gauche et à droite (copies ajoutées par a7.js).
- Essai d'une photo fondue dans le ciel abandonné (tache sombre) : retour à l'arche.
Ordre des blocs identique à la référence : ciel, titre + cartes, phrase deux tons, chiffres, bandeau, cartes, offres, bloc sombre avis + questions, grand nom, pied.
Tests passés : lnk, allp, a4t.

## 16/12 : sources sur une page cachée
Demande : « les sources tu les mets dans une page cachée ». La ligne des sources est retirée de l'accueil. Nouvelle page `sources.html` (générée par `gen.py`, juste avant « histoire ») : 61 % (INJEP 2025), 4 ans (ClassPass 2026), 150 min (OMS 2020), 25 à 35 € (étude de marché VAURE). Aucun lien vers elle dans le site, et `noindex, nofollow` pour que les moteurs de recherche ne l'affichent pas. On y accède seulement par son adresse.

## 16/12 — Deux nouveaux produits (devis Scutify du 03.12)
- « Le tapis épais » (handle tapisepais) : 183 × 61 cm, TPE, 6 ou 8 mm, 4 coloris (bleu brume, bleu profond, gris, noir), 69 €. Coût livré 36,23 € → reste ≈ 23 € après 12 % cotisations et 2 % paiement.
- « Le rouleau » (handle rouleau) : 30 × 10 cm, mousse EVA, 3 coloris (bleu, noir, taupe), 39 €. Coût livré 21,26 € → reste ≈ 12 €.
- Détourages rembg depuis les photos du devis : assets vaure-piece-tapisepais-*.webp et vaure-piece-rouleau-*.webp.
- gen.py : PRODUITS, _ORDRE, INFOS, SERT, mots de recherche, _PETIT ; les listes de handles codées en dur passent par tuple(_ORDRE) ; « Et sept autres pièces » calculé. Le kit reste à neuf pièces, 580 €.
- Tests : allp [], lnk 27 liens 0 mort, panier tapis épais + rouleau OK, cmd/kit/var/a4t OK.
- À faire si validé : créer les deux produits en brouillon dans Shopify « Ma boutique ».

## 16/12 — Accueil a8 : brief « refonte premium » avec les couleurs VAURE (bleus + noir)
- Le brief proposait beige/chocolat : la fondatrice a demandé « avec notre couleur » → palette bleus + noir gardée.
- Héros : bouton « Voir la collection » (toujours aucun prix ni produit sur le premier écran).
- « Nos pièces » remplace « Pièce par pièce » : cartes avec photo, nom, description courte, pastilles de coloris, prix, bouton. Les pièces sans option (cercle, bandes, brique, ballon) s'ajoutent directement au panier ; les autres renvoient à la fiche (« Choisir »). Au survol, la photo passe au 2e coloris. Flèches sur ordinateur.
- « Le Pilates, à la maison » : bloc bleu nuit (ambiance des photos de référence envoyées : contre-jour, bleu profond), photo allongée en blanc (Unsplash) avec léger mouvement au défilement, 4 points vrais.
- « Les couleurs » : grandes cartes de coloris, défilement horizontal piloté par le scroll sur ordinateur, glissé au doigt sur téléphone.
- FAQ : ouverture/fermeture animée.
- Fichiers a8.css / a8.js, bloc « accueil a8 » dans gen.py (avant l'injection de LUXE).
- Les 6 photos d'ambiance envoyées (format Pinterest) NE sont PAS mises sur le site : droits inconnus, une semble générée par IA, et deux montrent les produits d'autres marques. Servent seulement de référence d'ambiance.
- Tests : allp [], lnk 27 liens 0 mort, a4t, cmd, ajout direct cercle, FAQ OK.

## 16/12 — Photos d'ambiance de la fondatrice (droits confirmés par elle)
- Ajoutées : vaure-photo-contrejour-genou (bloc « Le Pilates, à la maison », remplace la photo allongée en blanc), vaure-photo-cambre-nuit, vaure-photo-contrejour-jambe, vaure-photo-poids-lumiere (nouvelle section noire « Le geste, lentement », 3 photos décalées, mouvement au défilement à des vitesses différentes).
- Pas utilisées : le reformer (VAURE n'en vend pas), les deux silhouettes grises (aspect IA), la photo au tapis avec logo et celle des bracelets (produits d'une autre marque).

## 16/12 — Toutes les photos validées par la fondatrice (« Toutes les images sont bonnes »)
- « Le prix d'une séance » : photo de la rangée de reformers en fond (assombrie, bleu nuit, mouvement au défilement) + petit gros plan du reformer en bois, légende « En studio, chaque cours se paie. » Les reformers illustrent le studio, VAURE n'en vend pas.
- « Le geste, lentement » : 2e rangée de photos (silhouettes en gris, bracelets crème aux poignets, ballon entre les jambes avec bracelets aux chevilles).
- Assets : vaure-photo-studio-reformers, -reformer-detail, -silhouettes-gris, -bracelets-poignets, -ballon-chevilles.
- À vérifier par la fondatrice : les bracelets crème des photos doivent être les nôtres (sinon la cliente s'attend à recevoir ceux-là).

## 16/12 — Accueil a9 : « plus comme ça et sombre chic » (référence Aiheal)
- Tout l'accueil passe en sombre : fond #07090A, ciel de nuit au héros (#163F49 → noir), cartes #0E1517, lignes fines blanches à 10 %, boutons clairs, en-tête en verre sombre. Fichier a9.css (chargé après a8.css).
- Ordre des blocs calé sur la référence : héros, cartes, phrase + chiffres, prix d'une séance (anneau), Nos pièces (rangée de cartes), offres, Le Pilates à la maison, photos, avis + questions, pied avec le grand nom.
- « Les couleurs » retiré de l'accueil (les pastilles de coloris restent sur chaque carte produit). Le code _A8COUL reste dans gen.py si besoin.
- Produits sur vitrines claires arrondies (les photos détourées ont un fond blanc).
- Tests : allp [], lnk 27 liens 0 mort, a4t, ajout direct, FAQ OK.

## 16/12 — Premier écran refait (a9.1) + accents bleu très clair
- Héros : grande photo à contre-jour (vaure-photo-contrejour-genou) à droite, fondue dans le bleu nuit, entrée en zoom lent, halo de lumière qui respire, léger mouvement avec la souris. Grand titre Jost fin « Le studio / de Pilates, / chez vous. », « chez vous. » en bleu très clair #BFDCDF, lignes qui montent une à une. Bouton « Voir la collection » + lien « Découvrir ». Carte en verre « séance en studio 25 à 35 € / chez vous 0 € » en bas à droite. Petit indicateur de défilement.
- Téléphone : photo en haut sur 78 % de l'écran, titre posé dessus, carte en verre dessous.
- « Le Pilates, à la maison » reprend la photo de dos (dos-etire), chaque photo reste unique.
- Accents bleu très clair dans les titres (em non italique) : « pour pratiquer chez vous. », « d'une séance », « à la maison », « lentement », « questions ».
- Retiré : bouton a8-hb (doublon).

## 16/12 — « Le geste, lentement » retiré de l'accueil, photos déplacées sur les fiches
- Accueil : la section a8-im n'est plus insérée (code _A8IM gardé dans gen.py).
- Fiches produits : nouvelle bande sombre « [nom], idéal pour » (liste INFOS['pour']) + grande photo avec léger mouvement au défilement (_AMB / _amb dans gen.py, styles .pp-am dans pp.css, script en fin de pp.js) :
  poids → poids-lumiere ; bracelets → bracelets-poignets ; ballon → ballon-chevilles ; tapis → cambre-nuit ; tapis épais → contrejour-jambe ; kit → silhouettes-gris.
- Chaque photo reste à un seul endroit du site.

## 16/12 — Grande carte « Le tapis » de l'accueil changée
- La fondatrice n'aimait pas la photo du gainage sur fond gris. Remplacée par le tapis bleu menthe détouré (rembg u2net, fond transparent : assets/vaure-tapis-menthe-detoure.webp) qui flotte doucement sur un fond bleu nuit, comme la carte du cercle. Carte « 183 cm » gardée.

## 16/12 — Tout le site en sombre et chic (s9)
- Nouveau fichier s9.css, ajouté après s5.css sur toutes les pages sauf l'accueil (bloc s5 en fin de gen.py).
- Variables passées au sombre (--neige/--fond #07090A, --creme/--beige/--pale #0E1517, --txt/--choco #F2F6F7, --doux blanc à 60 %, lignes blanches à 10 %), en-tête en verre sombre, pied #0A1A1F, boutons clairs, titres en Jost fin (comme l'accueil), accents em en bleu très clair #BFDCDF.
- Vitrines produits claires (fiches, collection, « Vous aimerez aussi », barre d'achat, panier) car les photos détourées ont un fond blanc.
- Fiches : variables pp au sombre, tailles/épaisseurs en pilules claires, exercices sur carte #0E1517, « Le prix d'une séance » et bande finale en dégradé bleu nuit.
- Panier, tiroir, commande : récapitulatif et champs en sombre, lisibles.
- Tests : allp [], lnk 0 mort, cmd (paiement 39 €), var, av2, np OK.

## 17/12 — Gouttes de transpiration sur le bleu du premier écran
- Gouttes d'eau (effet buée, reflet + ombre + léger flou de réfraction) posées sur la photo à contre-jour, surtout dans la zone bleue éclairée : 110 sur ordinateur, 55 sur téléphone. Quelques grosses gouttes glissent lentement en laissant une traînée. Apparition douce après le zoom de la photo. Rien ne bouge si « réduire les animations » est activé.
- CSS en fin de a9.css (a9.4), script en fin de a8.js (positions fixes, pas de hasard d'une visite à l'autre).
- 17/12 (suite) : « pas là, plus loin, sur des fonds » → gouttes retirées de la photo du premier écran. Elles sont maintenant sur les fonds bleus : carte « Le tapis », carte « Le cercle », bloc « Le Pilates, à la maison », bloc « Vos avis / Vos questions ». Le script évite les textes, photos, produits et boutons (zones calculées au chargement, marge de 14 px). Pas de gouttes sur « Le prix d'une séance » (fond photo).
- 17/12 (suite) : « enlève les gouttes, c'est bizarre, mais tu vois où je veux en venir » → gouttes supprimées (CSS a9.4 et script retirés). À la place, idée « peau humide / fraîcheur » en très discret : un voile de lumière qui passe lentement sur les fonds bleus (cartes Tapis et Cercle, « à la maison », « Vos avis / Vos questions »). Classe .a9-hu (a9.css a9.5 + fin de a8.js). Rien sur les photos ni les textes. Fixe si « réduire les animations ».

## 17.12.2026 : deux kits du devis Scutify du 24.11.2026
- Ajout de « Le kit marron » (h=kitmarron, 229 €, sept accessoires en marron) et « Le petit coffret » (h=coffret, 79 €, couleur café).
- Coût livré au devis : kit 109,78 €, coffret 31,86 €. Reste après 12 % de cotisations et ~2 % de paiement : environ 87 € et 36 €.
- Le devis n'était valable que jusqu'au 08.12.2026 : redemander les prix. Le kit a un minimum de 10 pièces. Le coffret est un « produit similaire » : faire confirmer le contenu exact et demander une vraie photo.
- Photos : kit = photo fournisseur, « LOGO » et flèches effacés (OpenCV), détouré sur fond blanc. Coffret = objets isolés à la main de la photo fournisseur (boîte d'une autre marque, mannequin et texte retirés). La page dit que la photo montre un modèle très proche.
- Champ lot=True : ces deux produits ne comptent pas dans « onze accessoires » (_NACC).
- « Écarteur » du devis écrit « sangle » (à confirmer avec Scutify).
- 18.12 : accueil, section « Pour commencer » : nouvelle rangée .a9-lots avec le petit coffret (79 €) et le kit marron (229 €), photo sur fond clair, bouton « Ajouter » direct (data-a8). Styles a9.6 dans a9.css.
- 19.12 : accueil plus proche de la référence Aiheal (gardé sombre) :
  - nouvelle section .a9-mo « Du studio à votre salon » avant « Nos pièces » : 4 grandes photos verticales avec légende (studio-coach, allongee-blanc, gainage-vert, objets-marques ; toutes jusque-là inutilisées, origine connue) ;
  - phrase .a7-ph : petites pastilles .a9-pil avec le cercle, les bandes et le ballon dans le texte ;
  - styles a9.7 dans a9.css.
- 19.12 (suite) : l'utilisateur répond « oui » pour le haut clair comme Aiheal. Nouveau fichier a9l.css (chargé après a9.css, accueil seulement) :
  - ouverture en bleu ciel qui fond vers le blanc (photo éclaircie par filtre CSS) ;
  - sections du milieu sur #F2F6F7, texte bleu nuit #0F2E36, accents #2B6577 ;
  - cartes « Le matériel du studio », « Le prix d'une séance », « Le Pilates, à la maison » : cartes bleues/sombres posées sur le blanc ;
  - offres : carte blanche, carte bleue, carte blanche ; coffrets en cartes blanches ;
  - en-tête en verre clair au défilement ; avis, questions et pied restent bleu nuit.
  - Les pages intérieures restent sombres (s9).
- 20.12 : notes de la réunion du 10.12 (accompagnement Shopify) prises en compte :
  - noms pour le référencement : « Le kit de Pilates marron », « Le coffret de Pilates » ;
  - argument vrai ajouté : le coffret (79 €) coûte le prix de deux à trois séances en studio (25 à 35 €) ;
  - NON appliqué : faux avis (interdits en France, Code de la consommation) et photos Pinterest retouchées par IA (droits d'auteur + règle « pas d'images IA »).
- 20.12 (suite) : accueil, nouvelle section .a9-bn « Ce que le Pilates vous apporte » (après « Du studio à votre salon », avant « Nos pièces ») : 4 bénéfices formulés sans promesse ni allégation médicale (corps plus tonique, mieux se tenir, un moment pour vous, à votre façon), icônes SVG simples, carte centrale bleue. Styles a9.8 dans a9l.css.
- 20.12 (suite) : pages intérieures passées en clair pour suivre l'accueil : s10.css remplace s9.css (gen.py, bloc s5). Fond #F2F6F7, texte #0F2E36, accents #2B6577, boutons bleu nuit, en-tête verre clair, pied bleu nuit. Bandes « idéal pour », « Le prix d'une séance » et fin de fiche gardées en bleu avec texte blanc. s9.css reste dans le dossier (plus chargé).
- 20.12 (suite) : « Ce que le Pilates vous apporte » refait : 4 grandes lignes qui s'allument au défilement (la ligne au centre de l'écran, JS en fin de a8.js), vitrine collante à droite qui montre la pièce liée avec nom et prix (poids, brique, tapis, coffret). Sur téléphone : vitrine masquée, petite vignette + prix sous chaque ligne. Nouveau détourage vaure-piece-brique-detouree.webp (rembg).
- 20.12 (suite) : « Vos avis » : l'encadré vide est remplacé par une phrase + 3 engagements en cartes de verre (tous publiés, seulement des clientes, sans retouche), styles a9.9. Encadré « séance en studio / chez vous » du haut rendu lisible (fond bleu nuit translucide, texte blanc).

## s10.2 Collection épurée (20.12.2026)
- collection.html : une tuile par produit (13 au lieu de 21 tuiles par variante). Tailles et coloris se choisissent sur la fiche ; les liens `?t=` restent valides.
- Grille « Les accessoires » (11) puis rangée « Les coffrets » (kit marron + coffret, 2 grandes tuiles, classe `s10-lt` / `s10-l2`). Compteur « 11 accessoires, 2 coffrets ».
- Comparatif : noms et prix en Jost ; « Idéal pour » ne répète plus « À quoi il sert » (tapis épais).
- Tests : allp, lnk, cmd, var, np2 OK.

## ed : refonte de la direction artistique « édition » (20.12.2026)
Demande : un rendu d'agence haut de gamme, sans aspect « modèle IA » (pas de dégradés, de cartes arrondies, d'ombres, de verre, d'icônes génériques).
- Nouveau fichier `maquette_accueil/ed.css`, injecté EN DERNIER sur toutes les pages (bloc `<style id="ed">`, étape finale de gen.py). Les anciennes couches restent, ed.css les corrige. Les règles qui doivent gagner sont préfixées `html:not(#e)` (spécificité d'un id).
- Système :
  - Fond papier froid #F3F5F4, photos produit sur pierre #E3EAEB, encre #0F2E36, mer #174E5C, ciel #BFDCDF.
  - Titres h1/h2 en Instrument Serif (italique pour les em), texte en Jost 300.
  - Plus aucun arrondi ni flou ni ombre portée. Les nuanciers deviennent de petits carrés.
  - Boutons rectangulaires fins (plein encre ou contour), qui s'inversent au survol. Liens soulignés dont le trait se retire au survol.
  - Apparitions : 18 px de montée, 1 s, sans rebond. Le zoom des images au survol est très léger (1.035).
- Accueil :
  - Haut de page en deux colonnes : titre serif sur papier à gauche, photo contre-jour sans filtre ni dégradé à droite. La comparaison 25 à 35 € / 0 € devient une note sous filet.
  - Supprimés : halos, pastilles d'image dans la phrase, barres segmentées, flèche de défilement, anneau SVG du « 19 ».
  - La phrase passe en grand serif.
  - Sections sombres : aplats pleine largeur, sans dégradé.
  - « Du studio à votre salon » : légendes sous les photos, rangée décalée.
  - « Pour commencer » : colonnes séparées par des filets.
  - Avis et FAQ : filets, plus d'icônes de coche.
- Pages intérieures : grands titres serif, comparatif en filets, champs de formulaire carrés, pied de page pleine largeur.
- Tests : allp, lnk, cmd, var, av2, np2 OK.

## ag : éléments repris d'une référence envoyée par l'utilisateur (20.12.2026)
Capture Instagram d'un site d'agence ; l'utilisateur a entouré en rouge les éléments à reprendre. On reprend la mécanique, jamais les textes, couleurs ou logos.
- `maquette_accueil/ag.css` est injecté juste après ed.css (même bloc `<style id="ed">`). L'étape « ag » de gen.py réécrit des sections de index.html.
- **Barre de navigation flottante** (toutes les pages) : bloc blanc arrondi, logo à gauche, liens au centre, panier en pilule sombre à droite.
- **Grille de cartes** (remplace a7-int) :
  - titre en deux tons, avec la 2e ligne pâle ;
  - grande carte photo (tapis roulé sous le bras) avec « Livraison suivie, en un seul colis » et un bouton ;
  - carte « Onze accessoires » avec 4 vignettes et un grand « 11 » pâle ;
  - carte citation de Léo, une phrase reprise de la page histoire.
- **Bandeau défilant** « Avec chaque commande » : uniquement des faits vrais (livraison suivie, retours 30 jours, garantie légale 2 ans, paiement Shopify, une vraie personne). Aucun logo client inventé.
- **Cartes photo** (remplace a9-mo) : bouton pilule sur l'image, grand mot serif coupé par le bord (Studio, Tapis, Centre, Maison), fiche « Le lieu / Le geste / Avec » avec les vrais prix.
- **Haut de page** : un haut centré façon référence a été essayé. L'utilisateur a préféré l'ancien (« au début, c'était mieux avant »), donc le haut a9 est restauré tel quel (ciel bleu, photo à contre-jour, carte de prix). ed.css l'exclut de ses remises à zéro (`:not(:where(.hero.a9-h *))`, `.a9-t` exclu de la serif, `.a9-b1` des boutons). `_AGH` reste dans gen.py mais n'est plus utilisé.
- Tests : allp, lnk, cmd, var, np2 OK.

## ag.2 : un seul langage visuel sur tout le site (20.12.2026)
Demande « Ok m'améliore » : l'accueil mélangeait les cartes arrondies de la référence et des blocs carrés plus anciens.
- Boutons en pilule partout ; champs de formulaire arrondis 12 px ; nuanciers ronds.
- Cartes arrondies 24 px : Pour commencer (3 cartes), coffrets, vitrine « Ce que le Pilates vous apporte », tuiles Nos pièces et collection, galerie fiche produit, blocs sombres des fiches.
- Sections sombres de l'accueil (prix d'une séance, à la maison, avis + questions) et pied de page : panneaux arrondis 26 px, posés à 12 px des bords.
- Titres en deux tons partout : la 2e ligne (em) est pâle et droite, plus d'italique bleu. Sur fond sombre, blanc pâle.
- Grande carte photo de la grille : texte posé sur un cartouche sombre lisible.
- Le haut de page a9 reste inchangé. Tests allp, cmd OK.

## ag.3 : pas de produits dès le début, photo qui s'agrandit au défilement (20.12.2026)
Demande : ne pas montrer les produits tout de suite. Mettre la photo du matériel, qui réagit au défilement, puis « Découvrir ».
- Juste après le haut de page : section `.ag-sc` (id a7-int, cible du lien « Découvrir » du haut de page). Elle contient la photo réelle objets-marques (tapis VAURE noir, anneau, poids, bracelets).
  - Au défilement, la photo s'agrandit d'un cadre réduit jusqu'au plein écran (clip-path + léger dézoom, variable --p mise à jour par `ag.js`).
  - Quand elle est entière : « Déroulez le tapis. La séance commence. » et un bouton « Découvrir » vers la collection. (Première version qui listait les objets refusée : « trop catalogue ».)
  - Si le téléphone demande moins d'animations, la photo est fixe et entière.
- La grille de produits (« Le matériel du studio », id ag-mat) et le bandeau passent après « Du studio à votre salon ».
- La carte « Maison » devient « Soir » avec la photo cambre-nuit (chacune des photos n'apparaît qu'une fois) et renvoie au tapis épais.

## ag.4 : « Du studio à votre salon » refait, fiche produit, fondu entre pages (20.12.2026)
Retour : les cartes « Studio / Tapis / Centre / Soir » avec « Le lieu / Le geste / Avec » « ne veulent rien dire ».
- La section devient une vraie comparaison en deux cartes, `_AGC` dans gen.py :
  - Studio (photo studio-coach) : 25 à 35 € à chaque séance ; horaire du cours, à réserver ; trajet aller-retour.
  - Salon (photo allongee-blanc, carte encre) : dès 25 € la pièce, payée une fois (prix minimum calculé depuis PRODUITS) ; l'horaire qui vous va ; aucun trajet ; bouton « Voir la collection ».
  - Sous-titre : « Les mêmes exercices qu'en cours. Ce qui change, c'est le prix, l'heure et le trajet. »
  - Les photos gainage-vert et cambre-nuit ne sont plus sur l'accueil. cambre-nuit reste sur la fiche tapis.
- Fiche produit :
  - bloc « en détail » masqué (doublon des caractéristiques près du bouton) ;
  - « idéal pour » en panneau encre uni arrondi, avec la 2e ligne du titre enfin lisible ;
  - fin de page « Tout le matériel, en une fois » en panneau clair, pour ne plus enchaîner trois blocs sombres ;
  - sur mobile, la galerie ne colle plus aux bords.
- Fondu léger entre les pages (`@view-transition`, navigateurs récents ; ignoré ailleurs ou si l'appareil réduit les animations).

## Adresse de contact (20.12.2026)
- Adresse publique de la boutique : contact@studio-vaure.com (domaine studio-vaure.com). C'est l'adresse de la marque, pas l'e-mail personnel de l'utilisateur.
- Ajoutée : pied de page (toutes les pages, dont l'accueil via l'étape ag), page contact, retours, mentions légales (« Nous contacter »).
- Le formulaire de contact ne fait plus semblant d'envoyer : il ouvre la messagerie de la cliente avec un mailto prérempli (sujet, n° de commande, message, prénom, e-mail). Bouton « Préparer mon message ». Le message de confirmation dit la vérité.

## Shopify : accueil monté dans un thème « VAURE » (non publié)
- Copie du thème Horizon créée : « VAURE », gid://shopify/OnlineStoreTheme/214250488145 (UNPUBLISHED). Le thème en ligne (Horizon) n'est pas touché.
- Fichiers générés par `scutify/shopify/theme_vaure/conv.py` à partir de `maquette_accueil/index.html` :
  `assets/vaure.css` (toutes les feuilles de style), `layout/vaure.liquid` (tête + content_for_header), `sections/vaure-home.liquid` (balisage + scripts), `templates/index.json` (layout vaure).
- Envoi dans le thème via themeFilesUpsert (source = URL brute GitHub du commit). Images : CDN Shopify (fichiers déjà en ligne).
- Liens : produit-X.html -> /products/X (barre -> barre-ondulee), collection -> /collections/all, pages légales -> /policies/..., contact/faq/histoire/journal -> /pages/...
- Bouton « Commander » du tiroir : vide le panier Shopify, y ajoute les articles (table des variantes dans le script vaureshop), puis /checkout.
- Reste : produits en brouillon (404 tant que non actifs), 4 produits absents de Shopify (tapisepais, rouleau, kitmarron, coffret), pages /pages/... à créer, pages produit/collection/panier encore au style Horizon, publication à faire seulement après accord.

## ag.5 : fiches produit tournées vers l'achat, boutique « ouverte »
- Sous « Ajouter au panier » : 3 pastilles (livraison suivie en un seul colis, 30 jours pour changer d'avis, paiement sécurisé).
- Description : le 1er paragraphe n'est plus répété quand il reprend le chapeau.
- Nouveau bloc nuit « Avant de commander, ce qu'on nous demande. » (délais 1 à 3 jours ouvrés, retours 30 jours, débutante, entretien, place), repris des pages Livraison/FAQ.
- Plus aucune mention « la boutique ouvre bientôt » (fiches + accueil). Liste d'avis d'exemple supprimée du générateur (jamais affichée).

## Shopify : produits actifs (accord de l'utilisateur)
- 10 produits passés de brouillon à ACTIF, publiés sur « Boutique en ligne » et « Shop ». Stock non suivi, vente continue (inventoryPolicy CONTINUE).
- Créés ACTIFS et publiés : tapisepais (Épaisseur 6/8 mm × 4 coloris, 69 €), rouleau (Bleu/Noir/Taupe, 39 €), kitmarron (229 €, livré en 6 à 12 jours), coffret (79 €, « la photo montre un modèle très proche »). Textes repris de gen.py.
- Panier de l'accueil (thème VAURE) relié aux variantes kitmarron, coffret, rouleau.
- Les fiches produit Shopify sont encore au style Horizon (« Ma boutique », textes anglais) : à porter au style VAURE.

## Shopify : fiches produit VAURE
- conv.py réécrit : il produit aussi assets/vaure-pp.css, snippets/vp-<produit>.liquid (14 fiches tirées de la maquette), sections/vaure-product.liquid (choix par handle, barre -> barre-ondulee) et templates/product.json (layout vaure).
- Le passage en caisse est dans le layout : table des variantes construite par Liquid (collections.all), comparée aux choix du tiroir (coloris, taille). Plus de table d'identifiants écrite à la main.
- Formulaire d'avis retiré sur Shopify (il n'envoyait rien) : remplacé par « Donner mon avis » vers contact@studio-vaure.com.
- Fichiers envoyés au thème VAURE (non publié) par themeFilesUpsert. La capture d'écran Shopify montrait encore l'ancienne fiche : l'outil de capture lit une copie de travail pas à jour, et la mise à jour de cette copie (rebase) a été refusée par l'utilisateur. Vérification à faire avec l'aperçu du thème dans l'admin.
- Les prix des fiches sont écrits dans la maquette : ils doivent rester égaux aux prix Shopify.

## Images de vente sur les fiches
- 4 images faites par l'utilisateur avec ChatGPT (fond bleu pâle) : le texte « TITRE / LIGNE » effacé et remplacé par le vrai titre et la vraie ligne (Instrument Serif + Jost), fichiers `vaure-vente-{tapisepais,kitmarron,barre,anneau}.webp`. Image poids + cercle écartée (elle affichait « 5LB » au lieu de 1,0 kg).
- Ajoutées en dernière vignette de la galerie (maquette + Shopify). Vignettes de galerie défilantes sur mobile (ag.6).
- Choix de l'utilisateur : ces images passent par l'IA (exception à la règle « aucune image IA », demandée explicitement).

## Collection
- Titre de la collection : « La collection. Dès 25 € la pièce. » (prix minimum calculé depuis PRODUITS, ligne pâle, ag.7), inspiré du prix dans le titre des références.
- Shopify : templates/collection.json + sections/vaure-collection.liquid + assets/vaure-col.css (conv.py). Classe du body par gabarit (home, pp, aucune).

## Pages Shopify (Histoire, Journal, Article, FAQ, Contact)
- Thème « VAURE » (non publié) : sections vaure-page-* + templates page.<h>.json (layout vaure).
- Pages créées et publiées : /pages/histoire, /pages/journal, /pages/article, /pages/faq ; /pages/contact existait (suffixe contact).
- Tant que « VAURE » n'est pas publié, ces pages s'affichent vides sur le thème actuel.

## Photos manquantes Shopify
- 15 photos vaure-photo-* ajoutées dans Fichiers Shopify (elles manquaient, d'où les images vides sur le thème VAURE).

## Photos de la cliente sur 4 fiches
- tapis-deroule (tapis), cercle-mains (cercle), tapis-soleil (kit marron), jambe-ombre (bandes). Photo dos en sueur non utilisée (rendu qui ressemble à une image IA).

## Accueil minimaliste
- Retirées : prix d'une séance (a7-bd), du studio au salon (a9-mo), matériel du studio (a7-int), bienfaits (a9-bn), Pilates à la maison (a8-xp). Restent : accroche, accessoires, garanties, nos pièces, pour commencer, avis.

## Ton du site (ton.py)
- On garde le vouvoiement (demande de la cliente). Accroche « Le Pilates, dans votre salon. », textes tournés vers le geste et le corps (centre, bras, fessiers, jambes). Passe finale ton.py appelée à la fin de gen.py.

## Accueil épuré (2)
- Retirés : carte prix dans le hero, lien Découvrir, chiffres (61 %, 4 ans, 150 min), section Pour commencer, 3 points des avis. Animation de défilement gardée.

## Bénéfices émotionnels (docs Scutify)
- Section .bn2 sur l'accueil, avant Nos pièces : prix (2-3 séances), 22 h en pyjama + placard, accessoires assortis (kit marron), bases sans être regardée. Vouvoiement, émotion jamais nommée.

## Idées Framer (20 déc.)
- Modèles bien-être Framer regardés (Stillroom, Harmonise, Flowra, Nidra, Halcyra). Repris la mécanique seulement : une phrase en grand qui se colore mot à mot au défilement (section .ws, avant .bn2, ag.9 dans ag.css). Aucun texte, photo ou couleur copiés.
- Le grand logo de pied existait déjà : pas de doublon.
- Hero : titre plus grand, « salon. » en Instrument Serif italique, photo qui se pose à l'ouverture (zoom + flou qui s'efface, coupé si mouvement réduit). ag.10.
- Vérif livraison (20 déc.) : 14 produits actifs, publiés sur la boutique en ligne, prix en place ; 5 pages publiées ; thème VAURE à jour (non publié).
- Bloqué par l'accès : conditions de retour / livraison (scope write_legal_policies manquant) → à coller dans Paramètres > Politiques. Seule la politique de confidentialité existe (nom « Ma boutique », e-mail perso à remplacer).
- Fiche produit immersive (ag.11, bloc « ppim » dans gen.py) : scène produit plein écran collante à gauche (lumière douce, grand mot du produit en fond, objet qui tourne et grossit au défilement), infos à droite ; photo « idéal pour » qui s'ouvre en plein écran au défilement (clip-path), texte blanc par-dessus. Section pp-fin retirée. Sur toutes les fiches.
- Accueil : nouvelle section « ap » (ag.12) avant Nos pièces. Les pièces du kit marron (photos détourées) flottent en désordre autour du titre « Sept pièces, une seule couleur. » puis se rangent au défilement ; à la fin, contenu du kit, 229 € et « Voir le kit ». La phrase a7-ph (pastilles) est retirée.
- Section « ap » refaite (détourages jugés mauvais) : tuiles photo entières, toutes en gris-vert / bleu menthe (kit, tapis, anneau, poids, barre) qui flottent puis se rangent en ligne avec nom et prix ; titre « Tout va ensemble. ».
- Section « ap » retirée à la demande (« Nul oublie ») ; la phrase a7-ph revient.
- Accueil : module « Choisissez votre couleur » (ag.13, section .co avant Nos pièces), façon Apple. Trois pastilles (beige, gris-vert, noir) : l'anneau, les poids et la barre changent de couleur en fondu, le fond prend la teinte, le nom du coloris s'anime. Clavier (flèches) et lecteur d'écran gérés. Chaque pièce mène à sa fiche.
- Accueil : « Choisissez votre couleur » fusionné dans « Nos pièces » (titre « Nos pièces, dans votre couleur. »). Pastilles Toutes / Beige / Gris-vert / Noir : les cartes des pièces qui existent dans ce coloris changent de photo, les autres s'estompent, le fond se teinte, le carrousel revient à la première pièce concernée. Boutons « Choisir » → « Découvrir » (vers la fiche). co.js = script de la section.
- Fiche produit (ag.14) : « Trois exercices » reprend la mise en page de « Ce qui change à la maison » (titre collant à gauche, lignes fines à droite) ; titres en Instrument Serif partout.
- 6 avis demandés : non écrits (faux avis interdits, règle du projet). À ajouter seulement avec de vrais avis de clientes.
- Carrés blancs autour des produits (vus sur téléphone : mix-blend-mode non appliqué) : fond #FAFAFA de 48 photos produits (vaure-piece-*, vaure-photo-piece-*, vaure-kit-beige/grisvert) rendu transparent par « couleur vers alpha » (bords et ombres gardés). Remplacées aussi dans Shopify Files (REPLACE).
- Produit « Le tapis » (5 mm, handle tapis) retiré : cartes et lignes supprimées partout (bloc en fin de gen.py), produit passé en brouillon dans Shopify.
- Logos Instagram : scutify/vaure-logo-instagram-fonce.png et -clair.png (1080 px).

## 20.12.2026 (soir) : coffret mis en avant
- Photo du coffret (79 €) remplacée par l'image envoyée par Jairo (fond bleu clair, objets café) ; textes « TITRE / LIGNE / VAURE » effacés (inpaint OpenCV). Même nom de fichier : vaure-piece-coffret-cafe.webp (1200 px), l'ancienne photo détourée est supprimée.
- Accueil : nouvelle section `.cf` avant « Nos pièces » (ag.15, cf.css + cf.js) : fond #DAE5E8 identique à la photo, titre « Tout pour commencer, dans une boîte. », 6 pièces du contenu, 79 €, « Ajouter au panier » (data-a8="coffret") et « Découvrir ». Note « La photo montre un modèle très proche. »
- Partout : image du coffret sans multiply ni filtre (sinon le fond devient plus foncé) ; fiche coffret : scène au même bleu, image plus grande (cfp.css, ciblé par :has, identique sur toutes les pages pour conv.py).
- « Fais-le rendre mieux » : 5 points sur la photo du coffret (anneau, ballon, chaussettes, bandes, sangle) reliés à la liste : survol ou toucher = étiquette + ligne surlignée ; à l'arrivée, les points s'allument un par un une fois (sauf mouvement réduit). Fondu de bord retiré (fond déjà identique).
- Phrases « La photo montre un modèle très proche » retirées (accueil, fiche coffret, description Shopify du coffret), à la demande de Jairo.
- Accueil, nouvelle ouverture « ov4 » (st.css + st.js, ag.16) : 4 écrans fixés qui se fondent au défilement, comme une présentation de produit.
  1. Photo contre-jour : « Une séance en studio coûte 25 à 35 €. » (source : étude de marché, page Sources).
  2. Photo dos étiré : « Et il faut y aller, à l'heure. »
  3. Coffret sur fond ciel : « Alors le studio vient chez vous. »
  4. Photo tapis déroulé : « Vous déroulez le tapis. Quand vous voulez. » + bouton « Découvrir » (collection).
- Retirés de l'accueil : ancienne ouverture photo, « Vous déroulez votre tapis » (ag-sc), texte « Un tapis pour s'allonger… » (a7-ph), bandeau « Avec chaque commande », phrase « Le salon est calme… » (ws).
- Classes préfixées ov4 : « st » et « w » existaient déjà (sous-total du panier, autre style).
- « Impressionne-moi encore » + « textes plus chocs » : bloc texte « Ce qui change à la maison » (bn2) remplacé par une grille de 4 tuiles (ag.17, bt.css + bt.js) : photo gainage vert « 22 h. En pyjama. », comparaison 30 € la séance / 79 € le coffret (chiffres qui défilent), 3 anneaux beige / gris-vert / noir qui s'écartent au survol « Tout va ensemble. », photo objets VAURE « Et après ? Ça disparaît. ». Léger effet 3D au survol.
- Textes de l'ouverture raccourcis : « 25 à 35 €. La séance. » / « À l'heure du cours. Devant tout le monde. » / « Et si le studio venait chez vous ? » (79 €, une fois) / « Votre cours commence quand vous voulez. » + Découvrir.
- Accueil : slogan d'ouverture « Le Pilates, dans votre salon. » (2,6 s ou au premier défilement), puis les 4 écrans. « Nos pièces, dans votre couleur » retiré de l'accueil.
- Collection refaite (ag.18, cx.css + cx.js) : ouverture plein écran « La collection. » avec 4 pièces détourées qui flottent (souris + défilement) et le cadre qui se resserre ; barre de chapitres collante ; chapitres Les charges / Le sol / Les essentiels / Les coffrets (titre collant à gauche, cartes qui se dévoilent) ; comparatif conservé.
- « Composez votre coffret » (ag.19, cp.html/css/js) sur la collection et l'accueil : 3 départs rapides (Les bases, Se renforcer, Bien au sol), couleur beige / gris-vert / noir, 10 pièces aux vrais prix Shopify, les pièces tombent dans la boîte, total animé, « Ajouter au panier » ajoute chaque pièce avec sa vraie variante. Aucune remise inventée : c'est la somme des prix.
- cx.css et cp.css ajoutés aussi aux pages qui partagent vaure-col.css (conv.py exige la même feuille).
- 21.12 : thème VAURE publié par Jairo depuis l'admin (20.12, 17:39 UTC). Envoi bloqué : thème en ligne = écriture seulement via l'éditeur de thème, qui contient des modifications en attente d'une autre session (DESIGN.md « Modern Studio », assets/vaure-store.css, theme.liquid, main-collection, main-page, product-information-content, product.json). Rien enregistré ; question posée à Jairo (copie du thème ou effacer ces modifications).
- Accueil : fin d'histoire (ag.20, fin.css/js) « Le tapis, les pièces, la place. Il ne manque plus que vous. » dont les mots s'allument au défilement, puis Voir la collection / Composer mon coffret. Bloc « Vos avis » vide retiré (FAQ gardée).
- Coffret à composer : se remplit avec « Les bases » quand on arrive dessus.
- Toutes les pages avec <main> : fondu d'entrée et de sortie entre les pages + fil de lecture en haut (ag.21, vt.css/js).

## Accueil : seulement des slides (demande Jairo)
- Accueil = 8 écrans plein cadre (section .ov4) + fin. Retirés de l'accueil : bento, coffret à points, « Composez votre coffret », nuit.
- Chaque écran a son bouton « Découvrir » : coffret, collection, composer (collection#cx-compose), histoire, journal, FAQ.
- Thème regénéré (conv.py). Pas encore poussé sur Shopify : thème live, modifs en attente non faites par Claude dans le bac à sable.
- Nouvel écran 4 de l'accueil : « jusqu'à 77 % de moins qu'en studio » sur dix séances (calcul : 10 × 25–35 € = 250–350 € contre 79 € ; 1 − 79/350 = 77 %, 1 − 79/250 = 68 %). Coffret amorti au plus tard à la 4e séance (4 × 25 = 100 > 79). Compteur animé de 0 à 77.

## Pages histoire, journal, FAQ, contact + comparatif (pg.css / pg.js, bloc ag.22 de gen.py)
- Chaque page s'ouvre sur un écran plein cadre, même DA que l'accueil mais différent : histoire (nuit, ligne qui descend), journal (ciel, grand texte qui glisse), FAQ (grand « ? » qui tourne), contact (pierre, adresse e-mail en grand).
- Histoire : photo fixe qui change à chaque chapitre (4 chapitres). Retiré « Les avis viennent de clientes qui ont commandé » (aucun avis publié).
- Journal : article à la une en grand format photo.
- FAQ : filtres par thème, accordéons en serif. Prix corrigés : tapis épais 69 €, rouleau 39 €, coffret 79 €, kit marron 229 € (l'ancien « tapis 89 € » était le tapis 5 mm retiré).
- Contact : formulaire à lignes fines.
- Collection, « Comparer les accessoires » : tableau remplacé par un glisseur de cartes (photo, une phrase, prix), avec filtres et flèches.

## Toutes les autres pages (bloc ag.23 de gen.py, pg.css)
- Ouverture plein écran aussi sur : article (photo plein cadre qui recule au défilement), livraison (point qui suit une ligne pointillée), retours (grand « 30 » en filigrane), compte (nuit), CGV, mentions, données, sources, recherche (clair).
- Textes service et légaux : titre à gauche, texte à droite, filets fins. Encart « Une autre question ? » en bleu nuit.
- Article : chapô en serif, numéros retirés des intertitres.
- Panier vide : « Rien pour l'instant. » + rappel du coffret à 79 €. 404 plein écran avec grand « 404 » qui suit la souris.

## Collection : produits plus grands dans les cartes
- Chaque photo mesurée (zone utile), agrandie et recentrée dans sa carte (cxs.css ajouté à pg.css). Coffret et kits affichés en entier (plus rognés).
- Photos à refaire par Jairo : rouleau, brique, ballon, bracelets, poids (détourage abîmé ou flou).

## Collection = page d'entrée + 6 pages (bloc ag.24 de gen.py)
- collection.html : ouverture + 6 grandes cartes qui s'empilent au défilement (charges, sol, essentiels, coffrets, créer mon coffret, comparer), chacune avec « Découvrir ».
- Nouvelles pages : charges, sol, essentiels, coffrets, composer, comparer. Chacune : ouverture, son contenu, puis « Et ensuite » vers la suivante (charges → sol → essentiels → coffrets → composer → comparer → collection).
- Liens mis à jour partout (collection.html#guide → comparer.html, #cx-compose → composer.html).
- conv.py : ces 6 pages deviennent des pages Shopify /pages/<nom> (gabarits page.<nom>.json) ; il faudra créer ces 6 pages dans l'admin Shopify avec le bon gabarit.

## Les plus belles photos de chaque produit (bloc ag.25 de gen.py)
- Brique : vaure-piece-brique-detouree (sans frange). Ballon : vaure-tapis-ballon (bas non coupé). Poids : vaure-detoure-poids-1kg-* (plus nets). Bracelets : photo portée aux poignets dans les cartes et le comparatif.
- Rouleau : le noir (le mieux détouré) recoloré en bleu et en taupe ; remplace vaure-piece-rouleau-bleu/marron.webp (anciens fichiers gardés hors dépôt). Sur Shopify, ces deux fichiers seront à remplacer.
- Poids : versions beige et gris-vert refaites à partir des poids noirs (mieux détourés). Poids 2,5 kg noir : taches blanches retirées autour des barres. Sur Shopify, ces fichiers seront à remplacer.

## Accueil : diapo « 95 % »
- Nouvelle diapo claire avant « Et si le studio venait chez vous » : 95 % des adultes en France ne bougent pas assez ; rappel OMS 150 min/semaine (un peu plus de 20 min/jour). Source : Anses 2022, ajoutée à la page Sources (avec OMS 2024, 31 % dans le monde).

## Vérification complète du site
- Toutes les pages ouvertes sur ordinateur et téléphone : erreurs, images manquantes, liens, débordement horizontal.

## Mise en ligne Shopify (21/12/2026, accord de Jairo)
- Copie du thème VAURE créée : « VAURE nouveau site » (214315467089), tous les fichiers de theme_vaure envoyés et vérifiés, puis PUBLIÉE (thème en ligne). L'ancien VAURE (214250488145) reste dans la boutique, non publié.
- Photos envoyées dans Fichiers : détourés poids 1 kg (3 couleurs), tapis-ballon ; remplacées : rouleau bleu/taupe, poids beige/gris-vert, poids 2,5 kg noir.
- 6 pages créées : charges, sol, essentiels, coffrets, composer, comparer (gabarits page.<nom>).
- Correctif : sur Shopify, plusieurs photos produits étaient encore d'anciennes versions sur fond blanc (carrés blancs). Toutes les photos pièces/kits remplacées par les versions détourées, et conv.py ajoute « ?v=2112 » à chaque photo pour contourner le cache. Thème « VAURE nouveau site » mis à jour et republié. Vérifié sur mobile : collection, charges, sol, essentiels, coffrets, composer, comparer, histoire, journal, faq, contact, poids, anneau, rouleau.

## Prix = coût d'achat + 20 € (demande de Jairo, 21/12/2026)
- Arrondi à l'euro supérieur. Ballon 33, cercle 43, 3 bandes 38, brique 35, bracelets 51, barre 124/187, anneau 73/83/101/123, poids 48/54/59/66, kit pour commencer 357 (fixé, plus la somme des pièces).
- Inchangés faute de coût d'achat dans Shopify : rouleau 39, tapis épais 69, kit marron 229, coffret 79. Tapis 5 mm (brouillon) non touché.
- Prix changés dans gen.py, cp.js, accueil.base.htm, FAQ, ouvertures de pages ; phrase « prix de X séances » recalculée (kit : douze séances).
- Thème « VAURE prix » (214316941649) publié avec les nouveaux prix.
- Rouleau : coût 21,26 € (devis n° 9) → 42 €. Tapis épais : coût 36,23 € (devis n° 8) → 57 € (6 et 8 mm). Coûts enregistrés dans Shopify. Coffret (79 €) et kit marron (229 €) : aucun devis dans le projet, prix inchangés.
- Thème « VAURE nouveau site » (214315467089) republié avec tous les prix.

- Correction : la publication de « VAURE nouveau site » (214315467089) avait remis d'anciens fichiers (sandbox périmée, anciens prix). Thème « VAURE prix » (214316941649) : sandbox rebasée, fichiers identiques au dépôt (md5), publié en thème principal. Vérifié en mobile : sol (tapis dès 57 €, rouleau 42 €), charges (anneau dès 73 €, poids dès 48 €, bracelets 51 €, barre dès 124 €).
- Coffret et kit marron passés en coût + 20 € (coûts déjà au projet, lignes du 18.12) : coffret 31,86 € → 52 €, kit marron 109,78 € → 130 €. Prix et coûts mis à jour dans Shopify. Textes recalculés : « deux séances en studio », « jusqu'à 85 % de moins » sur dix séances (1 − 52/350), amorti au plus tard à la 3e séance (3 × 25 = 75 > 52), « Moins cher que deux séances », rond « 12 séances » pour le kit complet (357/30).
- Thème « VAURE coffrets » (214324150609) : copie du thème en ligne + 12 fichiers du commit a3f3b59, sommes md5 vérifiées, publié. Page coffrets vérifiée sur mobile (52 €, 130 €, 357 €).
- Coffret baissé à 49 € (demande de Jairo ; marge 17,14 €). Textes : jusqu'à 86 % de moins (1 − 49/350), amorti au plus tard à la 2e séance (2 × 25 = 50 > 49).
- Thème « VAURE coffret 49 » (214327722321) publié, sommes md5 vérifiées, page coffrets vérifiée sur mobile.

## Identité Instagram « Après la fermeture » (21.12.2026)
- Dossier `scutify/pilates/instagram/` : gen_insta.py (visuels HTML) + rendu.js (JPG/MP4 via Playwright et ffmpeg), LEGENDES.md (règles, profil, ordre de mise en ligne, légendes, stickers), guide.html (artefact « VAURE sur Instagram »).
- Idée : le Pilates quand le studio est fermé. Fond nuit, chaque pièce dans le rond de lumière d'une lampe ; fond ciel réservé à la série « Le calcul » (colonne du milieu de la grille) ; trois traits du logo en compteur de carrousel. 4 séries : Sous la lampe, Le calcul, Trois gestes, Après la fermeture.
- 9 publications (21 images), 3 reels muets, 6 stories + 1 animée, 5 couvertures « à la une », photo de profil. Chiffres : 25–35 € la séance (étude de marché), 2 600 à 3 640 €/an (2 × 52 × 25 ou 35), coffret 49 €, cercle 43 €.
- Nouveau détourage : shopify/assets/vaure-detoure-coffret-cafe.webp (rembg). Licence à confirmer : photos salon-soir et cercle-mains.
- Instagram, nouvelle DA (choix de Jairo) : photos du soir plein cadre + grand titre Instrument Serif (`instagram/gen_pubs.py`, rendu `rendu_pubs.js`, fichiers p1…p9). Logo VAURE complet en haut à gauche (les trois traits seuls ne se comprenaient pas), studio-vaure.com en bas. Fiches produit « waouh » : pièce géante devant un mot géant (Serrez., 1 kg., Ondulée., 8 mm.) ; détourages opaques ajoutés (shopify/assets/vaure-opaque-*.webp). Accroches de couverture réécrites (Vous payez encore à chaque cours ?, 35 €. Pour un seul cours., 3 640 € par an., Il vous faut 183 × 61 cm., etc.). Guide mis à jour (version 2). Reels et stories encore dans l'ancienne DA.

## Instagram : pack « à poster » (charte + 12 publications + 3 reels + 6 stories)
- Direction artistique : photo plein cadre du soir + grand titre Instrument Serif ; pièces seules en très grand devant un mot géant (anneau, poids, barre, tapis, brique, bandes).
- `gen_pubs.py` (rendu par `node rendu_pubs.js`) : p1 à p12, reel1_cours, reel2_lourd (produits replacés pour ne plus cacher « Serrez. » et « 1 kg. »), reel3_gestes, stories s1 à s6, couvertures à la une, profil.
- Couvertures des reels = image d'accroche (t = 2,6 s).
- `a_poster.py` : écrit LEGENDES.md (charte + légendes), legendes.json (guide), le dossier `a_poster/` (un dossier par publication dans l'ordre, légende.txt, stories + stickers, à la une, profil + bio) et `VAURE_instagram_a_poster.zip`.
- guide.html (artefact, version 3) : 12 publications, reels, stories, légendes.
- Nouveaux détourés opaques (rembg) : brique, bandes, cercle, ballon.
- À vérifier avant de poster : licence des photos d'ambiance. Vidéos muettes (son à ajouter dans Instagram). Rien n'a été publié sur Instagram.

## Instagram : 100 contenus de plus (autres images)
- `gen_100.py` → `node rendu_100.js` → `python3 reels_100.py` → `python3 a_poster_100.py`. Sortie : `rendu100/`, `LEGENDES_100.md`, dossier `a_poster_100/` et zip (non versionnés, regénérables).
- 64 publications : 26 fiches gestes (2 par pièce, textes d'exercices du site), 6 coloris, 9 pièces devant un mot géant, 23 photos d'ambiance pas encore utilisées. 26 stories (quiz, sondages, réponses, une par pièce). 10 reels « Trois gestes avec… » montés par ffmpeg (14,4 s, muets).
- Nouveaux détourés opaques (rembg) pour tous les coloris : anneau, poids, bracelets, barre, tapis, tapis épais, rouleau, kit marron, coffret.
- Que des faits du site. Licence des photos d'ambiance toujours à confirmer. Rien publié sur Instagram.
- Retouches : coloris (pièces plus grandes, titres sur une ligne), fiches geste 2 (pièce plus basse, ne touche plus l'étiquette prix), reels remontés.

## Prompt du site
- `scutify/pilates/PROMPT_SITE.md` : le brief complet du site (DA, règles, accueil, catalogue et prix, pages).

## Site plus simple (retour d'une experte en conversion, 29.12.2026, accord de Jairo pour la mise en ligne)
- Nouveau script `pilates/maquette_accueil/ux.py`, lancé à la fin de gen.py (aussi seul : `python3 ux.py`).
- Accueil : la séquence en défilement imposé (ov4, « Faites défiler ») est remplacée par une page classique : grande photo, « Le Pilates, chez vous. », deux boutons (Voir le coffret, 49 € / Toute la collection) ; bandeau de réassurance (livraison suivie, 30 jours, paiement sécurisé, une vraie personne répond) ; « Pour commencer » (coffret, cercle, tapis épais, anneau, avec prix) ; « Le calcul, simplement » (25 à 35 € / 49 € / 0 €) ; bloc Léo avec photo ; « Choisir par besoin » (4 univers en photos) ; FAQ courte.
- Animations réduites : éléments .rv visibles d'emblée, ouvertures de pages et de la collection sans hauteur de défilement imposée.
- Fiches produit : titre plus petit, photo plus courte sur mobile, prix et bouton d'achat visibles dès l'arrivée (coffret), description placée après le bouton ; bloc d'avis masqué tant qu'aucun avis réel n'existe ; kit : « Les neuf pièces achetées une à une : 534 €. Avec le kit, 177 € de moins. »
- Une seule formule partout : « Moins cher que deux séances en studio ».
- Bandeau de réassurance aussi sur la collection et les pages charges, sol, essentiels, coffrets.
- Mise en ligne (30.12.2026) : thème « VAURE simple » (215044718929), copie de « VAURE coffret 49 » + 23 fichiers du commit 8a5ed6d, sommes md5 identiques au dépôt, sandbox rebasée, PUBLIÉ. « VAURE coffret 49 » reste dans la boutique, non publié (retour arrière possible).
