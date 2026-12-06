const pptxgen = require('pptxgenjs');
const { applyTheme } = require('/root/.claude/skills/synced/02482a84-12a4-4e3f-add0-42d448d2f581_aa6104c7-d457-47b7-b527-0f8849cb371a/pptx/scripts/apply_theme.js');
const OUT = '/home/user/Jimy/scutify/pilates/branding/4_benefices_emotionnels.pptx';
const THEME = { name: 'Aqua', headFontFace: 'Arial', bodyFontFace: 'Arial',
  colors: { dk1: '1E1712', lt1: 'FFFFFF', dk2: '4C4540', lt2: 'E8F6F6', accent1: '85CED1', accent2: '1E1712', accent3: '5FB8BC',
            accent4: '4C4540', accent5: 'E8F6F6', accent6: '85CED1', hlink: '1E1712', folHlink: '4C4540' } };
(async () => {
  const pres = new pptxgen();
  pres.layout = 'LAYOUT_16x9';
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = 'Trouve tes bénéfices émotionnels en 4 étapes';
  const C = pres.SchemeColor;
  pres.defineSlideMaster({ title: 'COUVERTURE', background: { color: '85CED1' },
    objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 1.7, w: 8.8, h: 1.5, fontSize: 36, color: C.text1, charSpacing: 2, valign: 'top' }, text: '' } },
              { placeholder: { options: { name: 'body', type: 'body', x: 0.6, y: 3.3, w: 8.8, h: 0.6, fontSize: 16, color: C.text1, valign: 'top' }, text: '' } }] });
  pres.defineSlideMaster({ title: 'CONTENU', background: { color: 'FFFFFF' },
    objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 0.35, w: 8.8, h: 0.6, fontSize: 24, color: C.text1, charSpacing: 2, valign: 'top' }, text: '' } }],
    slideNumber: { x: 0.6, y: 5.2, w: 0.6, h: 0.25, fontSize: 9, color: '4C4540' } });

  let s = pres.addSlide({ masterName: 'COUVERTURE' });
  s.addText('TROUVE TES BÉNÉFICES ÉMOTIONNELS EN 4 ÉTAPES', { placeholder: 'title' });
  s.addText('4 réponses, une par bénéfice.', { placeholder: 'body' });

  const Q = [['Étape 1 – Quelle situation inconfortable vit ton client ?', "Qu'est-ce qu'il vit de frustrant, douloureux dans son quotidien ?"],
             ['Étape 2 – Quelle émotion ressentirait-il si ce problème disparaissait ?', "Qu'est-ce qu'il ressentirait si tu réglais ça d'un coup ?"],
             ['Étape 3 – Quelle fonctionnalité/solution de ton produit règle ce problème ?', "Qui fait passer ton client de l'étape 1 à l'étape 2 ?"],
             ['Étape 4 – Mets tout ça ensemble en une phrase simple, claire, directe.', 'Une phrase que tu pourrais dire dans un magasin.']];
  const B = [
    ['1', "Elle adore le Pilates, mais un cours en studio coûte 25 à 35 €. Elle y va moins qu'elle voudrait.", 'Soulagée.',
      'Un kit de 8 accessoires de Pilates (ballon, cercle, 3 bandes, brique, 2 sliders, rouleau), payé une seule fois.', "Avec ce kit, t'as tout le matériel d'un cours de Pilates chez toi, pour le prix de deux séances."],
    ['2', 'Avec le travail et la maison, elle ne trouve jamais de créneau pour aller au cours.', 'Libre.',
      'Le kit reste chez elle, prêt à servir, et se range dans un placard.', 'Avec ce kit chez toi, tu fais ton Pilates quand tu veux, même à 22 h en pyjama.'],
    ['3', 'Ses accessoires de sport sont dépareillés, de toutes les couleurs, et traînent dans le salon.', 'Fière.',
      'Les 8 accessoires sont assortis, dans une seule couleur chocolat qui va avec la déco.', 'Ce kit est tout assorti, couleur chocolat : pour une fois, tes accessoires de sport vont avec ton salon.'],
    ['4', "Elle n'ose pas aller en studio, elle a peur d'être regardée et de mal faire.", 'En confiance.',
      'La brique et le ballon aident à bien se placer pour apprendre les bases, chez elle, à son rythme.', 'Avec ce kit, tu apprends les bases chez toi, tranquille, personne ne te regarde.']];
  B.forEach(([titre, ...rep], i) => {
    s = pres.addSlide({ masterName: 'CONTENU' });
    s.addText(`BÉNÉFICE ${titre}`, { placeholder: 'title' });
    rep.forEach((r, j) => {
      const y = 1.15 + j * 0.98, last = j === 3;
      if (last) s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: y - 0.08, w: 8.8, h: 0.92, fill: { color: '85CED1' }, line: { type: 'none' }, objectName: 'bloc étape 4' });
      else s.addShape(pres.shapes.LINE, { x: 0.6, y: y - 0.08, w: 8.8, h: 0, line: { color: 'D9D4CF', width: 0.75 }, objectName: 'ligne ' + (j + 1) });
      s.addText([{ text: Q[j][0], options: { bold: true, fontSize: 10.5, breakLine: true } }, { text: '(' + Q[j][1] + ')', options: { fontSize: 9, color: '4C4540' } }],
        { x: last ? 0.8 : 0.6, y, w: 3.6, h: 0.76, color: C.text1, margin: 0, valign: 'top', isTextBox: true });
      s.addText(last ? '« ' + r + ' »' : r, { x: 4.6, y, w: last ? 4.6 : 4.8, h: 0.76, fontSize: last ? 16 : (j === 1 ? 18 : 13), bold: last || j === 1, color: C.text1, margin: 0, valign: 'top', isTextBox: true });
    });
  });
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log('ok');
})();
