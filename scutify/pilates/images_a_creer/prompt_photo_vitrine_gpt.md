# Photo d'ouverture (la vitrine) : prompt pour ChatGPT

But : la première image du site. Elle ne montre pas le produit en gros : elle montre **la vie que le kit apporte**.
Un salon lumineux le matin, un tapis déroulé, le kit posé à côté, un café. La personne se dit : « je veux ce moment ».

Pas de personne sur la photo : les visages et les corps générés font vite « IA ». Une scène vide mais vivante paraît plus vraie.

Joindre aussi la photo du kit **corrigée** (avec les poids de chevilles, voir `prompt_photo_kit_gpt.md`, en bas) et `reference_kit_pour_gpt.png`, pour que les objets restent identiques.

---

## Prompt (en anglais, à copier tel quel)

```
Use the attached photo as the exact reference for the Pilates objects: same chocolate brown ball, same chocolate ring with two padded handles, same cream foam block, same three fabric bands (chocolate, taupe, cream), same two chocolate sliders, same pair of chocolate ankle weights (soft segmented fabric pouches, not a roller). Do not redesign them.

Real photograph, wide horizontal shot, taken with a full-frame camera and a 35 mm lens at f/2.8, camera at about 1.2 metres high. A bright, calm Parisian apartment living room on a weekday morning: tall window with sheer white curtains on the left, soft low sunlight coming through and drawing long warm light patches on a light oak herringbone parquet floor, white walls with simple moulding.

In the middle of the floor, a plain dark taupe yoga mat is unrolled, slightly off-centre. Next to the mat, casually placed as if someone is about to start: the ring leaning against the cream block, the small chocolate ball, the three bands loosely folded. On the floor near the window, a white ceramic mug of coffee and a folded oatmeal throw blanket. In the soft background, the corner of a white bouclé sofa and a green plant, slightly out of focus.

The mood is quiet and inviting, a moment just before a home Pilates session. Lots of empty, airy space in the right half of the image.

Photographic, not CGI: natural light falloff, realistic soft shadows all in the same direction, true scale between every object, slight film grain, true-to-life colours, small natural imperfections (a crease in the throw, a few specks of dust in the sunlight). No glossy 3D render look, no perfect symmetry, no glow.

No people, no hands, no text, no logo, no packaging. 3:2 horizontal format.
```

## Si ça ne va pas

- Objets différents de la photo du kit : « Keep everything identical, only fix the [objet] so it matches the reference exactly. »
- Trop parfait, trop lisse : « Make it look like a real unedited photo taken by a person: a bit less perfect, more natural light, slight grain. »
- Le tapis a l'air d'être vendu avec le kit : le rendre d'une autre couleur (gris taupe) que les accessoires chocolat. Le tapis n'est pas inclus.

## Ensuite

Envoyez-moi l'image : je la mets en ouverture à la place de la photo actuelle, en grand, avec le titre posé dans l'espace vide à droite.
