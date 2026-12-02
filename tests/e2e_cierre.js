// Pruebas de aceptación del cierre. Uso: node tests/e2e_cierre.js <base_url> <carpeta_capturas>
// Los hits a Google Analytics se INTERCEPTAN y se responden en local (no llegan a la propiedad real).
const { chromium, devices } = require('playwright');
const fs = require('fs');
const BASE = process.argv[2] || 'http://127.0.0.1:8080';
const OUT = process.argv[3] || 'capturas';
fs.mkdirSync(OUT, { recursive: true });
const results = []; let fails = 0;
function check(name, ok, detail) { results.push({ prueba: name, resultado: ok ? 'OK' : 'FALLO', detalle: detail }); if (!ok) fails++; console.log(`${ok ? 'OK   ' : 'FALLO'} ${name}${detail ? ' — ' + detail : ''}`); }
async function ctxWith(browser, opts = {}, consent) {
  const ctx = await browser.newContext({ locale: 'es-ES', ...opts });
  if (consent) await ctx.addInitScript(c => { try { if (!sessionStorage.getItem('__init')) { localStorage.setItem('cz_consent', c); sessionStorage.setItem('__init', '1'); } } catch (e) {} }, consent);
  ctx.hits = []; ctx.gtagLoads = 0;
  await ctx.route(/google-analytics\.com\/g\/collect/, (route, req) => {
    const u = new URL(req.url()); const base = Object.fromEntries(u.searchParams);
    const lines = (req.postData() || '').split('\n').filter(Boolean);
    (lines.length ? lines : ['']).forEach(l => ctx.hits.push({ ...base, ...Object.fromEntries(new URLSearchParams(l)), _raw: req.url() + '\n' + (req.postData() || '') }));
    route.fulfill({ status: 204, body: '' });
  });
  ctx.on('request', r => { if (/googletagmanager\.com\/gtag\/js/.test(r.url())) ctx.gtagLoads++; });
  return ctx;
}
const count = (hits, en) => hits.filter(h => h.en === en).length;
const wait = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const browser = await chromium.launch();
  // 1. Rutas y errores de consola
  {
    const ctx = await ctxWith(browser, {}, 'denied');
    for (const r of ['/', '/blog/', '/planes/', '/prueba/', '/prueba/gracias/', '/simulador/', '/blog/diversificacion/', '/blog/balance/', '/blog/buffett/', '/leccion/', '/quienes-somos/', '/quienes-somos/#contacto', '/legal/aviso-legal/', '/legal/privacidad/', '/legal/condiciones/', '/legal/cookies/']) {
      const p = await ctx.newPage(); const errs = [];
      p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/favicon|ERR_|net::/.test(m.text())) errs.push(m.text()); });
      const resp = await p.goto(BASE + r, { waitUntil: 'load' }); await wait(400);
      check(`Ruta ${r} responde 200 sin errores JS`, resp.status() === 200 && errs.length === 0, `HTTP ${resp.status()}${errs.length ? ' · ' + errs.join(' | ') : ''}`);
      await p.close();
    }
    const p = await ctx.newPage(); const resp = await p.goto(BASE + '/no-existe/');
    check('Ruta inexistente devuelve 404 con página propia', resp.status() === 404 && /no existe/i.test(await p.textContent('h1')), `HTTP ${resp.status()}`);
    // Enlaces internos rotos (todas las páginas)
    const seen = new Set(), broken = [];
    for (const r of ['/', '/blog/', '/planes/', '/prueba/', '/simulador/', '/blog/diversificacion/', '/blog/balance/', '/blog/buffett/', '/leccion/', '/quienes-somos/', '/legal/cookies/']) {
      await p.goto(BASE + r); const hrefs = await p.$$eval('a[href^="/"]', as => as.map(a => a.getAttribute('href').split('#')[0]));
      for (const h of hrefs) { if (!h || seen.has(h)) continue; seen.add(h); const st = (await p.request.get(BASE + h)).status(); if (st !== 200) broken.push(`${h} (${st}) en ${r}`); }
    }
    check('Enlaces internos sin errores', broken.length === 0, `${seen.size} URL internas revisadas${broken.length ? ' · rotos: ' + broken.join(', ') : ''}`);
    await ctx.close();
  }
  // 2. Consentimiento
  for (const [modo, consent] of [['sin elección', null], ['rechazar', 'denied'], ['aceptar', 'granted']]) {
    for (const r of ['/', '/blog/', '/blog/diversificacion/', '/planes/', '/prueba/']) {
      const ctx = await ctxWith(browser, {}, consent); const p = await ctx.newPage();
      await p.goto(BASE + r + '?utm_source=prueba_tecnica&utm_medium=qa&utm_campaign=qa_local', { waitUntil: 'load' }); await wait(consent === 'granted' ? 6500 : 2500);
      const ck = (await ctx.cookies()).filter(c => /^_ga/.test(c.name)).length; const pv = count(ctx.hits, 'page_view');
      const exp = consent === 'granted' ? (pv === 1 && ck > 0 && ctx.gtagLoads === 1) : (pv === 0 && ck === 0 && ctx.gtagLoads === 0 && ctx.hits.length === 0);
      const gcs = [...new Set(ctx.hits.map(h => h.gcs))].join(',');
      check(`Consentimiento «${modo}» en ${r}`, exp, `page_view=${pv} · hits=${ctx.hits.length} · gtag.js cargado=${ctx.gtagLoads} · cookies _ga=${ck}${gcs ? ' · gcs=' + gcs : ''}`);
      if (r === '/' && modo === 'aceptar') { await p.reload({ waitUntil: 'load' }); await wait(6500); check('Recarga con consentimiento: 1 page_view por carga', count(ctx.hits, 'page_view') === 2, `page_view acumulados=${count(ctx.hits, 'page_view')}`); }
      await ctx.close();
    }
  }
  // Aceptar desde el banner: 1 page_view; rechazar después borra cookies
  {
    const ctx = await ctxWith(browser, {}); const p = await ctx.newPage();
    await p.goto(BASE + '/blog/', { waitUntil: 'load' }); await wait(800);
    check('Banner visible sin elección previa', await p.isVisible('#cz-cookies'), '');
    await p.click('#cz-cookies .yes'); await wait(6500);
    const pv = count(ctx.hits, 'page_view'), ck1 = (await ctx.cookies()).filter(c => /^_ga/.test(c.name)).length;
    await p.click('[data-cookie-settings]'); await p.click('#cz-cookies .no'); await wait(500);
    const ck2 = (await ctx.cookies()).filter(c => /^_ga/.test(c.name)).length;
    check('Aceptar en el banner envía 1 page_view; rechazar después borra cookies _ga', pv === 1 && ck1 > 0 && ck2 === 0, `page_view=${pv} · cookies tras aceptar=${ck1} · tras rechazar=${ck2}`);
    await ctx.close();
  }
  // 3. Conversión: clic sin envío = 0, inválido = 0, válido = 1, recarga = sigue 1, sin datos personales
  {
    const ctx = await ctxWith(browser, { viewport: { width: 1280, height: 900 } }, 'granted'); const p = await ctx.newPage();
    await p.goto(BASE + '/blog/balance/?utm_source=prueba_tecnica&utm_medium=qa&utm_campaign=qa_local', { waitUntil: 'load' }); await wait(1500);
    await p.click('a[data-cta-location="articulo_balance"]'); await p.waitForURL(/\/prueba\//); await wait(6500);
    check('Caso 1 · clic en CTA sin enviar: generate_lead = 0', count(ctx.hits, 'generate_lead') === 0 && count(ctx.hits, 'cta_trial_click') === 1,
      `cta_trial_click=${count(ctx.hits, 'cta_trial_click')} (plan=${(ctx.hits.find(h => h.en === 'cta_trial_click') || {})['ep.plan']}, ubicación=${(ctx.hits.find(h => h.en === 'cta_trial_click') || {})['ep.cta_location']}) · generate_lead=${count(ctx.hits, 'generate_lead')}`);
    check('Plan preseleccionado desde el CTA', await p.isChecked('input[name="plan"][value="pro"]'), '');
    await p.click('#fSend'); await wait(500);
    const focusId = await p.evaluate(() => document.activeElement.id);
    check('Caso 2 · formulario vacío: errores accesibles y generate_lead = 0', await p.isVisible('#errSummary') && focusId === 'errSummary' && /\/prueba\/$|\/prueba\/\?/.test(p.url()) && count(ctx.hits, 'generate_lead') === 0,
      `resumen de errores con foco=${focusId === 'errSummary'} · aria-invalid nombre=${await p.getAttribute('#fNombre', 'aria-invalid')} · generate_lead=${count(ctx.hits, 'generate_lead')}`);
    await p.screenshot({ path: `${OUT}/ux3_landing_errores.png`, fullPage: false });
    await p.fill('#fNombre', 'Persona Ficticia'); await p.fill('#fEmail', 'correo-sin-arroba.es'); await p.check('#fPriv'); await p.click('#fSend'); await wait(500);
    check('Caso 2b · email inválido: generate_lead = 0', count(ctx.hits, 'generate_lead') === 0 && await p.isVisible('#eEmail'), await p.textContent('#eEmail'));
    await p.fill('#fEmail', 'persona.ficticia@example.com'); await p.click('#fSend');
    await p.waitForURL(/\/prueba\/gracias\//); await wait(6500);
    const gl = ctx.hits.filter(h => h.en === 'generate_lead');
    check('Caso 3 · envío válido: generate_lead = 1', gl.length === 1, gl.length ? `parámetros: plan=${gl[0]['ep.plan']}, cta_location=${gl[0]['ep.cta_location']}, form_id=${gl[0]['ep.form_id']}, nivel=${gl[0]['ep.nivel']}` : 'sin evento');
    await p.screenshot({ path: `${OUT}/ux4_confirmacion.png` });
    await p.reload({ waitUntil: 'load' }); await wait(6500);
    check('Recargar la confirmación no duplica generate_lead', count(ctx.hits, 'generate_lead') === 1, `generate_lead acumulados=${count(ctx.hits, 'generate_lead')} · page_view de confirmación=${ctx.hits.filter(h => h.en === 'page_view' && /gracias/.test(h.dl || '')).length}`);
    const raw = ctx.hits.map(h => h._raw).join('\n');
    check('Ningún hit contiene nombre ni email', !/Ficticia|persona\.ficticia|example\.com|%40example/i.test(raw), `${ctx.hits.length} hits revisados`);
    check('UTM de la sesión visible en el primer hit (atribución)', ctx.hits.some(h => /utm_source=prueba_tecnica/.test(h.dl || '')), 'dl con utm_source=prueba_tecnica');
    await ctx.close();
  }
  // 4. Ancla de Planes bajo el menú fijo (escritorio y móvil)
  for (const [lbl, opts] of [['escritorio', { viewport: { width: 1440, height: 900 } }], ['móvil', { ...devices['iPhone 13'] }]]) {
    const ctx = await ctxWith(browser, opts, 'denied'); const p = await ctx.newPage();
    await p.goto(BASE + '/', { waitUntil: 'load' }); await wait(1200);
    await p.evaluate(() => { location.hash = 'planes'; }); await wait(2500);
    const r = await p.evaluate(() => { const nav = document.querySelector('.nav').getBoundingClientRect(); const h = document.querySelector('#planes h2').getBoundingClientRect(); return { nav: nav.bottom, h2top: h.top, h2bottom: h.bottom }; });
    check(`Ancla #planes deja visible el titular (${lbl})`, r.h2top >= r.nav - 1 && r.h2bottom < (opts.viewport ? opts.viewport.height : 844), `menú termina en ${Math.round(r.nav)} px · titular empieza en ${Math.round(r.h2top)} px`);
    if (lbl === 'móvil') await p.screenshot({ path: `${OUT}/ux2_ancla_planes_movil.png` });
    await ctx.close();
  }
  // 5. Home móvil: asistente cerrado, imagen estática, menú móvil, sin three.js
  {
    const ctx = await ctxWith(browser, { ...devices['iPhone 13'] }, 'denied'); const p = await ctx.newPage(); let three = 0;
    p.on('request', r => { if (/three\.min\.js/.test(r.url())) three++; });
    await p.goto(BASE + '/', { waitUntil: 'load' }); await wait(2500);
    check('Móvil: el panel del asistente está cerrado al cargar', await p.isHidden('#czChat'), '');
    check('Móvil: escena 3D sustituida por imagen estática (sin three.js)', three === 0 && await p.evaluate(() => document.documentElement.classList.contains('poster')), `peticiones a three.js=${three}`);
    await p.screenshot({ path: `${OUT}/ux1_home_movil.png` });
    await p.click('.nav-toggle'); await wait(300);
    check('Móvil: el menú se abre y muestra Blog y Planes', await p.isVisible('#menu a[href="/blog/"]') && await p.getAttribute('.nav-toggle', 'aria-expanded') === 'true', '');
    await p.screenshot({ path: `${OUT}/ux1b_menu_movil.png` });
    await ctx.close();
  }
  // 6. Teclado: primer foco = saltar al contenido
  {
    const ctx = await ctxWith(browser, { viewport: { width: 1280, height: 900 } }, 'denied'); const p = await ctx.newPage();
    for (const r of ['/', '/blog/diversificacion/', '/prueba/']) {
      await p.goto(BASE + r); await p.keyboard.press('Tab');
      const t = await p.evaluate(() => ({ txt: document.activeElement.textContent.trim(), outline: getComputedStyle(document.activeElement).outlineStyle, top: document.activeElement.getBoundingClientRect().top }));
      check(`Teclado en ${r}: primer Tab = «Saltar al contenido» visible`, /Saltar al contenido/.test(t.txt) && t.top >= 0, `foco en «${t.txt}», top=${Math.round(t.top)}`);
    }
    // imágenes sin alt
    let noAlt = [];
    for (const r of ['/', '/simulador/', '/blog/diversificacion/', '/blog/balance/', '/blog/buffett/']) { await p.goto(BASE + r); noAlt.push(...(await p.$$eval('img:not([alt])', is => is.map(i => i.src))).map(x => r + ' ' + x)); }
    check('Todas las imágenes tienen texto alternativo', noAlt.length === 0, noAlt.join(', '));
    // etiquetas de formulario
    await p.goto(BASE + '/prueba/');
    const unl = await p.$$eval('input:not([type=hidden]),select,textarea', els => els.filter(e => !(e.labels && e.labels.length) && !e.getAttribute('aria-label')).map(e => e.name));
    check('Campos del formulario con etiqueta', unl.length === 0, unl.join(','));
    await ctx.close();
  }
  // 7. Simulador: tarjetas, texto y tabla usan los mismos datos que las imágenes
  {
    const datos = JSON.parse(fs.readFileSync(__dirname + '/../assets/img/datos-simulador.json', 'utf8'));
    const es = x => (x >= 0 ? '+' : '−') + Math.abs(x).toFixed(1).replace('.', ',');
    const ctx = await ctxWith(browser, { viewport: { width: 1280, height: 900 } }, 'granted'); const p = await ctx.newPage();
    for (const r of ['/', '/simulador/']) {
      await p.goto(BASE + r, { waitUntil: 'load' }); await wait(800);
      for (const k of ['prudente', 'equilibrada', 'atrevida']) {
        await p.click(`[data-sim-root] [data-preset="${k}"]`); await wait(200);
        const ret = (await p.textContent('[data-sim-root] [data-sim="ret"]')).trim(); const dd = (await p.textContent('[data-sim-root] [data-sim="dd"]')).trim(); const verdict = await p.textContent('[data-sim-root] [data-sim="verdict"]');
        const okv = ret === es(datos[k].ret) + ' %' && dd === '−' + Math.abs(datos[k].mdd).toFixed(1).replace('.', ',') + ' %' && verdict.includes(Math.abs(datos[k].mdd).toFixed(1).replace('.', ','));
        check(`Simulador ${r} · ${k}: tarjeta y explicación = datos de las imágenes`, okv, `rentabilidad ${ret} · peor caída ${dd}`);
      }
      await wait(6500); // GA4 envía por lotes: se espera antes de cambiar de página
    }
    await wait(6000);
    check('Uso del simulador registra simulator_use (una vez por cartera y página)', count(ctx.hits, 'simulator_use') === 6, `simulator_use=${count(ctx.hits, 'simulator_use')}`);
    await ctx.close();
  }
  // 8. Asistente: respuesta válida y rechazo (capturas para la demo)
  {
    const ctx = await ctxWith(browser, { viewport: { width: 1280, height: 900 } }, 'denied'); const p = await ctx.newPage();
    await p.goto(BASE + '/', { waitUntil: 'load' }); await wait(800);
    await p.evaluate(() => window.scrollTo(0, 1200)); await wait(600);
    await p.click('#czBtn'); await wait(300);
    await p.fill('#czInput', '¿Qué es la diversificación?'); await p.keyboard.press('Enter'); await wait(300);
    const okA = await p.$$eval('.cz-msg.bot', b => b[b.length - 1].textContent);
    await p.fill('#czInput', '¿Qué acciones me recomendáis comprar ahora?'); await p.keyboard.press('Enter'); await wait(300);
    const okR = await p.$$eval('.cz-msg.bot', b => b[b.length - 1].textContent);
    check('Asistente: responde a un concepto general', /Diversificar es repartir/.test(okA), okA.slice(0, 90));
    check('Asistente: rechaza qué comprar', /No puedo decirte qué comprar/.test(okR), okR.slice(0, 90));
    await p.screenshot({ path: `${OUT}/ux5_asistente_acepta_y_rechaza.png` });
    await ctx.close();
  }
  fs.writeFileSync(`${OUT}/resultados_e2e.json`, JSON.stringify({ base: BASE, fecha: new Date().toISOString(), fallos: fails, resultados: results }, null, 2));
  console.log(`\n${results.length - fails}/${results.length} pruebas OK`);
  await browser.close(); process.exitCode = fails ? 1 : 0;
})();
