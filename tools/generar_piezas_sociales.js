// Genera las piezas del Social Media Pack (prototipos) desde plantillas HTML editables.
// Uso: python3 tests/servidor_local.py . 8080  y después  node tools/generar_piezas_sociales.js http://127.0.0.1:8080
// Escribe entregables/social/fuente/*.html (editables) y entregables/social/*.png.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const BASE = process.argv[2] || 'http://127.0.0.1:8080';
const ROOT = path.join(__dirname, '..'), OUT = path.join(ROOT, 'entregables/social'), SRC = path.join(OUT, 'fuente');

const css = `
@import url(/assets/fonts/fuentes.css);
*{box-sizing:border-box;margin:0;padding:0}
body{width:W;height:H;background:#06182a;color:#f4e3d1;font-family:Archivo,system-ui,sans-serif;overflow:hidden;position:relative}
.bg{position:absolute;inset:0;background:radial-gradient(1200px 900px at 85% 0%,rgba(76,199,218,.18),transparent 60%),radial-gradient(900px 700px at 0% 100%,rgba(224,183,135,.10),transparent 60%)}
.wrap{position:absolute;inset:88px 84px 150px 84px;display:flex;flex-direction:column;justify-content:center;gap:40px}
.top{position:absolute;top:0;left:0;right:0}
.top{display:flex;justify-content:space-between;align-items:center;font-family:'IBM Plex Mono',monospace;font-size:26px;letter-spacing:.14em;text-transform:uppercase;color:#4cc7da}
.top b{color:#cdb9a4;font-weight:400}
h1{font-size:118px;line-height:.92;font-weight:850;font-stretch:72%;letter-spacing:-.01em}
h2{font-size:84px;line-height:.95;font-weight:800;font-stretch:75%}
p{font-size:40px;line-height:1.3;color:#cdb9a4}
p strong,h1 em,h2 em{color:#f4e3d1;font-style:normal}
h1 em,h2 em{color:#4cc7da}
.big{font-family:'IBM Plex Mono',monospace;font-size:230px;font-weight:500;line-height:1;color:#4cc7da}
.foot{position:absolute;left:84px;right:84px;bottom:64px;display:flex;justify-content:space-between;align-items:center;font-size:26px;color:#8ea2b4}
.logo{font-weight:850;font-stretch:75%;font-size:44px;color:#f4e3d1}.logo span{color:#4cc7da}
.cta{display:inline-block;background:#f4e3d1;color:#06182a;font-weight:800;font-size:40px;padding:26px 44px;border-radius:999px;align-self:flex-start}
.list{display:flex;flex-direction:column;gap:22px}
.list div{display:flex;gap:26px;align-items:baseline;font-size:44px;line-height:1.2}
.list i{font-style:normal;font-family:'IBM Plex Mono',monospace;color:#e0b787;font-size:34px;min-width:60px}
.card{border:2px solid rgba(244,227,209,.22);border-radius:28px;padding:34px 38px;background:rgba(12,35,56,.7)}
.bars{display:flex;flex-direction:column;gap:26px}
.bar{display:grid;grid-template-columns:300px 1fr;gap:20px;align-items:center;font-size:34px}
.bar .t{height:46px;border-radius:10px}
.up{background:#4cc7da}.down{background:#f08a6c}
.note{font-size:28px;color:#8ea2b4;line-height:1.35}
.poll{display:flex;flex-direction:column;gap:20px}
.poll div{background:rgba(244,227,209,.08);border:2px solid rgba(244,227,209,.25);border-radius:22px;padding:28px 34px;font-size:42px;font-weight:700}
.frame{position:absolute;top:28px;right:34px;font-family:'IBM Plex Mono',monospace;font-size:24px;color:#06182a;background:#e0b787;padding:8px 16px;border-radius:8px}
.sub{position:absolute;left:84px;right:84px;bottom:260px;background:rgba(6,24,42,.85);border-radius:18px;padding:24px 30px;font-size:40px;font-weight:700;line-height:1.25;text-align:center}
`;
const foot = (n, t) => `<div class="foot"><span class="logo">Capital<span>Zero</span></span><span>${t || 'Formación, no asesoramiento'}${n ? ' · ' + n : ''}</span></div>`;
const S = (W, H) => css.replace('W', W + 'px').replace('H', H + 'px');
const feed = [1080, 1350], story = [1080, 1920];
const P = [];
const add = (id, size, body) => P.push({ id, size, body });

// P01 · Carrusel «Antes de invertir tu primer euro» (Descubrimiento · Lucía · interacción: guardar)
add('p01_s1', feed, `<div class="wrap"><div class="top">Primeros pasos <b>1/4</b></div><h1>Antes de invertir tu <em>primer euro</em>, responde a esto.</h1><p>Cuatro preguntas que nadie te hace en TikTok.</p></div>${foot()}`);
add('p01_s2', feed, `<div class="wrap"><div class="top">Pregunta 1 y 2 <b>2/4</b></div><div class="list"><div><i>01</i><span>¿Tienes un colchón para imprevistos <strong>antes</strong> de invertir?</span></div><div><i>02</i><span>¿Cuándo vas a necesitar ese dinero? Si es en menos de un año, no es para la bolsa.</span></div></div></div>${foot()}`);
add('p01_s3', feed, `<div class="wrap"><div class="top">Pregunta 3 y 4 <b>3/4</b></div><div class="list"><div><i>03</i><span>¿Cuánto podrías ver caer tu cartera sin vender en pánico? Esa cifra es tu <strong>peor caída</strong>.</span></div><div><i>04</i><span>¿Sabes explicar en una frase en qué inviertes y por qué?</span></div></div></div>${foot()}`);
add('p01_s4', feed, `<div class="wrap"><div class="top">Practica gratis <b>4/4</b></div><h2>Si dudas en alguna, <em>practica antes</em> con dinero virtual.</h2><p>Lección gratis de 10 minutos: «La peor caída». Sin registro.</p><span class="cta">Enlace en la bio →</span><p class="note">Guarda este carrusel para tu primer día.</p></div>${foot()}`);

// P02 · Carrusel «Cómo detectar a un finfluencer» (Descubrimiento · Daniel · interacción: compartir)
add('p02_s1', feed, `<div class="wrap"><div class="top">Mentalidad <b>1/5</b></div><h1>5 señales de que un <em>finfluencer</em> no te conviene.</h1><p>Con datos de la CNMV.</p></div>${foot()}`);
add('p02_s2', feed, `<div class="wrap"><div class="top">El dato <b>2/5</b></div><div class="big">≈10 %</div><p>de unos <strong>100 perfiles de finfluencers</strong> revisados por la CNMV incumplía las normas sobre recomendaciones o podía estar asesorando sin autorización.</p><p class="note">Fuente: CNMV, nota de prensa del 9 de abril de 2026.</p></div>${foot()}`);
add('p02_s3', feed, `<div class="wrap"><div class="top">Señales 1–3 <b>3/5</b></div><div class="list"><div><i>01</i><span>Promete rentabilidades o «dinero fácil».</span></div><div><i>02</i><span>Te dice qué comprar <strong>a ti</strong>, sin conocerte.</span></div><div><i>03</i><span>Habla de ganancias, nunca de la peor caída.</span></div></div></div>${foot()}`);
add('p02_s4', feed, `<div class="wrap"><div class="top">Señales 4–5 <b>4/5</b></div><div class="list"><div><i>04</i><span>Mete prisa: «solo hoy», «última oportunidad».</span></div><div><i>05</i><span>No dice si cobra por lo que recomienda. Comprueba en la CNMV quién está autorizado a asesorar.</span></div></div></div>${foot()}`);
add('p02_s5', feed, `<div class="wrap"><div class="top">Nuestra postura <b>5/5</b></div><h2>Nosotros no te diremos qué comprar. <em>Te enseñamos a decidir.</em></h2><p>Guía de la CNMV «Del like a la inversión» y nuestro blog: enlace en la bio.</p><p class="note">Comparte esto con quien sigue a un gurú de la bolsa.</p></div>${foot()}`);

// P03 · Story con encuesta (Descubrimiento · Lucía · interacción: votar)
add('p03_story', story, `<div class="wrap" style="inset:180px 84px 220px 84px;gap:44px"><div class="top">Encuesta</div><h1 style="font-size:130px">¿Qué te frena a <em>empezar a invertir</em>?</h1><div class="poll"><div>😬 Miedo a perder lo ahorrado</div><div>🤷 No sé por dónde empezar</div><div>🧐 No sé de quién fiarme</div><div>⏳ No tengo tiempo</div></div><p class="note">Prototipo: en Instagram se publica con el sticker de encuesta (máx. 4 opciones).</p></div>${foot('', 'Proyecto académico')}`);

// P04 · Carrusel «Tres carteras, tres caídas» (Consideración · Daniel · tráfico a /simulador/)
const bar = (n, v, c) => `<div class="bar"><span>${n}</span><div class="t ${c}" style="width:${Math.abs(v) * 25}px"></div></div>`;
add('p04_s1', feed, `<div class="wrap"><div class="top">Construir cartera <b>1/4</b></div><h1>Más rentabilidad viene con <em>caídas más hondas</em>.</h1><p>Tres carteras de ejemplo en nuestro simulador. Datos simulados a 24 meses.</p></div>${foot('Datos simulados')}`);
add('p04_s2', feed, `<div class="wrap"><div class="top">Rentabilidad simulada <b>2/4</b></div><div class="bars">${bar('Prudente 30/70', 8.9, 'up')}${bar('Equilibrada 60/40', 9.5, 'up')}${bar('Atrevida 95/5', 18.2, 'up')}${bar('S&amp;P 500 sim.', 12.8, 'up')}</div><p>+8,9 % · +9,5 % · +18,2 % · +12,8 %</p></div>${foot('Datos simulados')}`);
add('p04_s3', feed, `<div class="wrap"><div class="top">Peor caída simulada <b>3/4</b></div><div class="bars">${bar('Prudente 30/70', -4.4, 'down')}${bar('Equilibrada 60/40', -8.0, 'down')}${bar('Atrevida 95/5', -22.7, 'down')}${bar('S&amp;P 500 sim.', -14.2, 'down')}</div><p>−4,4 % · −8,0 % · −22,7 % · −14,2 %</p></div>${foot('Datos simulados')}`);
add('p04_s4', feed, `<div class="wrap"><div class="top">Pruébalo tú <b>4/4</b></div><h2>¿Aguantarías una caída del <em>22,7 %</em>?</h2><p>Elige una cartera en el simulador y compárala con el S&amp;P 500. Gratis y con dinero virtual.</p><span class="cta">Simulador: enlace en la bio →</span><p class="note">Ejemplo educativo con datos simulados. No son rentabilidades reales ni una recomendación.</p></div>${foot('Datos simulados')}`);

// P05 · Imagen única con dato del Banco de España (Consideración · tráfico al artículo)
add('p05', feed, `<div class="wrap"><div class="top">El dato</div><div class="big">50 %</div><h2 style="font-size:70px">de las personas de 18 a 34 años <em>acierta</em> la pregunta sobre diversificación. La otra mitad, no.</h2><p>Aprende cómo diversificar una cartera en 14 minutos de lectura.</p><span class="cta">Artículo: enlace en la bio →</span><p class="note">Fuente: Banco de España, Encuesta de Competencias Financieras 2021 (publicada en noviembre de 2023).</p></div>${foot()}`);

// P06 · Story de conversión (Conversión · Marta y Daniel · tráfico a /prueba/)
add('p06_story', story, `<div class="wrap" style="inset:180px 84px 220px 84px;gap:44px"><div class="top">30 días gratis</div><h1 style="font-size:124px">Aprende 30 días <em>sin pagar</em> y sin arriesgar un euro.</h1><div class="card"><div class="list"><div><i>1</i><span>Eliges plan: Starter, Pro o Elite.</span></div><div><i>2</i><span>Lecciones de 10 min y simulador.</span></div><div><i>3</i><span>Antes del día 30 te avisamos. Cancelas en un clic.</span></div></div></div><span class="cta">Solicitar prueba ↑</span><p class="note">Prototipo: sticker de enlace a /prueba/ con UTM.</p></div>${foot('', 'Proyecto académico · sin permanencia')}`);

// V01 · Reel/TikTok «La peor caída en 20 segundos» (Descubrimiento · /leccion/)
const v1 = [
 ['0–3 s', 'Gancho', '<h1 style="font-size:140px">Tu cartera cae un <em>30 %</em>.</h1><p>¿Vendes?</p>', 'Tu cartera cae un 30 %. ¿Qué haces?'],
 ['3–10 s', 'Concepto', '<div class="big">−30 %</div><h2>Eso es la <em>peor caída</em> (drawdown).</h2>', 'La peor caída es lo máximo que cae desde su punto más alto.'],
 ['10–17 s', 'Por qué importa', '<h2>Para volver a donde estabas necesitas <em>+43 %</em>.</h2><p>100 € − 30 % = 70 €. De 70 € a 100 € hay un 43 %.</p>', 'Y para recuperarte necesitas subir más de lo que caíste.'],
 ['17–22 s', 'CTA', '<h2>Calcula la tuya en la <em>lección gratis</em> de 10 minutos.</h2><span class="cta">Enlace en la bio</span>', 'Lección gratis, sin registro. Enlace en la bio.'],
];
v1.forEach(([t, k, b, sub], i) => add(`v01_f${i + 1}`, story, `<div class="bg"></div><span class="frame">V1 · ${t} · ${k}</span><div class="wrap" style="inset:200px 84px 420px 84px;gap:40px">${b}</div><div class="sub">${sub}</div>${foot('', 'Vídeo corto · 22 s')}`));

// V02 · Reel/TikTok «Lee un balance en 30 segundos» (Consideración · /blog/balance/)
const v2 = [
 ['0–3 s', 'Gancho', '<h1 style="font-size:130px">Lee el balance de una empresa en <em>30 segundos</em>.</h1>', '¿Sabes leer un balance? En 30 segundos.'],
 ['3–12 s', 'Estructura', '<div class="list"><div><i>A</i><span><strong>Activo</strong>: lo que tiene.</span></div><div><i>P</i><span><strong>Pasivo</strong>: lo que debe.</span></div><div><i>PN</i><span><strong>Patrimonio neto</strong>: lo que es de los accionistas.</span></div></div>', 'Activo es igual a pasivo más patrimonio neto.'],
 ['12–24 s', 'Un ratio', '<h2>Liquidez = activo corriente ÷ pasivo corriente</h2><p>Si es menor que 1, mira con lupa cómo paga a corto plazo.</p>', 'Primer ratio: liquidez. Menos de 1, revisa el corto plazo.'],
 ['24–30 s', 'CTA', '<h2>Ejemplo resuelto y <em>4 ratios</em> en el blog.</h2><span class="cta">Enlace en la bio</span>', 'El ejemplo completo, en el blog. Enlace en la bio.'],
];
v2.forEach(([t, k, b, sub], i) => add(`v02_f${i + 1}`, story, `<div class="bg"></div><span class="frame">V2 · ${t} · ${k}</span><div class="wrap" style="inset:200px 84px 420px 84px;gap:40px">${b}</div><div class="sub">${sub}</div>${foot('', 'Vídeo corto · 30 s')}`));

(async () => {
  const b = await chromium.launch(); const pg = await b.newPage();
  for (const p of P) {
    const [W, H] = p.size;
    const html = `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>${p.id}</title><style>${S(W, H)}</style></head><body>${p.body.startsWith('<div class="bg">') ? '' : '<div class="bg"></div>'}${p.body}</body></html>`;
    fs.writeFileSync(path.join(SRC, p.id + '.html'), html);
    await pg.setViewportSize({ width: W, height: H });
    await pg.goto(`${BASE}/entregables/social/fuente/${p.id}.html`); await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(OUT, p.id + '.png') }); console.log(p.id);
  }
  await b.close();
})();
