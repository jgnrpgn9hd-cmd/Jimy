// node rendu.js [filtre] : rend les visuels de liste_100.json en JPG / MP4
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const L = JSON.parse(fs.readFileSync(__dirname + '/liste_100.json'));
const f = process.argv[2] || '';
(async () => {
  const b = await chromium.launch();
  fs.mkdirSync(__dirname + '/rendu100', { recursive: true });
  for (const [nom, w, h, dur] of L) {
    if (f && !nom.includes(f)) continue;
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.goto('file://' + __dirname + '/html/' + nom + '.html');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForLoadState('networkidle');
    if (!dur) {
      await p.screenshot({ path: __dirname + '/rendu100/' + nom + '.jpg', type: 'jpeg', quality: 93 });
    } else {
      const tmp = '/tmp/claude-0/s/659670272614/scratchpad/fr_' + nom; fs.rmSync(tmp, { recursive: true, force: true }); fs.mkdirSync(tmp);
      await p.evaluate(() => document.getAnimations().forEach(a => a.pause()));
      const n = Math.round(dur * 30);
      for (let i = 0; i < n; i++) {
        const t = i / 30;
        await p.evaluate(t => { document.getAnimations().forEach(a => a.currentTime = t * 1000); if (window.T) T(t); }, t);
        await p.screenshot({ path: `${tmp}/${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 92 });
      }
      execSync(`ffmpeg -y -loglevel error -framerate 30 -i ${tmp}/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart ${__dirname}/rendu100/${nom}.mp4`);
      fs.copyFileSync(`${tmp}/${String(Math.round(n*0.6)).padStart(4, '0')}.jpg`, `${__dirname}/rendu100/${nom}_couverture.jpg`);
      fs.rmSync(tmp, { recursive: true, force: true });
    }
    await p.close(); console.log('ok', nom);
  }
  await b.close();
})();
