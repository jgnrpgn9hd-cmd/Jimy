const pptxgen = require('pptxgenjs');
const { applyTheme } = require('/root/.claude/skills/synced/02482a84-12a4-4e3f-add0-42d448d2f581_aa6104c7-d457-47b7-b527-0f8849cb371a/pptx/scripts/apply_theme.js');
const L = '/home/user/Jimy/scutify/pilates/branding/logo_officiel_VAURE/final_n1/';
const OUT = '/home/user/Jimy/scutify/pilates/branding/VAURE_4_benefices_emotionnels.pptx';

const THEME = { name: 'VAURE', headFontFace: 'Arial', bodyFontFace: 'Arial',
  colors: { dk1: '1E1712', lt1: 'FFFFFF', dk2: '4C4540', lt2: 'E8F6F6', accent1: '85CED1', accent2: '1E1712', accent3: '5FB8BC',
            accent4: '4C4540', accent5: 'E8F6F6', accent6: '85CED1', hlink: '1E1712', folHlink: '4C4540' } };

(async () => {
  const pres = new pptxgen();
  pres.layout = 'LAYOUT_16x9';               // 10 x 5.625 in
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = 'VAURE – Les 4 bénéfices émotionnels du kit';
  const C = pres.SchemeColor;

  pres.defineSlideMaster({ title: 'COUVERTURE', background: { color: '85CED1' },
    objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 1.9, w: 8.4, h: 1.5, fontSize: 38, bold: false, color: C.text1, charSpacing: 2, valign: 'top' }, text: '' } },
              { placeholder: { options: { name: 'body', type: 'body', x: 0.6, y: 3.45, w: 7.5, h: 0.9, fontSize: 16, color: C.text1, valign: 'top' }, text: '' } }] });
  pres.defineSlideMaster({ title: 'CONTENU', background: { color: 'FFFFFF' },
    objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 0.45, w: 8.8, h: 0.75, fontSize: 26, color: C.text1, charSpacing: 2, valign: 'top' }, text: '' } },
              { text: { text: 'VAURE', options: { x: 7.9, y: 5.08, w: 1.5, h: 0.25, fontSize: 10, color: '1E1712', charSpacing: 4, align: 'right', margin: 0 } } }],
    slideNumber: { x: 0.6, y: 5.1, w: 0.6, h: 0.25, fontSize: 9, color: '4C4540' } });

  // 1. Couverture
  let s = pres.addSlide({ masterName: 'COUVERTURE' });
  s.addText('VAURE', { x: 0.6, y: 0.6, w: 3, h: 0.4, fontSize: 16, color: C.text1, charSpacing: 6, margin: 0, isTextBox: true });
  s.addText('LES 4 BÉNÉFICES ÉMOTIONNELS DU KIT', { placeholder: 'title' });
  s.addText('Le kit VAURE couleur chocolat, 49,90 €. Méthode Scutify en 4 étapes.', { placeholder: 'body' });
  s.addNotes('Présentation des 4 bénéfices émotionnels du kit VAURE, construits avec la méthode Scutify.');

  // 2. Les 4 phrases
  s = pres.addSlide({ masterName: 'CONTENU' });
  s.addText('LES 4 PHRASES À RETENIR', { placeholder: 'title' });
  const P = [['Le prix', "Pour le prix de deux cours en studio, t'as tout le matériel chez toi."],
             ['Les horaires', 'Tu en fais quand tu veux, même à 22 h en pyjama.'],
             ['Le bazar', 'Pour une fois, tes accessoires de sport vont avec ton salon.'],
             ['Débuter', 'Tu commences chez toi, tranquille, personne ne te regarde.']];
  P.forEach(([k, v], i) => {
    const x = 0.6 + (i % 2) * 4.5, y = 1.4 + Math.floor(i / 2) * 1.75;
    s.addShape(pres.shapes.RECTANGLE, { x, y, w: 4.2, h: 1.5, fill: { color: i === 0 || i === 3 ? 'E8F6F6' : 'F4F4F4' }, line: { type: 'none' }, objectName: 'carte ' + (i + 1) });
    s.addText(String(i + 1), { x: x + 0.25, y: y + 0.2, w: 0.5, h: 0.4, fontSize: 20, bold: true, color: C.text1, margin: 0, isTextBox: true });
    s.addText(k.toUpperCase(), { x: x + 0.8, y: y + 0.24, w: 3.1, h: 0.35, fontSize: 11, color: C.text2, charSpacing: 2, margin: 0, isTextBox: true });
    s.addText(v, { x: x + 0.25, y: y + 0.65, w: 3.75, h: 0.75, fontSize: 15, bold: true, color: C.text1, margin: 0, valign: 'top', isTextBox: true });
  });

  // 3-6. Un bénéfice par diapo : les 4 étapes en colonnes
  const B = [
    ['LE PRIX DU STUDIO', 'Elle adore le Pilates en studio, mais une séance coûte 25 à 35 €. Elle annule ou culpabilise.', 'Le soulagement',
      'Les accessoires d\'un cours au sol (ballon, cercle, 3 bandes, brique, 2 sliders, rouleau) pour 49,90 €, une seule fois.', "Pour le prix de deux cours en studio, t'as tout le matériel chez toi."],
    ['LES HORAIRES', 'Entre le travail, les trajets et la maison, les créneaux ne collent jamais. Elle rate ses cours, puis arrête.', 'La liberté',
      'Le kit reste chez elle, prêt à servir, et se range dans un placard. Pas de réservation, pas de trajet.', 'Tu en fais quand tu veux, même à 22 h en pyjama.'],
    ["LE BAZAR D'ACCESSOIRES", 'Des accessoires achetés au hasard, dépareillés, de toutes les couleurs. Ils finissent au fond d\'un placard.', 'La fierté',
      'Les 8 pièces sont assorties, dans une seule couleur chocolat qui va avec la déco.', 'Pour une fois, tes accessoires de sport vont avec ton salon.'],
    ['LA PEUR DE DÉBUTER', "Elle n'ose pas entrer dans un studio où tout le monde a l'air de savoir faire. Peur d'être regardée.", 'La confiance',
      'La brique pour se placer, le ballon et le cercle pour les bases, le rouleau pour finir en douceur.', 'Tu commences chez toi, tranquille, personne ne te regarde.']];
  const steps = ['1 · LA SITUATION', "2 · L'ÉMOTION", '3 · LE PRODUIT'];
  B.forEach(([titre, sit, emo, prod, phrase], i) => {
    s = pres.addSlide({ masterName: 'CONTENU' });
    s.addText(`BÉNÉFICE ${i + 1} · ${titre}`, { placeholder: 'title' });
    [sit, emo, prod].forEach((txt, j) => {
      const x = 0.6 + j * 2.95;
      s.addText(steps[j], { x, y: 1.35, w: 2.7, h: 0.3, fontSize: 10, color: C.text2, charSpacing: 2, margin: 0, isTextBox: true });
      s.addShape(pres.shapes.LINE, { x, y: 1.7, w: 2.7, h: 0, line: { color: '1E1712', width: 0.75 }, objectName: 'ligne étape ' + (j + 1) });
      s.addText(txt, { x, y: 1.82, w: 2.7, h: 1.45, fontSize: j === 1 ? 22 : 14, bold: j === 1, color: C.text1, margin: 0, valign: 'top', isTextBox: true });
    });
    s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: 3.45, w: 8.8, h: 1.4, fill: { color: '85CED1' }, line: { type: 'none' }, objectName: 'bloc phrase' });
    s.addText('4 · LA PHRASE', { x: 0.9, y: 3.6, w: 4, h: 0.3, fontSize: 10, color: C.text1, charSpacing: 2, margin: 0, isTextBox: true });
    s.addText('« ' + phrase + ' »', { x: 0.9, y: 3.95, w: 8.2, h: 0.75, fontSize: 22, bold: true, color: C.text1, margin: 0, valign: 'top', isTextBox: true });
    s.addNotes(`Bénéfice ${i + 1} : ${titre.toLowerCase()}. Émotion visée : ${emo.toLowerCase()} (jamais nommée dans la phrase).`);
  });

  // 7. Règles
  s = pres.addSlide({ masterName: 'CONTENU' });
  s.addText('LES RÈGLES SUIVIES', { placeholder: 'title' });
  const R = [["On ne nomme pas l'émotion", 'La phrase la fait ressentir, elle ne la dit pas.'],
             ["On n'en fait pas trop", 'Une idée par phrase, des détails concrets.'],
             ['On parle à la cliente', 'Tutoiement, ton parlé, comme dans un magasin.'],
             ['Aucune promesse médicale', 'On parle de bien-être, jamais de soin.']];
  R.forEach(([t, d], i) => {
    const y = 1.4 + i * 0.85;
    s.addText(String(i + 1), { x: 0.6, y, w: 0.55, h: 0.55, fontSize: 18, bold: true, color: C.text1, align: 'center', valign: 'middle', fill: { color: 'E8F6F6' }, margin: 0, isTextBox: true });
    s.addText([{ text: t, options: { bold: true, fontSize: 16, breakLine: true } }, { text: d, options: { fontSize: 14, color: '4C4540' } }],
              { x: 1.4, y: y - 0.05, w: 7.8, h: 0.7, color: C.text1, margin: 0, valign: 'middle', isTextBox: true });
  });
  s.addText('La phrase 1 tient tant que le kit coûte moins que deux séances en studio (50 à 70 €).', { x: 0.6, y: 4.75, w: 7.5, h: 0.3, fontSize: 10, color: C.text2, margin: 0, isTextBox: true });

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log('ok');
})();
