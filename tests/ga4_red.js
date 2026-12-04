// Prueba técnica de etiquetado GA4 a nivel de red (no sustituye a Tiempo real/DebugView).
// Para cada página y estado de consentimiento cuenta los hits enviados a /g/collect y sus eventos.
// Uso: node ga4_red.js <base_url> <salida.json> [rutas separadas por coma]
const { chromium, devices } = require('playwright');
const fs = require('fs');
const BASE = process.argv[2];
const OUT = process.argv[3];
const routes = (process.argv[4] || '/,/blog/,/blog/diversificacion/,/planes/,/prueba/,/quienes-somos/').split(',');
const QA = 'utm_source=prueba_tecnica&utm_medium=qa&utm_campaign=' + (process.env.QA_CAMPAIGN || 'qa_ga4_20261202');
function parseHit(url, body) {
  const u = new URL(url); const base = Object.fromEntries(u.searchParams);
  const lines = (body || '').split('\n').filter(Boolean);
  const evs = lines.length ? lines.map(l => ({ ...base, ...Object.fromEntries(new URLSearchParams(l)) })) : [base];
  return evs.map(e => ({ tid: e.tid, en: e.en, gcs: e.gcs, dl: e.dl && e.dl.replace(/\?.*/, '?…'), cs: e.cs, cm: e.cm, cn: e.cn, sid: e.sid, _fv: e._fv, _ss: e._ss,
    params: Object.keys(e).filter(k => /^e[pn]\./.test(k)).reduce((o, k) => (o[k] = e[k], o), {}) }));
}
(async () => {
  const browser = await chromium.launch();
  const results = [];
  for (const scenario of ['sin_eleccion', 'rechazar', 'aceptar']) {
    for (const r of routes) {
      const ctx = await browser.newContext({ ...devices['Desktop Chrome'], locale: 'es-ES' });
      const page = await ctx.newPage();
      let hits = [];
      page.on('request', req => { if (/google-analytics\.com\/g\/collect/.test(req.url())) hits.push(...parseHit(req.url(), req.postData())); });
      const t = new Date().toISOString();
      const resp = await page.goto(BASE + r + '?' + QA, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => null);
      await page.waitForTimeout(7000);
      const firstLoad = hits.slice();
      let afterChoice = [], reload = [];
      if (scenario !== 'sin_eleccion') {
        const sel = scenario === 'aceptar' ? '#cz-cookies .yes' : '#cz-cookies .no';
        const has = await page.$(sel);
        if (has) { hits = []; await page.click(sel); await page.waitForTimeout(7000); afterChoice = hits.slice(); }
        hits = []; await page.reload({ waitUntil: 'networkidle' }); await page.waitForTimeout(7000); reload = hits.slice();
      }
      const ls = await page.evaluate(() => { try { return localStorage.getItem('cz_consent'); } catch (e) { return 'err'; } });
      const cookies = (await ctx.cookies()).filter(c => /^_ga/.test(c.name)).map(c => c.name);
      const pv = a => a.filter(h => h.en === 'page_view').length;
      results.push({ hora_utc: t, pagina: r, estado_http: resp ? resp.status() : 'error', consentimiento: scenario, cz_consent: ls, cookies_ga: cookies,
        carga1: { hits: firstLoad.length, page_view: pv(firstLoad), eventos: firstLoad.map(h => h.en), gcs: [...new Set(firstLoad.map(h => h.gcs))] },
        tras_eleccion: { eventos: afterChoice.map(h => h.en), gcs: [...new Set(afterChoice.map(h => h.gcs))] },
        recarga: { page_view: pv(reload), eventos: reload.map(h => h.en), gcs: [...new Set(reload.map(h => h.gcs))] },
        muestra: firstLoad.concat(afterChoice, reload).slice(0, 3) });
      await ctx.close();
    }
  }
  fs.writeFileSync(OUT, JSON.stringify(results, null, 2));
  for (const x of results) console.log(`${x.hora_utc} ${x.consentimiento.padEnd(12)} ${x.pagina.padEnd(24)} HTTP ${x.estado_http} | carga1 pv=${x.carga1.page_view} ev=${x.carga1.eventos.join('+')} gcs=${x.carga1.gcs} | elección ev=${x.tras_eleccion.eventos.join('+')} | recarga pv=${x.recarga.page_view} ev=${x.recarga.eventos.join('+')} gcs=${x.recarga.gcs} | ls=${x.cz_consent} ck=${x.cookies_ga}`);
  await browser.close();
})();
