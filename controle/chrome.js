// Partie Chrome (Playwright) de controle/ecran.py.
//   node chrome.js releve   pages.json L H releve.js sortie.json            place de chaque bloc, pour la comparaison avec Safari
//   node chrome.js controle pages.json L H dans-la-page.js sortie.json ETAT le même contrôle que dans Safari
const { chromium } = require('playwright');
const fs = require('fs');
const [, , mode, liste, W, H, script, sortie, etat] = process.argv;
(async () => {
  const code = fs.readFileSync(script, 'utf8');
  const nav = await chromium.launch();
  const tel = +W < 900;
  const ctx = await nav.newContext({
    viewport: { width: +W, height: +H }, deviceScaleFactor: 1, isMobile: tel, hasTouch: tel,
    ...(tel ? { userAgent: 'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36' } : {}),
  });
  const out = {};
  for (const [nom, url, ancre] of JSON.parse(fs.readFileSync(liste, 'utf8'))) {
    const p = await ctx.newPage();
    try {
      await p.goto(url + (ancre || ''), { waitUntil: 'load' });
      await p.waitForTimeout(1200);
      if (mode === 'releve') {
        out[nom] = JSON.parse(await p.evaluate(code));
      } else {
        await p.evaluate(e => { window.__lfEtat = e; }, etat || 'defaut');
        await p.evaluate(code + ";''");
        await p.waitForFunction(() => window.__lf, null, { timeout: 180000 });
        out[nom] = JSON.parse(await p.evaluate(() => window.__lf));
      }
    } catch (e) {
      out[nom] = { erreur: String(e).slice(0, 300) };
    }
    await p.close();
  }
  fs.writeFileSync(sortie, JSON.stringify(out));
  await nav.close();
})();
