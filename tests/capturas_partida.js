// Capturas de partida de la web publicada (antes de cualquier cambio).
// Uso: node capturas_partida.js <base_url> <carpeta_salida>
const { chromium, devices } = require('playwright');
const fs = require('fs');
const BASE = process.argv[2] || 'https://capital-zero.netlify.app';
const OUT = process.argv[3] || 'capturas';
const QA = 'utm_source=prueba_tecnica&utm_medium=qa&utm_campaign=qa_capturas_20261202';
const routes = ['/', '/quienes-somos/', '/blog/', '/planes/', '/blog/balance/', '/blog/diversificacion/', '/blog/buffett/', '/leccion/'];
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const log = [];
  for (const [label, opts] of [['escritorio', { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 }], ['movil', { ...devices['iPhone 13'] }]]) {
    const ctx = await browser.newContext({ ...opts, locale: 'es-ES' });
    // Bloquea los hits de Analytics en las capturas para no ensuciar la propiedad
    await ctx.route(/google-analytics\.com\/g\/collect/, r => r.abort());
    for (const r of routes) {
      const page = await ctx.newPage();
      const resp = await page.goto(BASE + r + '?' + QA, { waitUntil: 'networkidle', timeout: 60000 }).catch(e => null);
      await page.waitForTimeout(1500);
      const name = (r === '/' ? 'home' : r.replace(/^\/|\/$/g, '').replace(/\//g, '_')) + '_' + label;
      await page.screenshot({ path: `${OUT}/${name}.png` });
      log.push({ route: r, device: label, status: resp ? resp.status() : 'error', title: await page.title(), when: new Date().toISOString() });
      await page.close();
    }
    await ctx.close();
  }
  fs.writeFileSync(`${OUT}/registro_capturas.json`, JSON.stringify(log, null, 2));
  console.log(log.map(l => `${l.when} ${l.device} ${l.route} ${l.status} ${l.title}`).join('\n'));
  await browser.close();
})();
