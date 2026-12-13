# Envoi de la maquette best-of dans Shopify

Généré par `maquette_bestof/to_shopify.py` à partir de `maquette_bestof/src.html`.

Thème cible : « VAURE Pilates – photos » (gid://shopify/OnlineStoreTheme/199816577406), NON publié. L'utilisateur publie lui-même.

À copier dans le thème :
- `sections/vbo-*.liquid` (16 sections, une par partie de la page, chacune modifiable dans l'éditeur : titre, texte, images)
- `snippets/vbo-base.liquid` (styles et scripts, masque l'en-tête et le pied de page du thème sur l'accueil), `vbo-logo`, `vbo-ajout` (vrai panier si un produit est choisi, sinon lien vers la boutique), `vbo-cartes` (collection choisie, sinon les 5 accessoires)
- `templates/index.json` (remplace l'accueil du thème de test ; garder une copie de l'ancien)
- les images de `assets_a_envoyer.txt` dans `assets/` (depuis `pilates/shopify/assets/` et `maquette_accueil/media/vaure-studio-poster.jpg`)

Après envoi, dans l'éditeur Shopify :
- Ouverture : choisir la vidéo du studio (réglage « Vidéo de fond ») et le produit planche quand il existera.
- Planche à la une : choisir le produit planche (le coloris choisi change la variante si les variantes s'appellent Rose, Violet, Noir).
- Pied de page : liens Instagram, TikTok, Pinterest.
- Pas d'avis d'exemple sur Shopify : la section avis affiche un message honnête tant qu'il n'y a pas d'avis.

Pages visées par les liens (à vérifier) : /pages/faq, /pages/livraison, /pages/retours, /pages/contact, /pages/pourquoi-vaure, /pages/utilisation-et-entretien, /pages/suivre-ma-commande, /pages/mentions-legales, /pages/cgv.
