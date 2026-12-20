const pptxgen = require('pptxgenjs');
const { applyTheme } = require('/root/.claude/skills/synced/02482a84-12a4-4e3f-add0-42d448d2f581_aa6104c7-d457-47b7-b527-0f8849cb371a/pptx/scripts/apply_theme.js');
const A = __dirname + '/';
const OUT = '/home/user/Jimy/scutify/pilates/branding/Branding_Jairo_pour_Enora.pptx';
const THEME = { name: 'Aqua', headFontFace: 'Arial', bodyFontFace: 'Arial',
  colors: { dk1: '1E1712', lt1: 'FFFFFF', dk2: '4C4540', lt2: 'E8F6F6', accent1: '85CED1', accent2: '1E1712', accent3: '5FB8BC',
            accent4: '4C4540', accent5: 'E8F6F6', accent6: '85CED1', hlink: '1E1712', folHlink: '4C4540' } };
(async () => {
  const pres = new pptxgen();
  pres.layout = 'LAYOUT_16x9';
  pres.theme = { headFontFace: 'Arial', bodyFontFace: 'Arial' };
  pres.title = 'Branding – kit de Pilates – Jairo';
  const C = pres.SchemeColor;
  pres.defineSlideMaster({ title: 'COUVERTURE', background: { color: '85CED1' },
    objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 1.6, w: 8.8, h: 1.5, fontSize: 36, color: C.text1, charSpacing: 2, valign: 'top' }, text: '' } },
              { placeholder: { options: { name: 'body', type: 'body', x: 0.6, y: 3.2, w: 8.8, h: 0.9, fontSize: 15, color: C.text1, valign: 'top' }, text: '' } }] });
  pres.defineSlideMaster({ title: 'CONTENU', background: { color: 'FFFFFF' },
    objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 0.3, w: 8.8, h: 0.6, fontSize: 22, color: C.text1, charSpacing: 2, valign: 'top' }, text: '' } }],
    slideNumber: { x: 0.6, y: 5.25, w: 0.6, h: 0.25, fontSize: 9, color: '4C4540' } });
  const sl = (t) => { const s = pres.addSlide({ masterName: 'CONTENU' }); s.addText(t, { placeholder: 'title' }); return s; };
  const tx = (s, t, o) => s.addText(t, Object.assign({ color: C.text1, margin: 0, valign: 'top', isTextBox: true, fontSize: 11 }, o));
  const box = (s, o, name) => s.addShape(pres.shapes.RECTANGLE, Object.assign({ line: { type: 'none' }, objectName: name }, o));
  const note = (s, t) => tx(s, t, { x: 1.3, y: 5.22, w: 8.1, h: 0.3, fontSize: 8.5, color: C.text2 });

  let s;
  const H = (t) => ({ text: t, options: { bold: true, color: 'FFFFFF', fill: { color: '1E1712' } } });
  if (false) { // diapos retirées à la demande de Jairo : couverture et sommaire
  // 1 Couverture
  s = pres.addSlide({ masterName: 'COUVERTURE' });
  s.addText('BRANDING DU KIT DE PILATES', { placeholder: 'title' });
  s.addText('Les livrables de la séance du 27/11/2026. Jairo, le 06/12/2026.', { placeholder: 'body' });

  // 2 Liste
  s = sl('SOMMAIRE');
  const rows = [[H('Livrable'), H('Diapo'), H('Où j\'en suis')],
    ['Qui on est (cible, valeurs, ton)', '3', 'Fait'],
    ['Forces = arguments de vente', '4', 'Fait'],
    ['SWOT retravaillé', '5', 'Fait'],
    ['4 bénéfices émotionnels', '6', 'Fait'],
    ['4 bénéfices fonctionnels', '7', 'Fait, chiffres à confirmer avec la fiche technique'],
    ['Statistiques vérifiées', '8', 'Fait, avec les sources'],
    ['Concurrents et leurs prix', '9-10', 'Fait, avec les captures de leurs sites'],
    ['3 noms de marque en .com', '11', 'Libres le 06/12. Recherche INPI en cours'],
    ['3 logos (un par nom)', '12', 'Fait'],
    ['3 palettes de couleurs', '13', 'Fait'],
    ['2 typographies', '14', 'Fait'],
    ['Questionnaire clients', '15', 'Écrit, diffusion en cours'],
    ['Prochaines étapes', '16', '']];
  s.addTable(rows, { x: 0.6, y: 1.05, w: 8.8, colW: [4.0, 0.8, 4.0], rowH: 0.28, fontSize: 10, color: '1E1712', fontFace: 'Arial',
    border: { type: 'solid', pt: 0.5, color: 'D9D4CF' }, fill: { color: 'FFFFFF' }, margin: [0.03, 0.08, 0.03, 0.08], valign: 'middle' });

  }
  // 3 Qui on est
  s = sl('QUI ON EST');
  const id = [['La cible', 'Des femmes de 25 à 45 ans, souvent en appartement, qui aiment le Pilates mais trouvent le studio cher et peu pratique.'],
    ['Nos valeurs', 'Honnêteté : pas de faux avis, pas de promesse miracle. Simplicité. Le calme.'],
    ['Notre personnalité', "Une grande sœur qui fait du Pilates : douce, directe, jamais dans l'excès."],
    ["Pourquoi elle s'identifie", 'On parle de sa vraie vie : le prix du studio, les journées chargées, le petit salon.'],
    ['Ce qui nous rend unique', '8 accessoires assortis pour 49,90 €. Les kits relevés au même prix en ont 3 à 5.'],
    ['Notre ton', 'Tutoiement, mots simples (un enfant de 7 ans comprend), aucune fausse promesse.']];
  id.forEach(([k, v], i) => { const x = 0.6 + (i % 3) * 2.97, y = 1.1 + Math.floor(i / 3) * 2.0;
    box(s, { x, y, w: 2.8, h: 1.8, fill: { color: i % 2 ? 'F4F4F4' : 'E8F6F6' } }, 'carte ' + k);
    tx(s, k.toUpperCase(), { x: x + 0.2, y: y + 0.2, w: 2.4, h: 0.3, fontSize: 10, bold: true, charSpacing: 1 });
    tx(s, v, { x: x + 0.2, y: y + 0.55, w: 2.4, h: 1.15, fontSize: 11.5 }); });

  // 4 Forces
  s = sl('NOS FORCES = ARGUMENTS DE VENTE');
  const F = [['Kit corps complet', 'Cercle et ballon pour les abdos et les cuisses, bandes pour les fessiers et les bras, sliders pour le gainage, rouleau pour s\'étirer.'],
    ['Économie', '49,90 € une seule fois : le prix de deux séances en studio (25 à 35 € la séance).'],
    ['Tout assorti', '8 accessoires dans une seule couleur chocolat, qui vont avec la déco.'],
    ['Chez toi', "Pas d'horaires, pas de trajet : tu t'entraînes quand tu veux."],
    ['Pour débuter', 'Brique, ballon et cercle : les accessoires des cours débutants, pour apprendre les bases.'],
    ['Compact', 'Tout tient dans une boîte et se range dans un placard.'],
    ['Honnête', 'Pas de faux avis, pas de fausse promo, pas de promesse miracle.']];
  F.forEach(([k, v], i) => { const y = 1.05 + i * 0.58;
    s.addShape(pres.shapes.LINE, { x: 0.6, y, w: 8.8, h: 0, line: { color: 'D9D4CF', width: 0.75 }, objectName: 'ligne force ' + (i + 1) });
    tx(s, k, { x: 0.6, y: y + 0.1, w: 2.2, h: 0.4, fontSize: 12, bold: true });
    tx(s, v, { x: 2.9, y: y + 0.1, w: 6.5, h: 0.45, fontSize: 11.5 }); });

  // 5 SWOT
  s = sl('SWOT DU KIT');
  const W = [['FORCES', 'E8F6F6', '8 accessoires assortis à 49,90 €.\nMoins cher que deux séances en studio.\nUne couleur qui va avec la déco.'],
    ['FAIBLESSES', 'F4F4F4', "Qualité perçue d'un kit acheté en ligne (bandes, matières).\nPas encore d'avis clients.\nLe tapis n'est pas dans le kit : il s'achète à part."],
    ['OPPORTUNITÉS', 'F4F4F4', 'Le Pilates grandit en France.\nPlus de sport seule chez soi : 8 % en 2018, 12 % en 2024 (INJEP).\nProposer le tapis à part. Défis sur Instagram.'],
    ['MENACES', 'E8F6F6', 'Vidéos et applis gratuites.\nKits moins chers sur les grandes plateformes.\nGrandes enseignes (Decathlon 39,99 €).\nRègles sur certaines matières (ex. silicone).']];
  W.forEach(([k, c, v], i) => { const x = 0.6 + (i % 2) * 4.45, y = 1.05 + Math.floor(i / 2) * 2.08;
    box(s, { x, y, w: 4.35, h: 1.98, fill: { color: c } }, 'swot ' + k);
    tx(s, k, { x: x + 0.25, y: y + 0.2, w: 3.9, h: 0.3, fontSize: 11, bold: true, charSpacing: 2 });
    tx(s, v, { x: x + 0.25, y: y + 0.55, w: 3.9, h: 1.35, fontSize: 11.5, paraSpaceAfter: 3 }); });

  // 6 Bénéfices émotionnels
  s = sl('4 BÉNÉFICES ÉMOTIONNELS');
  const E = [['Soulagée', "Avec ce kit, t'as tout le matériel d'un cours de Pilates chez toi, pour le prix de deux séances."],
    ['Libre', 'Avec ce kit chez toi, tu fais ton Pilates quand tu veux, même à 22 h en pyjama.'],
    ['Fière', 'Ce kit est tout assorti, couleur chocolat : pour une fois, tes accessoires de sport vont avec ton salon.'],
    ['En confiance', 'Avec ce kit, tu apprends les bases chez toi, tranquille, personne ne te regarde.']];
  E.forEach(([k, v], i) => { const x = 0.6 + (i % 2) * 4.45, y = 1.05 + Math.floor(i / 2) * 1.95;
    box(s, { x, y, w: 4.35, h: 1.8, fill: { color: i === 0 || i === 3 ? 'E8F6F6' : 'F4F4F4' } }, 'bénéfice ' + (i + 1));
    tx(s, `${i + 1} · ÉMOTION : ${k.toUpperCase()}`, { x: x + 0.25, y: y + 0.2, w: 3.9, h: 0.3, fontSize: 9.5, color: C.text2, charSpacing: 2 });
    tx(s, '« ' + v + ' »', { x: x + 0.25, y: y + 0.55, w: 3.9, h: 1.15, fontSize: 14, bold: true }); });
  note(s, "Règles Scutify : l'émotion n'est jamais écrite dans la phrase, on n'en fait pas trop, on parle à la bonne cible.");

  // 7 Bénéfices fonctionnels
  s = sl('4 BÉNÉFICES FONCTIONNELS');
  const FF = [[H('Caractéristique (le fait)'), H('Ce que ça justifie'), H('À confirmer avant de l\'écrire')],
    ['8 accessoires : ballon, cercle, 3 bandes, brique, 2 sliders, rouleau', 'Tout le cours au sol, rien à racheter', 'Contenu exact avec Scutify'],
    ['3 bandes de 3 résistances (légère, moyenne, forte)', 'On progresse à son rythme', 'Résistances sur la fiche technique'],
    ['Une seule couleur chocolat, toutes les pièces assorties', 'Joli chez soi, on le laisse sortir', 'Teinte réelle sur photo du fournisseur'],
    ['Compact et léger : une boîte, un placard', 'Possible dans un petit appartement', 'Dimensions et poids du colis']];
  s.addTable(FF, { x: 0.6, y: 1.05, w: 8.8, colW: [3.6, 2.6, 2.6], rowH: [0.35, 0.75, 0.75, 0.75, 0.75], fontSize: 11, color: '1E1712', fontFace: 'Arial',
    border: { type: 'solid', pt: 0.5, color: 'D9D4CF' }, fill: { color: 'FFFFFF' }, margin: [0.04, 0.1, 0.04, 0.1], valign: 'middle' });
  tx(s, "Je relève sur la fiche technique du fournisseur les matières, l'épaisseur, l'antidérapant et la charge supportée.", { x: 0.6, y: 4.6, w: 8.8, h: 0.4, fontSize: 10.5, color: C.text2 });

  // 8 Statistiques
  s = sl('DES CHIFFRES VRAIS POUR CRÉER LE BESOIN');
  const ST = [['20 %', 'des femmes font le renforcement musculaire recommandé (31 % des hommes).', 'Santé publique France, Baromètre 2021'],
    ['2 jours', 'par semaine de renforcement musculaire : la recommandation pour les adultes.', 'OMS, lignes directrices 2020'],
    ['58 %', 'des 15 ans et plus font du sport régulièrement.', 'INJEP / CRÉDOC, Baromètre 2024'],
    ['12 %', 'font du sport seuls avec un outil numérique (8 % en 2018).', 'INJEP / CRÉDOC, Baromètre 2024']];
  ST.forEach(([n, t, src], i) => { const x = 0.6 + i * 2.22;
    tx(s, n, { x, y: 1.25, w: 2.05, h: 0.8, fontSize: 36, bold: true, color: '5FB8BC' });
    tx(s, t, { x, y: 2.15, w: 2.05, h: 1.3, fontSize: 12 });
    tx(s, src, { x, y: 3.55, w: 2.05, h: 0.5, fontSize: 9, color: C.text2 }); });
  tx(s, 'Liens : beh.santepubliquefrance.fr/beh/2023/12-13 · who.int (activité physique et sédentarité) · injep.fr (Baromètre national des pratiques sportives 2024)', { x: 0.6, y: 4.5, w: 8.8, h: 0.45, fontSize: 9, color: C.text2 });

  // 9 Concurrents
  s = sl('LES CONCURRENTS ET LEURS PRIX');
  const names = ['Nature & Découvertes', 'Decathlon', 'Gaia Core', 'Notre kit', 'Osmose (promo)', 'Refyn', 'Fitcore (promo)'];
  const prices = [29.95, 39.99, 49, 49.9, 49.9, 74.99, 79.99];
  s.addChart(pres.charts.BAR, [{ name: 'Prix du kit (€)', labels: names, values: prices }], {
    x: 0.5, y: 1.0, w: 5.6, h: 4.1, barDir: 'bar', chartColors: ['C9C3BD', 'C9C3BD', 'C9C3BD', '5FB8BC', 'C9C3BD', 'C9C3BD', 'C9C3BD'],
    showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0.00 "€"', dataLabelFontSize: 10, dataLabelColor: '1E1712', dataLabelFontFace: '+mn-lt',
    catAxisLabelColor: '1E1712', catAxisLabelFontSize: 10, catAxisLabelFontFace: '+mn-lt', valAxisHidden: true, valGridLine: { style: 'none' }, catGridLine: { style: 'none' },
    showLegend: false, showTitle: true, title: 'Prix du kit (€)', titleFontSize: 11, titleColor: '4C4540', titleFontFace: '+mn-lt', catAxisOrientation: 'maxMin' });
  tx(s, [{ text: "Ce qu'il y a dedans", options: { bold: true, breakLine: true } },
    { text: 'Notre kit : 8 accessoires assortis.', options: { breakLine: true } },
    { text: 'Gaia Core : anneau, ballon, 3 bandes.', options: { breakLine: true } },
    { text: 'Osmose : 5. Fitcore : 5.', options: { breakLine: true } },
    { text: 'Refyn : anneau, ballon, 3 bandes, poids, programme vidéo.', options: { breakLine: true } },
    { text: 'Studio : 25 à 35 € la séance.' }], { x: 6.4, y: 1.2, w: 3.0, h: 2.6, fontSize: 11, paraSpaceAfter: 5 });
  tx(s, 'Les captures de leurs sites sont sur la diapo suivante.', { x: 6.4, y: 3.95, w: 3.0, h: 0.9, fontSize: 10, color: C.text2 });
  note(s, 'Prix relevés sur les sites le 29/11/2026.');

  // 10 Captures
  s = sl('LEURS SITES EN UN COUP D\'ŒIL');
  const CAP = [['refyn.png', 'Refyn : couleurs bordeaux, ambiance cadeau, livraison relais offerte.'],
    ['gaia-core.png', 'Gaia Core : 49 € (59 € barré), 1 mois de vidéos offert.'],
    ['osmose.png', 'Osmose : 49,90 € (89,90 € barré, -44 %).'],
    ['fitcore.png', 'Fitcore : 79,99 € (99,99 € barré), kit rose.'],
    ['betterme.png', "BetterMe : d'abord une application, le matériel vient en plus."]];
  CAP.forEach(([f, t], i) => { const x = 0.6 + (i % 3) * 2.97, y = 0.98 + Math.floor(i / 3) * 2.08;
    s.addImage({ path: '/home/user/Jimy/scutify/pilates/branding/concurrents_captures/' + f, x, y, w: 2.6, h: 2.6 * 850 / 1366, line: { color: 'D9D4CF', width: 0.5 }, altText: 'Capture du site ' + t.split(' :')[0] });
    tx(s, t, { x, y: y + 1.66, w: 2.8, h: 0.34, fontSize: 8.5 }); });
  tx(s, 'Ce que je retiens : presque tous affichent des prix barrés. Je ne le ferai pas : un prix, un seul, et vrai.', { x: 6.54, y: 3.3, w: 2.8, h: 1.6, fontSize: 11, bold: true });
  note(s, 'Captures faites le 06/12/2026 (pages d\'accueil ou page du kit).');

  // 11 Noms
  s = sl('3 NOMS DE MARQUE EN .COM');
  const N = [['VAURE Pilates', 'vaurepilates.com', 'Garde le nom actuel (vaure.com est déjà pris). Court, se dit facilement en français.'],
    ['Studio Galbe', 'studiogalbe.com', '« Galbe » parle tout de suite à une Française. galbe.com est pris.'],
    ['Vauriva', 'vauriva.com', 'Nom inventé, doux, facile à retenir, sans rapport direct avec le sport (comme Nike).']];
  N.forEach(([n, d, w], i) => { const x = 0.6 + i * 2.97;
    box(s, { x, y: 1.1, w: 2.8, h: 3.0, fill: { color: i === 0 ? 'E8F6F6' : 'F4F4F4' } }, 'nom ' + n);
    tx(s, n, { x: x + 0.2, y: 1.35, w: 2.4, h: 0.5, fontSize: 18, bold: true });
    tx(s, d, { x: x + 0.2, y: 1.9, w: 2.4, h: 0.3, fontSize: 11, color: '3E9599' });
    tx(s, w, { x: x + 0.2, y: 2.4, w: 2.4, h: 1.5, fontSize: 11.5 }); });
  tx(s, "Les 3 .com sont libres (registre des .com vérifié le 06/12/2026). Avant de réserver, je vérifie que le nom n'est pas déjà déposé à l'INPI.", { x: 0.6, y: 4.35, w: 8.8, h: 0.5, fontSize: 10.5, color: C.text2 });

  // 11 Logos
  s = sl('3 LOGOS, 3 NOMS');
  const LG = [['logo_n1.png', 1292, 340, 'VAURE Pilates', 'Style géométrique : capitales dessinées en traits fins, le E en 3 traits. Calme et épuré.'],
    ['logo_vauriva.png', 1032, 290, 'Vauriva', 'Style vivant : le symbole est une femme en « teaser », la posture en V du Pilates, qui reprend le V du nom. Minuscules rondes et franches.'],
    ['logo_studiogalbe.png', 566, 461, 'Studio Galbe', 'Style élégant : deux courbes dessinent la ligne d\'une taille, le « galbe ». Capitales à empattements espacées, comme un studio.']];
  LG.forEach(([f, wp, hp, t, d], i) => { const y = 1.05 + i * 1.38; let h = i === 2 ? 1.22 : 0.9, w = h * wp / hp; if (w > 4.6) { w = 4.6; h = w * hp / wp; }
    s.addShape(pres.shapes.LINE, { x: 0.6, y: y - 0.06, w: 8.8, h: 0, line: { color: 'D9D4CF', width: 0.75 }, objectName: 'ligne logo ' + (i + 1) });
    s.addImage({ path: A + f, x: 0.6, y: y + 0.08, w, h, altText: 'Logo ' + t });
    tx(s, t.toUpperCase(), { x: 5.6, y: y + 0.15, w: 3.8, h: 0.3, fontSize: 10, bold: true, charSpacing: 2 });
    tx(s, d, { x: 5.6, y: y + 0.5, w: 3.8, h: 0.75, fontSize: 11 }); });
  note(s, 'Des logos simples, faits pour être reconnus vite, en noir sur blanc comme en couleur.');

  // 12 Palettes
  s = sl('3 PALETTES DE COULEURS');
  const P = [['A · Aqua 2027', 'Calme et confiance : le bleu-vert rassure, le pastel apaise.', [['85CED1', 'Aqua'], ['E8F6F6', 'Aqua clair'], ['FFFFFF', 'Blanc'], ['4C4540', 'Gris chaud'], ['1E1712', 'Chocolat']]],
    ['B · Chocolat et crème (la couleur du kit)', 'Réconfort : le marron fait cocon, rassurant pour 30-45 ans.', [['F4ECE2', 'Crème'], ['D9C3A5', 'Sable'], ['8A5A3C', 'Caramel'], ['552B1D', 'Chocolat'], ['2B1710', 'Noir chaud']]],
    ['C · Brume de montagne', 'Silence et douceur : blanc neige, bois, comme un chalet.', [['F6F3EE', 'Neige'], ['ECE7DF', 'Brume'], ['C4A284', 'Beige'], ['5A3E2B', 'Bois'], ['1E1712', 'Chocolat']]]];
  P.forEach(([t, d, cols], i) => { const y = 1.0 + i * 1.38;
    tx(s, t, { x: 0.6, y, w: 3.3, h: 0.3, fontSize: 12, bold: true });
    tx(s, d, { x: 0.6, y: y + 0.38, w: 3.3, h: 0.7, fontSize: 10.5, color: C.text2 });
    cols.forEach(([c, n], j) => { const x = 4.1 + j * 1.07;
      box(s, { x, y, w: 0.97, h: 0.78, fill: { color: c }, line: { color: 'D9D4CF', width: 0.5 } }, 'couleur ' + n);
      tx(s, n + '\n#' + c, { x, y: y + 0.83, w: 0.97, h: 0.4, fontSize: 8, color: C.text2 }); }); });
  note(s, "Pas de rouge sur les boutons d'achat : il fait penser à une erreur.");

  // 13 Typographies
  s = sl('2 TYPOGRAPHIES');
  tx(s, 'POUR LES TITRES · INTER TIGHT, MOYEN, EN CAPITALES ESPACÉES', { x: 0.6, y: 1.05, w: 8.8, h: 0.3, fontSize: 10, bold: true, charSpacing: 1 });
  s.addImage({ path: A + 'typo_titre.png', x: 0.6, y: 1.4, w: 7.0, h: 7.0 * 204 / 1400, altText: 'Exemple Inter Tight' });
  tx(s, 'POUR LES TEXTES · INTER, NORMAL', { x: 0.6, y: 2.75, w: 8.8, h: 0.3, fontSize: 10, bold: true, charSpacing: 1 });
  s.addImage({ path: A + 'typo_texte.png', x: 0.6, y: 3.1, w: 7.0, h: 7.0 * 244 / 1400, altText: 'Exemple Inter' });
  tx(s, "Pourquoi : deux polices sans empattements, modernes et propres, faciles à lire sur téléphone. Gratuites (Google Fonts). Pas de police de luxe, qui irait mal avec un produit de sport.", { x: 0.6, y: 4.5, w: 8.8, h: 0.6, fontSize: 10.5, color: C.text2 });

  if (false) { // diapos retirées : questionnaire et prochaines étapes
  // 14 Questionnaire
  s = sl('LE QUESTIONNAIRE CLIENTS');
  const Q = ['Quel âge as-tu ?', 'Fais-tu du sport en ce moment ? Combien de fois par semaine ?', 'As-tu déjà essayé le Pilates ? Où (studio, vidéo, maison) ?',
    "Qu'est-ce qui t'empêche de faire du sport plus souvent ?", 'As-tu déjà commencé un sport puis arrêté ? Pourquoi ?', 'Combien de temps peux-tu y passer par jour, honnêtement ?',
    "Qu'aimerais-tu ressentir ou changer grâce au sport ?", 'As-tu de la place chez toi pour un tapis ?', "Qu'est-ce qui te ferait hésiter à acheter un kit de Pilates en ligne ?",
    'Dans un kit, qu\'est-ce qui compte le plus : prix, qualité, couleur, nombre d\'accessoires ?', 'Combien paierais-tu pour un kit de 8 accessoires de Pilates ?',
    'Où découvres-tu de nouvelles marques de sport ?', 'Quels mots utiliserais-tu pour décrire le corps que tu veux ?'];
  const col = (arr, x, start) => tx(s, arr.map((q, k) => ({ text: `${start + k}. ${q}`, options: { breakLine: k < arr.length - 1 } })), { x, y: 1.05, w: 4.3, h: 3.5, fontSize: 12, paraSpaceAfter: 9 });
  col(Q.slice(0, 7), 0.6, 1); col(Q.slice(7), 5.1, 8);
  tx(s, 'Je le mets sur Google Forms et je le partage (stories, groupes Pilates). Les réponses me donneront les vraies questions et les vrais mots des clientes.', { x: 0.6, y: 4.65, w: 8.8, h: 0.45, fontSize: 10.5, color: C.text2 });

  // 15 À faire
  s = sl('PROCHAINES ÉTAPES');
  const T = ['Diffuser le questionnaire et récolter les réponses.', "Mettre les captures des concurrents sur Canva pour les comparer.",
    "Vérifier le nom choisi à l'INPI, puis réserver le .com.",
    'Recevoir la fiche technique du kit (matières, résistances, dimensions).', 'Choisir avec toi 1 nom, 1 logo et 1 palette à la séance de validation.'];
  T.forEach((t, i) => { const y = 1.05 + i * 0.66;
    tx(s, String(i + 1), { x: 0.6, y, w: 0.5, h: 0.5, fontSize: 16, bold: true, align: 'center', valign: 'middle', fill: { color: 'E8F6F6' } });
    tx(s, t, { x: 1.3, y, w: 8.1, h: 0.5, fontSize: 13, valign: 'middle' }); });
  }

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log('ok');
})();
