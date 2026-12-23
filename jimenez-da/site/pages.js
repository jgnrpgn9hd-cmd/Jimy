// Pages de texte. Tout ce qui est entre [crochets] reste à compléter avant l'ouverture.
const PAGES = {
  livraison: ["Livraison", "Un jambon, ça voyage bien. Encore faut-il bien l’emballer.", [
    ["Combien ça coûte ?", "5,90 € en point relais, 9,90 € à la maison. Offerte dès 90 € de commande."],
    ["Où livrez-vous ?", "En France métropolitaine, pour commencer."],
    ["En combien de temps ?", "On prépare votre colis sous 2 jours ouvrés. Comptez ensuite 2 à 3 jours à la maison, 3 à 5 jours en point relais. Vous recevez un numéro de suivi quand il part."],
    ["Quand partent les colis ?", "Du lundi au jeudi, pour éviter qu’un jambon passe le week-end dans un entrepôt."],
    ["Et les pièces vendues au kilo ?", "Chaque pièce a son propre poids. On la pèse, on vous donne le prix exact, et vous payez seulement après avoir dit oui."],
    ["À l’arrivée", "Ouvrez le colis tout de suite, et suivez la consigne de conservation de l’étiquette. Si quelque chose est abîmé, prenez une photo et écrivez-nous."]]],
  retours: ["Retours", "Un souci avec votre commande ? On s’en occupe.", [
    ["Produit abîmé ou erreur", "Écrivez-nous avec une photo et votre numéro de commande. On remplace ou on rembourse."],
    ["Changer d’avis", "[RÈGLE À VALIDER]. La loi donne 14 jours pour se rétracter, sauf exceptions, par exemple pour les produits qui s’abîment vite ou les produits scellés ouverts après la livraison."],
    ["Comment faire", "Contactez-nous avant de renvoyer quoi que ce soit. On vous dit où envoyer le colis."]]],
  questions: ["Vos questions", "Les choses qu’on nous demandera le plus souvent.", [
    ["Quelle différence entre un jambon et une épaule ?", "Le jambon est la patte arrière, plus grande et plus longuement affinée. L’épaule est la patte avant : plus petite, plus intense, moins chère."],
    ["D’où viennent vos jambons ?", "Des montagnes d’Aracena, près de Huelva, en Andalousie. C’est le pays du jambon de Jabugo. Ils sont affinés sur place, dans un séchoir naturel."],
    ["Couteau ou machine ?", "Au couteau, les tranches sont irrégulières et le goût change à chaque bouchée. À la machine, elles sont très fines et toutes pareilles."],
    ["Il y a des points blancs sur mon jambon", "Ce sont le plus souvent de petits cristaux qui se forment pendant l’affinage. Ils se mangent."],
    ["Je n’ai jamais coupé un jambon entier", "Prenez-le désossé, ou en sachets. Un jambon entier demande un support, un couteau long et un peu de patience."],
    ["Quand sortir le jambon ?", "Vingt minutes avant de manger. Froid, il perd son goût."]]],
  mentions: ["Mentions légales", "", [["Éditeur du site", "[NOM OU SOCIÉTÉ], [FORME JURIDIQUE ET CAPITAL], [ADRESSE]. SIRET : [NUMÉRO]. TVA : [NUMÉRO]."], ["Responsable de la publication", "[NOM]"], ["Contact", "[E-MAIL], [TÉLÉPHONE]"], ["Hébergeur", "[NOM ET ADRESSE DE L’HÉBERGEUR]"], ["Médiateur de la consommation", "[NOM ET SITE DU MÉDIATEUR]"]]],
  cgv: ["Conditions de vente", "Un premier plan, à faire relire avant l’ouverture.", [["Produits", "Les produits vendus sont ceux de la boutique, dans la limite des stocks."], ["Prix", "Les prix sont en euros, [TTC À CONFIRMER]. Les pièces vendues au kilo sont pesées avant le paiement."], ["Commande et paiement", "[MOYENS DE PAIEMENT]. La commande est confirmée par e-mail."], ["Livraison et retours", "Voir les pages Livraison et Retours."], ["Garanties", "Garantie légale de conformité et garantie des vices cachés. [TEXTE LÉGAL COMPLET À AJOUTER]"], ["Litiges", "[MÉDIATEUR DE LA CONSOMMATION]"]]],
  confidentialite: ["Vie privée", "Vos données servent à livrer votre commande. Pas plus.", [["Ce qu’on garde", "Nom, adresse, e-mail, téléphone et historique de commande."], ["Combien de temps", "[DURÉE DE CONSERVATION]"], ["Avec qui on les partage", "Le transporteur et le service de paiement, [LISTE À COMPLÉTER]."], ["Vos droits", "Vous pouvez demander à voir, corriger ou effacer vos données à [E-MAIL]."]]]
};
