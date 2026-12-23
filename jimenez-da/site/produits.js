// Tout le catalogue. Changer un prix ou un texte ici le change partout.
const MARQUE = { nom: "Los Jimenez", logo: "img/logo.svg", logoClair: "img/logo-clair.svg" };
// Livraison : changer les montants ici suffit.
const LIVRAISON = { offertDes: 120, modes: { relais: { n: "En point relais", d: "3 à 5 jours après l’envoi", p: 8.9 }, domicile: { n: "À la maison", d: "2 à 3 jours après l’envoi", p: 12.9 } } };
const N = { bellota: "bellota : gland", campo: "cebo de campo : engraissé en plein air", cebo: "cebo : engraissé aux céréales", paleta: "paleta : épaule", lomo: "caña de lomo : longe séchée", lomito: "lomito : échine séchée", salch: "salchichón : saucisson sec", jabu: "jabuguito : petit chorizo", morcon: "morcón : gros saucisson", pim: "pimentón : paprika espagnol" };
const RACES = {
  jabugo: { h: "Celui qu’on goûte en silence.", he: "La petite sœur qui a du caractère.", n: "Bellota* 100 % ibérique AOP Jabugo", c: "Porc 100 % ibérique, nourri aux glands, AOP Jabugo", bague: "Noire", race: "100 % ibérique", ali: "Glands et herbe, en liberté sous les chênes", note: [N.bellota],
    i: "Le sommet du comptoir. Le même cochon que le bellota 100 % ibérique, avec l’appellation protégée de Jabugo, dans les montagnes de Huelva.",
    t: "Pourquoi c’est le plus cher", p: ["Les deux parents du cochon sont de race ibérique pure. Il a fini sa vie sous les chênes, à manger des glands et de l’herbe.", "L’appellation Jabugo ajoute un lieu et un contrôle : tout le parcours du jambon est suivi, jusqu’à l’affinage."] },
  b100: { h: "Une tranche, et plus personne ne parle.", he: "Plus petite que le jambon, pas moins fière.", n: "Bellota* 100 % ibérique", c: "Porc 100 % ibérique, nourri aux glands", bague: "Noire", race: "100 % ibérique", ali: "Glands et herbe, en liberté sous les chênes", note: [N.bellota],
    i: "Le cochon a mangé des glands sous les chênes. Le gras fond dans la bouche, avec un goût de noisette.",
    t: "Pourquoi c’est si bon", p: ["« 100 % ibérique » veut dire que les deux parents du cochon sont de race ibérique pure.", "« Bellota* » veut dire qu’il a fini sa vie en liberté sous les chênes, à manger des glands et de l’herbe."] },
  b50: { h: "Le gland, sans se ruiner.", he: "Le bon plan des gourmands.", n: "Bellota* 50 % ibérique", c: "Porc 50 % ibérique, nourri aux glands", bague: "Rouge", race: "50 % ibérique", ali: "Glands et herbe, en liberté sous les chênes", note: [N.bellota],
    i: "Le même repas de glands, avec un cochon croisé. Le goût du gland, un peu plus doux pour le budget.",
    t: "50 %, ça veut dire quoi ?", p: ["La mère est de race ibérique pure, le père est d’une autre race. La viande est un peu moins persillée.", "Le reste ne change pas : le cochon a fini sa vie sous les chênes, à manger des glands."] },
  campo: { h: "Le premier bon jambon d’une longue série.", he: "Pour la planche du vendredi soir.", n: "Cebo de campo* ibérique", c: "Porc ibérique avec accès au plein air", bague: "Verte", race: "Ibérique, de 50 à 100 % selon la pièce", ali: "Céréales, légumineuses et herbe", note: [N.campo],
    i: "Un cochon qui a vu le jour. Il vit avec un accès au plein air et mange des céréales et de l’herbe.",
    t: "Entre la ferme et la forêt", p: ["Ici, pas de saison des glands. Le cochon mange des céréales, et l’herbe qu’il trouve dehors.", "Le goût est franc et équilibré. C’est un très bon jambon pour commencer."] },
  cebo: { h: "Celui qui ne finit jamais la soirée entier.", he: "Posez-la au milieu, et laissez faire.", n: "Cebo* ibérique", c: "Porc ibérique nourri aux céréales", bague: "Blanche", race: "Ibérique, de 50 à 100 % selon la pièce", ali: "Céréales et légumineuses", note: [N.cebo],
    i: "L’ibérique de tous les jours. Plus doux, plus simple, parfait pour les grandes tablées.",
    t: "Le bon choix pour partager", p: ["Le cochon est ibérique, nourri aux céréales à la ferme. Son goût est plus doux que celui d’un bellota.", "C’est le jambon qu’on ouvre sans attendre une grande occasion."] }
};
// Informations relevees chez le producteur. A verifier sur les etiquettes avant l'ouverture.
const LIEU = "Montagnes d’Aracena, à Huelva, en Espagne";
const A1 = "sucre, conservateur E252, antioxydant E301, correcteur d’acidité E331iii", A2 = "sucre, antioxydant E316, conservateurs E250 et E252";
const PIECES = {
  "jambon-jabugo": [7, 8.5, "Plus de 36 mois", A1], "jambon-b100": [7, 8.5, "Environ 36 mois, jusqu’à 48", A1], "jambon-b50": [7.5, 9, "Plus de 36 mois", "sucre, conservateurs E252 et E250, antioxydant E300"],
  "jambon-campo": [7.5, 9, "De 24 à 36 mois", "antioxydant E316, conservateurs E250 et E252"], "jambon-cebo": [7.5, 9, "Environ 24 mois", A2],
  "epaule-jabugo": [4.5, 6, "18 mois minimum", A1], "epaule-b100": [4, 5.5, "18 mois minimum", A1], "epaule-b50": [5, 6.5, "18 mois minimum", A1], "epaule-campo": [4.5, 6, "12 mois minimum", A1], "epaule-cebo": [4.5, 6, "12 mois minimum", A2]
};
const jambon = (r, a, b, m, c) => patte("jambon", r, a, b, m, c), epaule = (r, a, b, m, c) => patte("epaule", r, a, b, m, c);
function patte(k, r, a, b, m, c) {
  const R = RACES[r], J = k === "jambon", D = PIECES[`${k}-${r}`], f = [];
  if (c) f.push({ id: "couteau", n: "Sachet de 100 g, coupé au couteau", d: `Tranches irrégulières, soit ${c * 10},00 €/kg`, p: c });
  if (m) f.push({ id: "machine", n: "Sachet de 100 g, coupé à la machine", d: `Tranches très fines, soit ${m * 10},00 €/kg`, p: m });
  f.push({ id: "os", n: `${J ? "Jambon entier" : "Épaule entière"}, avec l’os`, d: `${D[0]} à ${D[1]} kg, soit environ ${Math.round(D[0] * a)} à ${Math.round(D[1] * a)} €`.replaceAll(".", ","), k: a }, { id: "desosse", n: `${J ? "Jambon désossé" : "Épaule désossée"}`, d: "Prix au kilo, pièce pesée à la commande", k: b });
  return { id: `${k}-${r}`, cat: k, court: R.n, nom: `${J ? "Jambon" : "Épaule"} ${R.n[0].toLowerCase() + R.n.slice(1)}`, sous: R.c, accroche: J ? R.h : R.he, intro: R.i + (J ? "" : " L’épaule est plus petite que le jambon, et son goût est plus intense."), titre: J ? R.t : R.t.replace("le plus cher", "la plus chère"), texte: R.p.map(x => J ? x : x.replace("un très bon jambon", "une très bonne épaule").replace("C’est le jambon qu’on", "C’est l’épaule qu’on").replace("du jambon est suivi", "de l’épaule est suivi")), notes: R.note, f, img: J ? "lame" : "jambon-papier", fond: J ? "terre" : "brique",
    fiche: [["Morceau", J ? "Patte arrière" : "Patte avant"], ["Race", R.race], ["Nourriture", R.ali], ["Bague sur la patte", R.bague], ["Poids d’une pièce", `${D[0]} à ${D[1]} kg`.replaceAll(".", ",")], ["Affinage", D[2]], ["Ingrédients", `${J ? "Jambon" : "Épaule"} de porc ibérique, sel, ${D[3]}`], ["Allergènes", "Aucun, et sans gluten"], ["Origine", LIEU], ["Conservation", "Au frais et au sec. Retirez la housse de transport dès l’arrivée."]] };
}
const charc = (id, nom, sous, k, notes, intro, servir) => ({ id, cat: "charcuterie", nom, court: nom, sous, intro, notes, servir, img: "etal", fond: "", f: [{ id: "piece", n: "À la pièce", d: "Prix au kilo, pièce pesée à la commande", k }],
  fiche: [["Vendu", "À la pièce, entière"], ["Ingrédients", "[LISTE DE L’ÉTIQUETTE]"], ["Poids d’une pièce", "[POIDS]"], ["Origine", LIEU], ["Conservation", "[CONSIGNE DE L’ÉTIQUETTE]"]] });
const huile = (id, nom, sous, p, d, img, intro, x) => ({ id, cat: "huile", nom, court: nom, sous, intro, notes: [], img, fond: "large", f: [{ id: "u", n: id === "huile-coffret" ? "Le coffret" : id === "huile-bidon" ? "Le bidon" : "La bouteille", d, p }],
  fiche: [["Domaine", "La Matilla, à Carmona"], ["Type", "Huile d’olive vierge extra"], ["Extraction", "À froid"], ...x, ["Origine", "Andalousie, Espagne"], ["Conservation", "À l’abri de la lumière et de la chaleur"]] });
const PRODUITS = [
  jambon("jabugo", 57, 108, 17, 18), jambon("b100", 53, 99, 14, 16), jambon("b50", 47, 89, 13, 15), jambon("campo", 35, 60, 12, 13), jambon("cebo", 33, 56, 11, 12),
  epaule("jabugo", 38, 69), epaule("b100", 36, 65, 14, 16), epaule("b50", 35, 63), epaule("campo", 31, 55, 12, 13), epaule("cebo", 29, 51, 11, 12),
  charc("lomo-bellota-100", "Caña de lomo* de bellota* 100 % ibérique", "Longe de porc séchée", 62, [N.lomo, N.bellota], "Le plus beau morceau du dos, séché entier. Presque pas de gras autour, mais de fines veines à l’intérieur.", "En tranches très fines, à température ambiante."),
  charc("lomo-bellota", "Caña de lomo* de bellota* ibérique", "Longe de porc séchée", 42, [N.lomo, N.bellota], "La longe d’un cochon nourri aux glands, séchée entière. Maigre, fondante, avec un goût net.", "En tranches très fines, à température ambiante."),
  charc("lomo-campo", "Caña de lomo* de cebo de campo* ibérique", "Longe de porc séchée", 45, [N.lomo, N.campo], "La longe d’un cochon élevé avec accès au plein air. Plus douce, facile à aimer.", "En tranches très fines, à température ambiante."),
  charc("lomito-bellota", "Lomito* de bellota* ibérique", "Pièce d’échine séchée, fondante", 59, [N.lomito, N.bellota], "Une petite pièce, très persillée. Elle fond plus vite que la longe et reste longtemps en bouche.", "Seul, sans pain, pour bien le goûter."),
  charc("lomito", "Lomito* ibérique", "Pièce d’échine séchée, fondante", 48, [N.lomito], "Une petite pièce persillée et tendre. Pour ceux qui trouvent la longe trop maigre.", "En tranches fines, avec un filet d’huile."),
  charc("chorizo", "Chorizo ibérique", "Au pimentón*, à trancher", 21, [N.pim], "Rouge de pimentón*, c’est lui qui donne la couleur et le parfum. Celui que tout le monde connaît, en mieux.", "En tranches épaisses, avec du pain."),
  charc("salchichon", "Salchichón* ibérique", "Saucisson sec, à trancher", 21, [N.salch], "Le cousin du chorizo, sans pimentón. Plus doux et poivré.", "En tranches fines, à l’apéritif."),
  charc("jabuguito", "Jabuguito* ibérique", "Petit chorizo pour l’apéritif", 13, [N.jabu], "Un chorizo en miniature. On le pose sur la table et il disparaît.", "Entier, avec les doigts. Ou quelques minutes à la poêle."),
  charc("morcon-lomo", "Morcón* de lomo ibérique", "Gros saucisson de longe", 27, [N.morcon, "lomo : longe"], "De gros morceaux de longe dans un gros boyau. À la coupe, on voit bien la viande.", "En grandes tranches fines."),
  charc("morcon-chorizo", "Morcón* de chorizo ibérique", "Gros chorizo, plus moelleux", 21, [N.morcon], "Le chorizo dans sa version large. Comme il est plus gros, il reste plus moelleux.", "En grandes tranches, dans un bon pain."),
  huile("huile-arbequina", "Arbequina, première récolte", "La plus vive. À goûter crue, sur une tomate.", 23, "[CONTENANCE]", "arbequina", "Suave et fruitée, avec un piquant en fin de bouche. Elle arrive dans une bouteille en céramique blanche, avec un bouchon en bois et une attache en cuir.", [["Olive", "Arbequina"], ["Contenance", "[CONTENANCE]"], ["À utiliser", "Crue, sur une tomate, du poisson ou du pain grillé"]]),
  huile("huile-verte", "Arbequina, bouteille verte", "Fruitée et vive, pour tous les jours. 50 cl.", 14, "50 cl, soit 28,00 €/L", "verte", "Fruitée, avec un goût d’herbe fraîche. Celle qu’on verse sans compter.", [["Olive", "Arbequina"], ["Contenance", "50 cl"], ["À utiliser", "Crue, sur des tomates ou du poisson, ou en cuisson douce"]]),
  huile("huile-coupage", "Coupage", "Picual et arbequina, rond et équilibré. 50 cl.", 13, "50 cl, soit 26,00 €/L", "coupage", "Deux olives dans la même bouteille : la douceur de l’arbequina, le caractère de la picual. Un goût d’herbe verte et d’amande, un peu amer et un peu piquant.", [["Olives", "Picual et arbequina"], ["Contenance", "50 cl"], ["À utiliser", "Tous les jours, surtout crue"]]),
  huile("huile-bidon", "Arbequina, bidon 1 L", "Douce et fruitée, pour toute la cuisine.", 12, "1 L, soit 12,00 €/L", "bidon", "Le même olivier, en grand format. Douce, avec un petit goût d’amande.", [["Olive", "Arbequina"], ["Contenance", "1 L"], ["À utiliser", "Sur les légumes, dans les salades, ou en cuisson douce"]]),
  huile("huile-coffret", "Coffret dégustation", "Trois olives à comparer sur du pain, 3 × 25 cl.", 42, "3 × 25 cl, soit 56,00 €/L", "trio", "Trois bouteilles, trois olives. On coupe du pain, on goûte, et chacun choisit sa préférée.", [["Olives", "Hojiblanca, arbosana et picual"], ["Contenance", "3 × 25 cl"], ["À offrir", "À quelqu’un qui aime cuisiner"]])
];
Object.entries({
  "lomo-bellota-100": "Tout le goût, presque pas de gras.", "lomo-bellota": "Fine, nette, vite finie.", "lomo-campo": "La longe que les enfants vous volent.",
  "lomito-bellota": "Petit morceau, longue mémoire.", "lomito": "Le secret bien gardé du comptoir.", "chorizo": "Encore une tranche ? Oui, encore une.",
  "salchichon": "Coupez-en plus que prévu.", "jabuguito": "On dit qu’on en prend un. On en prend six.", "morcon-lomo": "De grandes tranches pour de grandes faims.",
  "morcon-chorizo": "Le chorizo qui voit large.", "huile-arbequina": "Elle pique un peu. C’est bon signe.", "huile-coupage": "Celle qui finit toujours la première.",
  "huile-verte": "Posée sur la table, elle n’en repart plus.", "huile-bidon": "Un litre. On se croit tranquille.",
  "huile-coffret": "Trois bouteilles, un débat à table."
}).forEach(([id, a]) => PRODUITS.find(p => p.id === id).accroche = a);
// Photos propres a un produit. "etal" reste pour ceux qui n'en ont pas encore.
Object.entries({
  chorizo: ["chorizo", "Chorizo coupé en tranches épaisses sur une planche"],
  "lomo-bellota-100": ["v-lomo-bellota-100", "Longe séchée et ses tranches sur une planche"], "lomo-bellota": ["v-lomo-bellota", "Longe séchée, coupée, sur une planche"], "lomo-campo": ["v-lomo-campo", "Longe séchée, coupée, sur une planche"],
  "lomito-bellota": ["v-lomito-bellota", "Échine séchée très persillée, en tranches"], lomito: ["v-lomito", "Pièce d’échine séchée entière"], salchichon: ["v-salchichon", "Saucisson sec coupé sur une planche"],
  "morcon-lomo": ["v-morcon-lomo", "Gros saucisson entier, ficelé"], "morcon-chorizo": ["v-morcon-chorizo", "Gros chorizo ficelé, ouvert en deux"],
  ...Object.fromEntries(Object.keys(RACES).flatMap(r => [["jambon-" + r, ["v-jambon-" + r, "Jambon entier, déjà entamé"]], ["epaule-" + r, ["v-epaule", "Épaule désossée, coupée en deux"]]]))
}).forEach(([id, [img, alt]]) => Object.assign(PRODUITS.find(p => p.id === id), { img, alt }, img.startsWith("v-") ? { fond: /lomo-b|lomo-c|lomito-b|salch/.test(img) ? "clair bord" : "clair objet" } : {}));
// Fiches des charcuteries : poids, affinage, ingredients.
const LONGE = "Longe de porc ibérique, sel, sucre, épices, antioxydant E301, conservateurs E250 et E252";
const GROS = "sel, pimentón, dextrine, sirop de glucose, épices, protéines végétales, dextrose, fibres végétales, amidon, stabilisants E450 et E451, ferments, antioxydants E301 et E330, conservateur E252, colorant";
Object.entries({
  "lomo-bellota-100": [.5, .6, "Environ 90 jours", LONGE], "lomo-bellota": [.5, .6, "Environ 90 jours", LONGE], "lomo-campo": [.5, .6, "Environ 90 jours", LONGE],
  "lomito-bellota": [.45, 0, "Environ 3 mois", "Échine de porc ibérique, sel, ail, épices, sucre, antioxydant E301, conservateurs E252 et E250"], lomito: [.45, 0, "Environ 3 mois", "Échine de porc ibérique, sel, ail, épices, sucre, antioxydant E301, conservateurs E252 et E250"],
  chorizo: [.5, .6, "", "Viande de porc ibérique, pimentón, sel, ail, dextrine, épices, protéines de porc, dextrose, stabilisants E451 et E452, antioxydants E316 et E331, conservateurs E252 et E250, colorant E120"],
  salchichon: [.5, .6, "", "Viande de porc ibérique, sel, sirop de glucose, sucre, dextrose, épices, dextrine, ferments, émulsifiants E451 et E450, antioxydant E316, conservateur E252, colorant E120"],
  "morcon-lomo": [.7, .8, "", "Viande de porc ibérique (dont longe, 15 % minimum), " + GROS], "morcon-chorizo": [.7, .8, "", "Viande de porc ibérique, " + GROS]
}).forEach(([id, [a, b, duree, ingr]]) => {
  const p = PRODUITS.find(x => x.id === id), k = p.f[0].k, g = x => Math.round(x * 1000);
  p.f[0].d = b ? `${g(a)} à ${g(b)} g, soit environ ${Math.round(a * k)} à ${Math.round(b * k)} €` : `Environ ${g(a)} g, soit environ ${Math.round(a * k)} €`;
  p.fiche = [["Vendu", "À la pièce, sous vide"], ["Poids d’une pièce", b ? `${g(a)} à ${g(b)} g` : `Environ ${g(a)} g`], ...(duree ? [["Affinage", duree]] : []), ["Ingrédients", ingr], ["Allergènes", "Aucun, et sans gluten"], ["Origine", LIEU], ["Conservation", "Au frais et au sec. Ouvrez le sachet un peu avant de servir."]];
});
