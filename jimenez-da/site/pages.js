// Pages de texte. Tout ce qui est entre [crochets] reste à compléter avant l'ouverture.
const PAGES = {
  livraison: ["Livraison", "Un jambon, ça voyage bien. Encore faut-il bien l’emballer.", [
    ["Combien ça coûte ?", "8,90 € en point relais, 12,90 € à la maison. Offerte dès 120 € de commande."],
    ["Où livrez-vous ?", "En France métropolitaine, pour commencer."],
    ["En combien de temps ?", "On prépare votre colis sous 2 jours ouvrés. Comptez ensuite 2 à 3 jours à la maison, 3 à 5 jours en point relais. Vous recevez un numéro de suivi quand il part."],
    ["Quand partent les colis ?", "Du lundi au jeudi, pour éviter qu’un jambon passe le week-end dans un entrepôt."],
    ["Et les pièces vendues au kilo ?", "Chaque pièce a son propre poids. On la pèse, on vous donne le prix exact, et vous payez seulement après avoir dit oui."],
    ["À l’arrivée", "Ouvrez le colis tout de suite, et suivez la consigne de conservation de l’étiquette. Si quelque chose est abîmé, prenez une photo et écrivez-nous."]]],
  retours: ["Retours", "Un souci avec votre commande ? On s’en occupe.", [
    ["Produit abîmé ou erreur", "Écrivez-nous avec une photo et votre numéro de commande. On remplace ou on rembourse."],
    ["Changer d’avis", "[RÈGLE À VALIDER]. La loi donne 14 jours pour se rétracter, sauf exceptions, par exemple pour les produits qui s’abîment vite ou les produits scellés ouverts après la livraison."],
    ["Comment faire", "Contactez-nous avant de renvoyer quoi que ce soit. On vous dit où envoyer le colis."]]],
  mentions: ["Mentions légales", "", [["Éditeur du site", "[NOM OU SOCIÉTÉ], [FORME JURIDIQUE ET CAPITAL], [ADRESSE]. SIRET : [NUMÉRO]. TVA : [NUMÉRO]."], ["Responsable de la publication", "[NOM]"], ["Contact", "[E-MAIL], [TÉLÉPHONE]"], ["Hébergeur", "[NOM ET ADRESSE DE L’HÉBERGEUR]"], ["Médiateur de la consommation", "[NOM ET SITE DU MÉDIATEUR]"]]],
  cgv: ["Conditions de vente", "Un premier plan, à faire relire avant l’ouverture.", [["Produits", "Les produits vendus sont ceux de la boutique, dans la limite des stocks."], ["Prix", "Les prix sont en euros, [TTC À CONFIRMER]. Les pièces vendues au kilo sont pesées avant le paiement."], ["Commande et paiement", "[MOYENS DE PAIEMENT]. La commande est confirmée par e-mail."], ["Livraison et retours", "Voir les pages Livraison et Retours."], ["Garanties", "Garantie légale de conformité et garantie des vices cachés. [TEXTE LÉGAL COMPLET À AJOUTER]"], ["Litiges", "[MÉDIATEUR DE LA CONSOMMATION]"]]],
  confidentialite: ["Vie privée", "Vos données servent à livrer votre commande. Pas plus.", [["Ce qu’on garde", "Nom, adresse, e-mail, téléphone et historique de commande."], ["Combien de temps", "[DURÉE DE CONSERVATION]"], ["Avec qui on les partage", "Le transporteur et le service de paiement, [LISTE À COMPLÉTER]."], ["Vos droits", "Vous pouvez demander à voir, corriger ou effacer vos données à [E-MAIL]."]]]
};

// La FAQ. Mettre 1 à la fin d'une question l'affiche aussi sur l'accueil.
const eu = n => n.toFixed(2).replace(".", ",") + "\u00a0€";
const FAQ = [
  ["Bien choisir", [
    ["Quelle différence entre un jambon et une épaule ?", "Le jambon est la patte arrière, plus grande et plus longuement affinée. L’épaule est la patte avant : plus petite, plus intense, moins chère.", 1],
    ["Bellota*, cebo*, cebo de campo* : ça veut dire quoi ?", "C’est ce que le cochon a mangé. Bellota* : des glands et de l’herbe, sous les chênes. Cebo de campo* : des céréales et de l’herbe, avec un accès au plein air. Cebo* : des céréales, à la ferme."],
    ["À quoi sert la couleur de la bague sur la patte ?", "À ne pas se tromper. Noire : 100 % ibérique, nourri aux glands. Rouge : ibérique croisé, nourri aux glands. Verte : avec accès au plein air. Blanche : nourri aux céréales."],
    ["Je n’ai jamais goûté. Je commence par quoi ?", "Par un sachet de 100 g. Le cebo de campo* est équilibré et facile à aimer. Et si vous voulez comprendre pourquoi on en parle autant, prenez un bellota*."],
    ["Couteau ou machine ?", "Au couteau, les tranches sont irrégulières et le goût change à chaque bouchée. À la machine, elles sont très fines et toutes pareilles."]]],
  ["D’où ça vient", [
    ["C’est vraiment espagnol ?", "Espagnol de chez espagnol. Les jambons et la charcuterie viennent des montagnes d’Aracena, près de Huelva. Les huiles viennent d’Andalousie, du domaine La Matilla.", 1],
    ["Combien de temps un jambon est-il affiné ?", "D’environ 24 mois à plus de 36 mois selon le jambon, et au moins 12 mois pour une épaule. La durée est écrite sur chaque fiche."],
    ["Où trouver les ingrédients et les allergènes ?", "Sur la fiche de chaque produit, et sur son étiquette. En cas d’allergie, écrivez-nous avant de commander."]]],
  ["À la maison", [
    ["Je n’ai jamais coupé un jambon entier. Je fais comment ?", "Le plus simple : prenez-le en sachets, déjà tranché. Un jambon entier demande un support, un couteau long et un peu de patience.", 1],
    ["Quand faut-il sortir le jambon ?", "Vingt minutes avant de manger. Froid, il perd son goût."],
    ["Il y a des points blancs sur mon jambon. C’est normal ?", "Oui. Ce sont le plus souvent de petits cristaux qui se forment pendant l’affinage. Ils se mangent."],
    ["Comment garder un jambon entamé ?", "Au frais et au sec, la coupe bien couverte. Tranchez seulement ce que vous mangez, et suivez la consigne de l’étiquette."],
    ["Pourquoi l’huile pique un peu ?", "Parce que les olives sont cueillies tôt. C’est bon signe : l’huile est fraîche et pleine de goût."]]],
  ["Commande et livraison", [
    ["Combien coûte la livraison ?", `${eu(LIVRAISON.modes.relais.p)} en point relais, ${eu(LIVRAISON.modes.domicile.p)} à la maison. Offerte dès ${LIVRAISON.offertDes}\u00a0€ de commande.`, 1],
    ["Quand vais-je recevoir mon colis ?", "On le prépare sous 2 jours ouvrés. Comptez ensuite 2 à 3 jours à la maison, 3 à 5 jours en point relais. Les colis partent du lundi au jeudi."],
    ["Où livrez-vous ?", "En France métropolitaine, pour commencer."],
    ["Pourquoi certains prix sont au kilo ?", "Parce que chaque pièce a son propre poids. On la pèse, on vous donne le prix exact, et vous payez seulement après avoir dit oui.", 1],
    ["Mon colis est abîmé. Je fais quoi ?", "Prenez une photo et écrivez-nous avec votre numéro de commande. On remplace ou on rembourse."]]]
];
