// Exporta entregables/portfolio/portfolio_capitalzero.html a PDF (A4) y comprueba que ninguna página desborda.
// Uso: python3 tests/servidor_local.py . 8080  y  node tools/generar_portfolio_pdf.js http://127.0.0.1:8080
const { chromium } = require('playwright'); const path = require('path');
const BASE = process.argv[2] || 'http://127.0.0.1:8080';
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(BASE + '/entregables/portfolio/portfolio_capitalzero.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const over = await p.$$eval('.page', ps => ps.map((el, i) => {
    const r = el.getBoundingClientRect(); let max = 0;
    el.querySelectorAll('*').forEach(c => { if (c.closest('.foot')) return; const b = c.getBoundingClientRect(); if (b.height) max = Math.max(max, b.bottom - r.top); });
    const foot = el.querySelector('.foot'); const lim = foot ? foot.getBoundingClientRect().top - r.top : r.height;
    return { page: i + 1, contenido: Math.round(max), limite: Math.round(lim) };
  }));
  over.forEach(o => console.log((o.contenido > o.limite ? 'DESBORDA ' : 'ok       ') + JSON.stringify(o)));
  await p.pdf({ path: path.join(__dirname, '../entregables/portfolio/portfolio_capitalzero.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  console.log('páginas .page:', over.length); await b.close();
})();
