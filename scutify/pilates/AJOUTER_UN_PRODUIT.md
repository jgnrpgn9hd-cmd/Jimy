# Ajouter un produit à VAURE

Le site n'est pas limité à 4 produits. Voici ce qu'il faut faire pour en ajouter un.

## Dans Shopify (le vrai site)

1. Créez le produit dans Shopify : nom, prix, photos sur fond blanc, description, dimensions.
2. Ajoutez-le à la collection utilisée par la page d'accueil (réglage « Collection » des sections « VAURE collection » et « VAURE en-tête »).

Ce qui se met à jour tout seul :
- la grille de la collection ;
- le grand menu avec photos ;
- la recherche ;
- la liste « Boutique » du pied de page (jusqu'à 8 produits, puis « Toute la collection »).

Ce qui reste choisi à la main (ce sont des sélections, pas des listes complètes) :
- la phrase illustrée (« Le cercle se serre entre les genoux… ») ;
- la rangée de mesures ;
- la carte en verre de l'ouverture.

On peut y mettre le nouveau produit s'il s'y prête.

## Dans la maquette (pour voir le rendu avant Shopify)

1. Dans `maquette_accueil/gen.py`, ajoutez une ligne dans `PRODUITS` :
   - le nom court `h` ;
   - le nom ;
   - la photo ;
   - la phrase courte `d` ;
   - le prix ;
   - les caractéristiques `car`, uniquement des données vraies.
2. Ajoutez le même nom court dans `INFOS`, avec :
   - la description ;
   - « à quoi il sert » ;
   - les exercices.
3. Mettez la photo sur fond blanc dans `shopify/assets/`.
4. Lancez `python3 gen.py`.

Le script crée la fiche produit et ajoute le produit :
- à la collection, avec le nombre d'accessoires recalculé ;
- à la recherche ;
- aux suggestions « Vous aimerez aussi ».

## Le tapis à taille réelle (accueil)

Le tapis montre une sélection de petits accessoires à leur vraie taille, pas toute la collection. Le bouton « Voir toute la collection » mène au reste. Un produit qui ne tient pas sur un tapis (trop grand) ne va pas sur le tapis.

## À garder en tête

L'accroche « Vous avez le tapis. Voici le reste. » suppose que VAURE ne vend pas de tapis. Si vous ajoutez un jour un tapis, il faudra changer l'accroche.

## Produit avec coloris et tailles (maquette)

Dans `gen.py`, ajoutez à la fiche produit :
- `coloris=[('Nom affiché', '#hex', 'cle')]`
- `tailles=[('Libellé', prix_en_euros, 'cle')]` et `tlab='Poids'` (ou `'Niveau'`)
- `img='vaure-piece-produit-{t}-{c}.webp'` : une photo par combinaison, dans `shopify/assets/`
- `prix_carte='À partir de … €'` pour les cartes, `genre='il'` ou `'ils'` pour le titre « À quoi il sert ».
