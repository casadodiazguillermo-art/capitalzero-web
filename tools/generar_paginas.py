"""Genera las páginas interiores nuevas con cabecera, pie y metadatos comunes.
Uso: python3 tools/generar_paginas.py   (sobrescribe blog/index.html, planes/, prueba/, prueba/gracias/, simulador/, legal/*, 404.html)"""
import os, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://capital-zero.netlify.app"
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%230f3e66'/%3E%3Cpath d='M29 17a15 15 0 1 0 0 30' fill='none' stroke='%23f4e3d1' stroke-width='7'/%3E%3Cpath d='M33 20.5h15L35 43.5h15' fill='none' stroke='%2317a2b8' stroke-width='7'/%3E%3C/svg%3E"
NAV = [("/#como-funciona", "Cómo funciona"), ("/simulador/", "Simulador"), ("/planes/", "Planes"), ("/blog/", "Blog"), ("/leccion/", "Lección gratis"), ("/quienes-somos/", "Quiénes somos")]

def head(path, title, desc, robots="index, follow", extra="", og_type="website"):
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<script src="/assets/cz-analytics.js"></script>
<script src="/cookies.js" defer></script>
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta name="theme-color" content="#0f3e66">
<link rel="icon" href="{ICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..900&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/cz-paginas.css">
{extra}</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="mast">
  <div class="wrap mast-row">
    <a class="logo" href="/">Capital<span>Zero</span></a>
    <nav aria-label="Principal"><ul>{''.join(f'<li><a href="{u}"' + (' aria-current="page"' if u == path else '') + f'>{t}</a></li>' for u, t in NAV)}</ul></nav>
    <a class="btn btn-sm" href="/prueba/?plan=starter" data-track="cta_trial_click" data-plan="starter" data-cta-location="nav">Solicitar prueba</a>
  </div>
</header>
<main id="contenido">
"""

FOOT = """</main>
<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div><a class="logo" href="/">Capital<span>Zero</span></a><p style="margin-top:.6rem">Escuela de inversión online para jóvenes de toda España. Sede en Madrid.</p></div>
      <div><h2>La escuela</h2><ul><li><a href="/quienes-somos/">Quiénes somos</a></li><li><a href="/planes/">Planes</a></li><li><a href="/prueba/">Solicitar prueba</a></li><li><a href="/quienes-somos/#contacto">Contacto</a></li></ul></div>
      <div><h2>Aprende</h2><ul><li><a href="/blog/">Blog</a></li><li><a href="/simulador/">Simulador</a></li><li><a href="/leccion/">Lección gratis</a></li></ul></div>
      <div><h2>Legal</h2><ul><li><a href="/legal/aviso-legal/">Aviso legal</a></li><li><a href="/legal/privacidad/">Privacidad</a></li><li><a href="/legal/condiciones/">Condiciones</a></li><li><a href="/legal/cookies/">Cookies</a></li><li><a href="#" data-cookie-settings>Preferencias de cookies</a></li></ul></div>
    </div>
    <p class="disclaimer">CapitalZero es una escuela de formación. No presta servicios de asesoramiento en materia de inversión ni recomienda la compra o venta de instrumentos financieros concretos. El simulador usa dinero virtual y sus resultados no garantizan resultados con dinero real. Invertir conlleva riesgo de pérdida. © 2026 CapitalZero Escuela de Inversión · Proyecto académico: esta web es un prototipo.</p>
  </div>
</footer>
"""
def end(scripts=""): return FOOT + scripts + "</body>\n</html>\n"
def write(path, content):
    d = os.path.join(ROOT, path.strip("/")) if path != "/404.html" else ROOT
    os.makedirs(d, exist_ok=True)
    f = os.path.join(d, "index.html") if path != "/404.html" else os.path.join(ROOT, "404.html")
    open(f, "w", encoding="utf-8").write(content); print(path, len(content))

autores = json.load(open(os.path.join(ROOT, "tools", "autores.json"), encoding="utf-8"))
datos = json.load(open(os.path.join(ROOT, "assets", "img", "datos-simulador.json"), encoding="utf-8"))
def es(x): return f"{x:.1f}".replace(".", ",")
def sg(x): return ("+" if x >= 0 else "−") + es(abs(x))

# ---------------- /blog/ ----------------
ART = [
 ("/blog/diversificacion/", "Cómo diversificar una cartera de inversión", "Construir cartera", "Consideración", "Qué riesgo elimina la diversificación y cuál no, los cinco tipos y tres carteras de ejemplo para practicar en el simulador.", "25 sep 2026 · 14 min", "contenidos"),
 ("/blog/balance/", "Cómo analizar el balance de una empresa", "Analizar empresas", "Consideración", "Activo, pasivo y patrimonio neto con un ejemplo resuelto y los ratios que importan para empezar a analizar.", "28 sep 2026 · 12 min", "web_seo"),
 ("/blog/buffett/", "Warren Buffett: 10 lecciones de inversión", "Mentalidad del inversor", "Descubrimiento", "Diez ideas de las cartas de Buffett explicadas para quien empieza: largo plazo, margen de seguridad y círculo de competencia.", "22 sep 2026 · 15 min", "estrategia"),
]
cards = "".join(f"""
      <article class="card">
        <span class="tag">{pilar}</span>
        <h2 style="font-size:1.4rem"><a href="{u}">{t}</a></h2>
        <p>{d}</p>
        <p class="meta">{fecha} · {html.escape(autores[a]['firma'])}</p>
      </article>""" for u, t, pilar, fase, d, fecha, a in ART)
write("/blog/", head("/blog/", "Blog para aprender a invertir desde cero · CapitalZero",
  "Artículos para aprender a invertir desde cero: diversificación, análisis de balances y lecciones de grandes inversores, explicados con ejemplos y sin recomendaciones.") + f"""
  <div class="wrap page-head">
    <p class="crumbs"><a href="/">Inicio</a> / Blog</p>
    <span class="eyebrow">Blog</span>
    <h1>Aprende a invertir, paso a paso</h1>
    <p class="lede">Artículos gratuitos para aprender con criterio propio. Cada uno termina con un ejercicio para practicar en el simulador con dinero virtual.</p>
  </div>
  <div class="wrap section">
    <h2 style="margin-top:0">Nuestros cuatro pilares</h2>
    <ul class="list">
      <li><strong>Primeros pasos y riesgo:</strong> qué es invertir, la peor caída y cómo no vender en pánico. Empieza por la <a href="/leccion/">lección gratuita</a>.</li>
      <li><strong>Analizar empresas:</strong> balances, ratios y cómo leer las cuentas.</li>
      <li><strong>Construir cartera:</strong> diversificación y comparación con el S&amp;P 500 en el <a href="/simulador/">simulador</a>.</li>
      <li><strong>Mentalidad del inversor:</strong> lo que enseñan los grandes inversores y cómo reconocer promesas que no son realistas.</li>
    </ul>
    <div class="grid" style="margin-top:1.4rem">{cards}
    </div>
    <p class="note">Los artículos son contenido educativo general. No son asesoramiento ni recomendaciones de inversión. Para comprobar quién puede asesorar, consulta el <a href="https://www.cnmv.es/portal/consultas/busqueda-entidades" rel="noopener">registro de entidades de la CNMV</a>.</p>
  </div>
""" + end())

# ---------------- /planes/ ----------------
PLANS = [("starter", "Starter", 9, 90, "Para empezar de cero con un presupuesto ajustado.", ["Ruta de la primera semana en tareas de 10 minutos", "5 cursos introductorios", "Simulador con 50.000 € virtuales", "Comunidad general y soporte por email"], False),
         ("pro", "Pro", 29, 290, "Para quien ya invierte algo y quiere aprender a analizar empresas.", ["Todos los cursos (más de 50)", "Simulador avanzado, hasta 500.000 € virtuales", "Mentoría grupal mensual", "Desafíos con premios por mérito", "Informe mensual de tu cartera virtual frente al S&P 500"], True),
         ("elite", "Elite", 99, 990, "Para profesionales con ahorro y poco tiempo que quieren acompañamiento formativo.", ["Todo lo de Pro", "Tutoría formativa individual sobre tus ejercicios y tu cartera virtual", "Sesión mensual para revisar tus ejercicios y lo aprendido", "Acceso anticipado a contenidos"], False)]
pc = "".join(f"""
      <article class="card{' featured' if feat else ''}">
        <h2 style="margin:0">{n}{' <span class="tag">Recomendado</span>' if feat else ''}</h2>
        <p>{who}</p>
        <p class="price">{m} €<small>/mes</small></p>
        <p class="meta">o {y} € al año (2 meses gratis) · IVA incluido</p>
        <ul class="list">{''.join(f'<li>{f}</li>' for f in feats)}</ul>
        <a class="btn{'' if feat else ' btn-ghost'}" href="/prueba/?plan={k}" data-track="cta_trial_click" data-plan="{k}" data-cta-location="planes_page">Solicitar prueba {n}</a>
      </article>""" for k, n, m, y, who, feats, feat in PLANS)
write("/planes/", head("/planes/", "Planes y precios: Starter, Pro y Elite · CapitalZero",
  "Compara los planes de CapitalZero: Starter 9 €/mes, Pro 29 €/mes y Elite 99 €/mes, con IVA incluido y 30 días de prueba. Formación, nunca asesoramiento.") + f"""
  <div class="wrap page-head">
    <p class="crumbs"><a href="/">Inicio</a> / Planes</p>
    <span class="eyebrow">Planes y precios</span>
    <h1>Elige cómo quieres aprender</h1>
    <p class="lede">Los tres planes incluyen 30 días de prueba. Los precios llevan el IVA incluido y no hay permanencia.</p>
  </div>
  <div class="wrap section">
    <div class="grid">{pc}
    </div>
    <p class="note warn">Prototipo académico: al solicitar la prueba, la solicitud se registra solo en la demo. No se crea ninguna cuenta, no se pide ningún medio de pago y no se envían emails.</p>
    <h2>Comparativa</h2>
    <div class="table-wrap"><table>
      <caption>Qué incluye cada plan</caption>
      <thead><tr><th scope="col">Incluye</th><th scope="col">Starter</th><th scope="col">Pro</th><th scope="col">Elite</th></tr></thead>
      <tbody>
        <tr><th scope="row">Cursos</th><td>5 introductorios</td><td>Más de 50</td><td>Más de 50</td></tr>
        <tr><th scope="row">Dinero virtual en el simulador</th><td>50.000 €</td><td>Hasta 500.000 €</td><td>Hasta 500.000 €</td></tr>
        <tr><th scope="row">Comunidad</th><td>General</td><td>General y desafíos</td><td>General, desafíos y acceso anticipado</td></tr>
        <tr><th scope="row">Acompañamiento</th><td>Soporte por email</td><td>Mentoría grupal mensual</td><td>Tutoría formativa individual sobre ejercicios y cartera virtual</td></tr>
        <tr><th scope="row">Informe frente al S&amp;P 500</th><td>No</td><td>Mensual</td><td>Mensual</td></tr>
        <tr><th scope="row">Precio mensual (IVA incl.)</th><td>9 €</td><td>29 €</td><td>99 €</td></tr>
      </tbody>
    </table></div>
    <h2>Preguntas sobre los planes</h2>
    <h3>¿La tutoría Elite es asesoramiento?</h3>
    <p>No. Es formación: trabajas tus ejercicios y tu cartera virtual con un tutor que te enseña a analizar. Nadie te dirá qué comprar o vender.</p>
    <h3>¿Puedo cambiar de plan?</h3>
    <p>Sí. Si subes de plan, el cambio es inmediato; si bajas, se aplica en el siguiente periodo.</p>
    <h3>¿Por qué cobrar si hay contenido gratuito en internet?</h3>
    <p>El contenido gratuito explica conceptos. Lo que pagas es la ruta guiada, la práctica con corrección en el simulador y la comparación mensual con el S&amp;P 500. Antes de pagar puedes hacer gratis la <a href="/leccion/">lección completa</a>.</p>
  </div>
""" + end())

# ---------------- /prueba/ (landing de conversión) ----------------
write("/prueba/", head("/prueba/", "Solicita tu prueba gratuita de 30 días · CapitalZero",
  "Solicita 30 días de prueba en CapitalZero, la escuela online para aprender a invertir desde cero con dinero virtual. Prototipo académico: no se cobra nada.", robots="noindex, follow") + """
  <div class="wrap page-head">
    <p class="crumbs"><a href="/">Inicio</a> / Solicitar prueba</p>
    <span class="eyebrow">Prueba de 30 días</span>
    <h1>Solicita tu prueba gratuita de 30 días</h1>
    <p class="lede">Aprende a invertir desde cero con lecciones de 10 minutos y practica con dinero virtual antes de arriesgar tus ahorros.</p>
    <p class="note warn"><strong>Esto es un prototipo académico.</strong> Al enviar el formulario se registra la solicitud en la demo y verás la confirmación. No se crea ninguna cuenta, no se pide ningún medio de pago, no se guarda tu nombre ni tu email y no se envía ninguna comunicación.</p>
  </div>
  <div class="wrap section" style="padding-top:0">
    <form class="lead" id="leadForm" novalidate aria-describedby="formIntro">
      <p id="formIntro" class="hint" style="margin-bottom:1rem">Todos los campos son obligatorios salvo que se indique lo contrario.</p>
      <div class="error-summary" id="errSummary" role="alert" tabindex="-1" hidden>
        <h2>Revisa estos campos</h2>
        <ul class="list" id="errList"></ul>
      </div>
      <div class="field">
        <label for="fNombre">Nombre</label>
        <input type="text" id="fNombre" name="nombre" autocomplete="given-name" required aria-describedby="eNombre">
        <p class="error" id="eNombre" hidden></p>
      </div>
      <div class="field">
        <label for="fEmail">Email</label>
        <input type="email" id="fEmail" name="email" autocomplete="email" inputmode="email" required aria-describedby="hEmail eEmail">
        <p class="hint" id="hEmail">En la versión real lo usaríamos para activar tu prueba y avisarte antes de que termine.</p>
        <p class="error" id="eEmail" hidden></p>
      </div>
      <fieldset aria-describedby="ePlan">
        <legend>Plan que quieres probar</legend>
        <div class="choices">
          <label class="choice"><input type="radio" name="plan" value="starter"><span><strong>Starter</strong><br><small>9 €/mes tras la prueba</small></span></label>
          <label class="choice"><input type="radio" name="plan" value="pro"><span><strong>Pro</strong><br><small>29 €/mes tras la prueba</small></span></label>
          <label class="choice"><input type="radio" name="plan" value="elite"><span><strong>Elite</strong><br><small>99 €/mes tras la prueba</small></span></label>
        </div>
        <p class="error" id="ePlan" hidden></p>
      </fieldset>
      <div class="field">
        <label for="fNivel">¿Desde dónde empiezas? <span class="hint">(opcional)</span></label>
        <select id="fNivel" name="nivel">
          <option value="">Prefiero no decirlo</option>
          <option value="cero">Empiezo de cero</option>
          <option value="algo">Ya invierto algo</option>
          <option value="regular">Invierto con regularidad</option>
        </select>
      </div>
      <div class="field">
        <div class="check"><input type="checkbox" id="fPriv" name="privacidad" required aria-describedby="ePriv"><label for="fPriv">He leído la <a href="/legal/privacidad/">política de privacidad</a> y entiendo que esto es una demo.</label></div>
        <p class="error" id="ePriv" hidden></p>
      </div>
      <button type="submit" class="btn" id="fSend">Solicitar mi prueba</button>
    </form>
    <h2>Qué pasa después</h2>
    <ol class="steps-list">
      <li><strong>Ves la confirmación</strong> con el plan elegido.</li>
      <li><strong>En la versión real</strong> recibirías un email para activar tu acceso. En esta demo te enseñamos ese email, pero no se envía.</li>
      <li><strong>Mientras tanto</strong> puedes hacer la <a href="/leccion/">lección gratuita</a> o probar el <a href="/simulador/">simulador</a>.</li>
    </ol>
  </div>
""" + end("""<script>
(function () {
  "use strict";
  var form = document.getElementById("leadForm"), q = new URLSearchParams(location.search);
  var plan = (q.get("plan") || "").toLowerCase();
  var last = null; try { last = sessionStorage.getItem("cz_last_cta"); } catch (e) {}
  // Ubicación del CTA: parámetro cta, utm_content (campañas externas), último CTA pulsado en la web o acceso directo
  var cta = (q.get("cta") || q.get("utm_content") || last || (document.referrer.indexOf(location.host) > -1 ? "interno" : "directo")).replace(/[^a-z0-9_]/gi, "").slice(0, 40);
  var r = form.querySelector('input[name="plan"][value="' + plan + '"]'); if (r) r.checked = true;
  var rules = [
    { el: "fNombre", err: "eNombre", ok: function (v) { return v.trim().length >= 2; }, msg: "Escribe tu nombre (al menos 2 letras)." },
    { el: "fEmail", err: "eEmail", ok: function (v, e) { return e.checkValidity() && /^[^@\\s]+@[^@\\s]+\\.[^@\\s]{2,}$/.test(v.trim()); }, msg: "Escribe un email válido, por ejemplo nombre@dominio.es." },
    { el: "plan", err: "ePlan", ok: function () { return !!form.querySelector('input[name="plan"]:checked'); }, msg: "Elige el plan que quieres probar." },
    { el: "fPriv", err: "ePriv", ok: function (v, e) { return e.checked; }, msg: "Marca la casilla de privacidad para continuar." }
  ];
  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var bad = [];
    rules.forEach(function (r) {
      var e = r.el === "plan" ? form.querySelector('input[name="plan"]') : document.getElementById(r.el);
      var ok = r.ok(e.value || "", e), msgEl = document.getElementById(r.err);
      if (r.el !== "plan") e.setAttribute("aria-invalid", String(!ok));
      msgEl.hidden = ok; msgEl.textContent = ok ? "" : r.msg;
      if (!ok) bad.push({ id: r.el === "plan" ? form.querySelector('input[name="plan"]').id || "" : r.el, msg: r.msg, el: e });
    });
    var sum = document.getElementById("errSummary"), list = document.getElementById("errList");
    if (bad.length) {
      list.innerHTML = "";
      bad.forEach(function (b) { var li = document.createElement("li"); var a = document.createElement("a"); a.href = "#"; a.textContent = b.msg; a.onclick = function (e) { e.preventDefault(); b.el.focus(); }; li.appendChild(a); list.appendChild(li); });
      sum.hidden = false; sum.focus();
      return;   // formulario inválido: no se registra nada en Analytics
    }
    sum.hidden = true;
    var btn = document.getElementById("fSend"); btn.disabled = true; btn.textContent = "Registrando…";
    var chosen = form.querySelector('input[name="plan"]:checked').value;
    try {
      // Solo datos no personales. Nombre y email NO se guardan ni se envían a ningún sitio.
      sessionStorage.setItem("cz_lead_pendiente", JSON.stringify({ plan: chosen, cta_location: cta, nivel: form.nivel.value || "no_indica", t: Date.now() }));
    } catch (e) {}
    form.reset();
    location.href = "/prueba/gracias/?plan=" + encodeURIComponent(chosen);
  });
})();
</script>
"""))

# ---------------- /prueba/gracias/ ----------------
write("/prueba/gracias/", head("/prueba/gracias/", "Solicitud de prueba registrada · CapitalZero",
  "Confirmación de la solicitud de prueba de CapitalZero (prototipo académico).", robots="noindex, nofollow") + """
  <div class="wrap page-head">
    <span class="eyebrow">Solicitud registrada</span>
    <h1 id="gTitle">Gracias: tu solicitud de prueba está registrada</h1>
    <p class="lede" id="gText">Has solicitado la prueba del plan <strong id="gPlan">—</strong>.</p>
    <p class="note warn">Prototipo académico: no se ha creado ninguna cuenta, no se ha cobrado nada y no se ha enviado ningún email. Así sería el siguiente paso en la versión real.</p>
  </div>
  <div class="wrap section" style="padding-top:0">
    <h2 style="margin-top:0">Tu siguiente paso</h2>
    <ol class="steps-list">
      <li>Haz la <a href="/leccion/">lección gratuita «La peor caída»</a> (10 minutos).</li>
      <li>Prueba las tres carteras de ejemplo en el <a href="/simulador/">simulador</a>.</li>
      <li>Lee <a href="/blog/diversificacion/">cómo diversificar una cartera</a> antes de montar la tuya.</li>
    </ol>
    <h2>El email que recibirías (pieza de seguimiento)</h2>
    <div class="mail" aria-label="Vista previa del email de bienvenida (no enviado)">
      <p class="mail-head">De: CapitalZero &lt;hola@capitalzero.es&gt;<br>Asunto: Tu prueba de 30 días empieza aquí (y tu primera tarea dura 10 minutos)</p>
      <p>Hola:</p>
      <p>Gracias por solicitar la prueba del plan <strong class="js-plan">—</strong>. Tienes 30 días para aprender y practicar sin arriesgar ni un euro.</p>
      <p><strong>Tu primera tarea (10 minutos):</strong> haz la lección «La peor caída». Es la cifra que decide si aguantas una inversión o vendes en pánico.</p>
      <p><strong>Después:</strong> elige una cartera de ejemplo en el simulador y compárala con el S&amp;P 500. Fíjate en la rentabilidad y también en la peor caída.</p>
      <p><strong>Antes del día 30</strong> te escribiremos para recordarte que la prueba termina y cuánto se cobraría si sigues. Si no quieres seguir, cancelas en un clic.</p>
      <p>Recuerda: CapitalZero es formación. Nunca te diremos qué comprar o vender.</p>
      <p>El equipo de CapitalZero</p>
      <p class="hint">Para dejar de recibir emails: enlace de baja · Política de privacidad</p>
    </div>
  </div>
""" + end("""<script>
(function () {
  "use strict";
  var NAMES = { starter: "Starter", pro: "Pro", elite: "Elite" }, p = null, last = null;
  try { p = JSON.parse(sessionStorage.getItem("cz_lead_pendiente") || "null"); last = JSON.parse(sessionStorage.getItem("cz_lead_ultimo") || "null"); } catch (e) {}
  if (p && NAMES[p.plan]) {
    // generate_lead se registra UNA sola vez: el testigo se consume antes de enviar, así que recargar no duplica.
    try { sessionStorage.removeItem("cz_lead_pendiente"); sessionStorage.setItem("cz_lead_ultimo", JSON.stringify({ plan: p.plan })); } catch (e) {}
    if (window.czAnalytics) czAnalytics.track("generate_lead", { plan: p.plan, cta_location: p.cta_location || "sin_ubicacion", nivel: p.nivel || "no_indica", form_id: "prueba_30_dias", lead_source: "demo_web" });
    last = { plan: p.plan };
  }
  var plan = last && NAMES[last.plan] ? NAMES[last.plan] : null;
  if (plan) { document.getElementById("gPlan").textContent = plan; document.querySelectorAll(".js-plan").forEach(function (e) { e.textContent = plan; }); }
  else {
    document.getElementById("gTitle").textContent = "No hay ninguna solicitud reciente";
    document.getElementById("gText").innerHTML = 'Si quieres probar CapitalZero, <a href="/prueba/">solicita aquí tu prueba</a>.';
  }
})();
</script>
"""))

# ---------------- /simulador/ ----------------
c = datos
figs = "".join(f"""
      <figure>
        <img src="/assets/img/simulador-cartera-{k}-vs-sp500-24-meses.webp" width="1200" height="630" loading="lazy" decoding="async"
             alt="Gráfico de líneas, datos simulados: la cartera {n.lower()} ({mix}) termina los 24 meses en {sg(c[k]['ret'])} % frente al {sg(c['indice']['ret'])} % del S&amp;P 500 simulado, con una peor caída de −{es(abs(c[k]['mdd']))} % frente al −{es(abs(c['indice']['mdd']))} % del índice.">
        <figcaption>Cartera {n.lower()} ({mix}) frente al S&amp;P 500 simulado. Rentabilidad {sg(c[k]['ret'])} %, volatilidad {es(c[k]['vol'])} %, peor caída −{es(abs(c[k]['mdd']))} %, diferencia {sg(c[k]['vs'])} pp.</figcaption>
      </figure>""" for k, n, mix in [("prudente", "Prudente", "30/70"), ("equilibrada", "Equilibrada", "60/40"), ("atrevida", "Atrevida", "95/5")])
write("/simulador/", head("/simulador/", "Simulador de bolsa con dinero virtual (demo) · CapitalZero",
  "Prueba gratis un simulador de bolsa con dinero virtual: compara tres carteras de ejemplo con el S&P 500 y mira su rentabilidad junto a su peor caída. Datos simulados.") + f"""
  <div class="wrap page-head">
    <p class="crumbs"><a href="/">Inicio</a> / Simulador</p>
    <span class="eyebrow">Simulador · demo</span>
    <h1>Simulador de bolsa con dinero virtual</h1>
    <p class="lede">Elige una cartera de ejemplo y mira 24 meses frente al S&amp;P 500. Rentabilidad y riesgo, siempre juntos. Es una demo con datos simulados: en la escuela practicas con 50.000 € virtuales sobre empresas reales.</p>
  </div>
  <div class="wrap section" style="padding-top:0">
    <div class="sim" data-sim-root data-page-type="simulador">
      <div>
        <p class="sim-tag">Datos simulados · 24 meses</p>
        <div class="presets" role="group" aria-label="Carteras de ejemplo">
          <button type="button" class="preset" data-preset="prudente" aria-pressed="false"><b>Prudente · 30/70</b><small>30 % acciones, 70 % renta fija</small></button>
          <button type="button" class="preset" data-preset="equilibrada" aria-pressed="true"><b>Equilibrada · 60/40</b><small>60 % acciones, 40 % renta fija</small></button>
          <button type="button" class="preset" data-preset="atrevida" aria-pressed="false"><b>Atrevida · 95/5</b><small>95 % acciones, concentrada en tecnología</small></button>
        </div>
        <p class="note-sim" style="margin-top:1rem">Ejemplo educativo: no son rentabilidades reales, pasadas ni futuras, ni una recomendación de inversión.</p>
      </div>
      <div>
        <svg class="chart" viewBox="0 0 600 280" role="img" aria-labelledby="simDesc">
          <desc id="simDesc" data-sim="desc">Evolución simulada de la cartera frente al S&amp;P 500 durante 24 meses</desc>
          <g data-sim="grid"></g><path class="ap" data-sim="area"/><path class="li" data-sim="idx"/><path class="lp" data-sim="port"/><circle class="dot" r="5" data-sim="dot"/>
        </svg>
        <div class="legend" aria-hidden="true"><span>— Tu cartera</span><span>- - S&amp;P 500 simulado</span></div>
        <div class="metrics">
          <div class="metric"><span>Rentabilidad</span><b data-sim="ret">0</b></div>
          <div class="metric"><span>Volatilidad</span><b data-sim="vol">0</b></div>
          <div class="metric"><span>Peor caída</span><b class="down" data-sim="dd">0</b></div>
          <div class="metric"><span>Frente al S&amp;P 500</span><b data-sim="vs">0</b></div>
        </div>
        <p class="verdict" data-sim="verdict" aria-live="polite"></p>
      </div>
    </div>
    <h2>Resultados de las tres carteras</h2>
    <div class="table-wrap" data-sim-root-table>
      <table>
        <caption>Datos simulados a 24 meses (base 100)</caption>
        <thead><tr><th scope="col">Cartera</th><th scope="col">Rentabilidad</th><th scope="col">Volatilidad anual</th><th scope="col">Peor caída</th><th scope="col">Frente al S&amp;P 500</th></tr></thead>
        <tbody data-sim="tabla">
          {''.join(f"<tr><th scope='row'>{n} <small>({mix})</small></th><td>{sg(c[k]['ret'])} %</td><td>{es(c[k]['vol'])} %</td><td>−{es(abs(c[k]['mdd']))} %</td><td>{sg(c[k]['vs'])} pp</td></tr>" for k, n, mix in [("prudente","Prudente","30/70"),("equilibrada","Equilibrada","60/40"),("atrevida","Atrevida","95/5")])}
          <tr><th scope='row'>S&amp;P 500 simulado</th><td>{sg(c['indice']['ret'])} %</td><td>{es(c['indice']['vol'])} %</td><td>−{es(abs(c['indice']['mdd']))} %</td><td>—</td></tr>
        </tbody>
      </table>
    </div>
    <h2>Qué significa cada cifra</h2>
    <ul class="list">
      <li><strong>Rentabilidad:</strong> cuánto sube o baja la cartera en los 24 meses.</li>
      <li><strong>Volatilidad:</strong> cuánto oscila mes a mes, expresada en términos anuales.</li>
      <li><strong>Peor caída:</strong> la mayor bajada desde un máximo. Es la cifra que decide si aguantas o vendes en pánico. La explicamos en la <a href="/leccion/">lección gratuita</a>.</li>
      <li><strong>Frente al S&amp;P 500:</strong> diferencia en puntos porcentuales con el índice simulado.</li>
    </ul>
    <h2>Las carteras en imágenes</h2>
    <figure>
      <img src="/assets/img/simulador-rentabilidad-vs-peor-caida-tres-carteras.webp" width="1200" height="630" loading="lazy" decoding="async"
           alt="Gráfico de barras, datos simulados. Rentabilidad y peor caída: Prudente {sg(c['prudente']['ret'])} % y −{es(abs(c['prudente']['mdd']))} %; Equilibrada {sg(c['equilibrada']['ret'])} % y −{es(abs(c['equilibrada']['mdd']))} %; Atrevida {sg(c['atrevida']['ret'])} % y −{es(abs(c['atrevida']['mdd']))} %; S&amp;P 500 simulado {sg(c['indice']['ret'])} % y −{es(abs(c['indice']['mdd']))} %.">
      <figcaption>Más rentabilidad esperada viene con caídas más profundas: la cartera atrevida gana más, pero llega a caer un {es(abs(c['atrevida']['mdd']))} %.</figcaption>
    </figure>{figs}
    <p><a class="btn" href="/prueba/?plan=starter" data-track="cta_trial_click" data-plan="starter" data-cta-location="simulador">Practica con 50.000 € virtuales: solicita la prueba</a></p>
    <p class="note">Para entender por qué repartir el riesgo cambia estas cifras, lee <a href="/blog/diversificacion/">cómo diversificar una cartera de inversión</a>.</p>
  </div>
""" + end('<script src="/assets/cz-simulador.js"></script>\n<script>CZSim.mount(document.querySelector("[data-sim-root]"));</script>\n'))

# ---------------- Legales ----------------
LEG = {
 "aviso-legal": ("Aviso legal", """<h2>Titular</h2><p>CapitalZero Escuela de Inversión, proyecto académico del Grado en Business Analytics que simula una sociedad limitada en constitución con domicilio en Madrid. Si el proyecto llegara a constituirse, aquí se publicarían su denominación social, su NIF y sus datos registrales.</p>
<h2>Objeto</h2><p>Esta web presenta una escuela de formación en inversión a largo plazo. Su contenido es educativo y general: no constituye asesoramiento en materia de inversión ni una recomendación personalizada de comprar, vender o mantener ningún instrumento financiero.</p>
<h2>Riesgo</h2><p>Invertir conlleva riesgo de pérdida, incluido el capital. Los resultados del simulador se obtienen con dinero virtual y no garantizan resultados con dinero real. Las cifras de ejemplo de esta web son simuladas.</p>
<h2>Propiedad intelectual</h2><p>Los textos, gráficos y la marca CapitalZero pertenecen al equipo del proyecto. Puedes citarlos enlazando a la fuente.</p>"""),
 "privacidad": ("Privacidad", """<h2>Qué datos tratamos en esta demo</h2><p>El formulario de <a href="/prueba/">solicitud de prueba</a> valida tu nombre y tu email en tu navegador, pero <strong>no los envía ni los guarda</strong>. Solo se conserva en tu pestaña, mientras está abierta, el plan elegido, para mostrar la confirmación. El formulario de contacto tampoco envía mensajes.</p>
<h2>Analítica</h2><p>Si aceptas las cookies de analítica, Google Analytics 4 recibe datos de navegación (páginas vistas y eventos como el clic en «Solicitar prueba» o el uso del simulador) con parámetros no personales: plan, ubicación del botón y tipo de página. Nunca le enviamos tu nombre ni tu email. Si rechazas las cookies, Google Analytics no se carga.</p>
<h2>En la versión comercial</h2><p>Trataríamos tu nombre, tu email y tu progreso para prestarte el servicio y avisarte antes de cada cobro. Los datos de pago los gestionaría la pasarela de pago. Nunca venderíamos tus datos ni los cederíamos a brókers, bancos o anunciantes.</p>
<h2>Tus derechos</h2><p>Puedes acceder a tus datos, rectificarlos, suprimirlos y oponerte a su tratamiento, y también reclamar ante la Agencia Española de Protección de Datos.</p>"""),
 "condiciones": ("Condiciones", """<h2>Planes y precios</h2><p>Starter 9 €, Pro 29 € y Elite 99 € al mes, o 90 €, 290 € y 990 € al año. Todos los precios incluyen IVA.</p>
<h2>Prueba gratuita</h2><p>En la versión comercial, todos los planes empezarían con 30 días gratis, con aviso antes de que termine la prueba. En este prototipo la solicitud de prueba solo se registra como demostración.</p>
<h2>Cancelación</h2><p>Sin permanencia: se cancela en un clic y se mantiene el acceso hasta el final del periodo pagado.</p>
<h2>Naturaleza del servicio</h2><p>CapitalZero ofrece formación. Las mentorías y la tutoría Elite enseñan a analizar ejercicios y carteras virtuales. No incluyen recomendaciones personalizadas de inversión ni gestión de carteras.</p>
<h2>Comunidad</h2><p>La comunidad está moderada. No se permite promocionar productos financieros, pedir dinero ni dar consejos de inversión a cambio de pago.</p>"""),
 "cookies": ("Cookies", """<h2>Lo corto</h2><p>Esta web no usa cookies de publicidad ni de seguimiento entre sitios. Solo usamos Google Analytics 4 si das tu permiso en el aviso de cookies.</p>
<h2>Si aceptas</h2><p>Se carga Google Analytics (propiedad G-RT4VM4F7YQ), que guarda las cookies <code>_ga</code> y <code>_ga_RT4VM4F7YQ</code> para contar visitas y sesiones (duración máxima: 2 años).</p>
<h2>Si rechazas o no eliges</h2><p>Google Analytics no se carga, no se envían datos de navegación y no se crean cookies de analítica. Si antes habías aceptado, al rechazar borramos esas cookies.</p>
<h2>Lo que guardamos siempre</h2><p>Tu elección sobre las cookies (<code>cz_consent</code>, en el almacenamiento local de tu navegador) y, solo durante la sesión, el plan elegido en el formulario de prueba.</p>
<p><a href="#" data-cookie-settings class="btn btn-ghost">Cambiar mis preferencias de cookies</a></p>""")}
for slug, (t, body) in LEG.items():
    write(f"/legal/{slug}/", head(f"/legal/{slug}/", f"{t} · CapitalZero", f"{t} de CapitalZero Escuela de Inversión (prototipo académico).", robots="noindex, follow") + f"""
  <div class="wrap page-head"><p class="crumbs"><a href="/">Inicio</a> / Legal</p><h1>{t}</h1><p class="meta">Última actualización: 2 de diciembre de 2026</p></div>
  <div class="wrap section" style="padding-top:0">{body}</div>
""" + end())

# ---------------- 404 ----------------
write("/404.html", head("/404.html", "Página no encontrada · CapitalZero", "La página que buscas no existe.", robots="noindex, follow").replace(f'<link rel="canonical" href="{SITE}/404.html">\n', "") + """
  <div class="wrap page-head"><span class="eyebrow">Error 404</span><h1>Esta página no existe</h1><p class="lede">Puede que el enlace esté mal escrito o que la página haya cambiado de sitio.</p>
  <ul class="list"><li><a href="/">Ir al inicio</a></li><li><a href="/blog/">Leer el blog</a></li><li><a href="/simulador/">Probar el simulador</a></li><li><a href="/planes/">Ver los planes</a></li></ul></div>
""" + end())
