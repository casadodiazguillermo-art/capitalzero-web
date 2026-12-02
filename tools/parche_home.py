"""Parche de cierre de la Home (index.html). Cada sustitución se comprueba: si un texto no aparece, el script falla."""
import re, sys
P = "index.html"
s = open(P, encoding="utf-8").read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f"ERROR: esperado {count} aparición(es), hay {n}: {old[:90]!r}")
    s = s.replace(old, new)
def rep_between(start, end, new, keep_end=True):
    global s
    i = s.index(start); j = s.index(end, i)
    s = s[:i] + new + (s[j:] if keep_end else s[j + len(end):])

# ---------- HEAD: una sola instalación de GA4 con consentimiento previo ----------
rep("""<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MPFWSC4R"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>
""", "")
rep('<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">\n',
    '<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">\n'
    '<script src="/assets/cz-analytics.js"></script>\n<script src="/cookies.js" defer></script>\n'
    '<script>try{if(innerWidth<900||matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("poster")}catch(e){}</script>\n'
    '<link rel="preload" as="image" href="/assets/img/escena-cero-particulas-movil.webp" media="(max-width: 899px)">\n')
rep("<title>Escuela de inversión para aprender desde cero · CapitalZero</title>",
    "<title>Cómo empezar a invertir desde cero · CapitalZero</title>")
rep('<meta name="description" content="Escuela de inversión para jóvenes: aprende a invertir desde cero con lecciones de 10 minutos y un simulador de bolsa con dinero virtual. 30 días gratis.">',
    '<meta name="description" content="Cómo empezar a invertir desde cero sin arriesgar tus ahorros: escuela online con lecciones de 10 minutos, práctica con dinero virtual y 30 días de prueba.">')
rep('<meta property="og:title" content="CapitalZero · Aprende a invertir antes de arriesgar tu primer euro">',
    '<meta property="og:title" content="Cómo empezar a invertir desde cero · CapitalZero">')
rep('<link rel="canonical" href="/">', '<link rel="canonical" href="https://capital-zero.netlify.app/">')
rep('"description": "Escuela de inversión online para jóvenes: aprende a invertir desde cero con lecciones de 10 minutos, practica en un simulador de bolsa con dinero virtual y compárate con el S&P 500. 30 días gratis.", "areaServed": "ES"',
    '"description": "Escuela de inversión online para jóvenes de toda España, con sede en Madrid: lecciones de 10 minutos, práctica con dinero virtual y el S&P 500 como referencia.", "areaServed": {"@type": "Country", "name": "España"}')
i = s.index('<script type="application/ld+json">{"@context": "https://schema.org", "@type": "FAQPage"'); j = s.index("</script>", i) + len("</script>\n")
s = s[:i] + s[j:]   # FAQPage fuera: no es objetivo de resultados enriquecidos

# ---------- CSS ----------
rep("[hidden]:not([hidden=\"until-found\" i]) { display: none !important; }\n",
"""[hidden]:not([hidden="until-found" i]) { display: none !important; }
/* Cierre: escena estática en móvil y movimiento reducido (mejora LCP/TBT) */
.poster #stage { background: url(/assets/img/escena-cero-particulas-movil.webp) center 30% / cover no-repeat; }
@media (min-width: 900px) { .poster #stage { background-image: url(/assets/img/escena-cero-particulas-escritorio.webp); background-position: 70% 40%; } }
/* Cierre: enlace para saltar al contenido */
.skip { position: absolute; left: 12px; top: -60px; z-index: 100; background: var(--sand); color: var(--night); padding: 10px 16px; border-radius: 99px; font-weight: 700; }
.skip:focus { top: 12px; }
/* Cierre: anclas visibles bajo el menú fijo */
main [id] { scroll-margin-top: 24px; }
/* Cierre: menú móvil */
.nav-toggle { display: none; font: 700 0.9rem var(--f-body); color: var(--sand); background: transparent; border: 1px solid var(--line-hi); border-radius: 99px; padding: 0.55rem 1rem; min-height: 44px; cursor: pointer; }
@media (max-width: 980px) {
  .nav-toggle { display: inline-flex; align-items: center; }
  .nav .wrap { flex-wrap: wrap; }
  .nav ul.open { display: flex; flex-direction: column; width: 100%; order: 3; padding: 0.4rem 0 1rem; }
  .nav ul.open a { font-size: 1rem; padding: 0.8rem 0.6rem; }
  .nav .btn-sm { order: 2; }
}
@media (max-width: 420px) { .nav .btn-sm { padding: 0.8em 1em; font-size: 0.85rem; } }
.sim-more { margin-top: 1rem; font-size: 0.95rem; }
.sim-more a { color: var(--teal); }
.demo-note { margin-top: 1rem; font-size: 0.9rem; color: var(--sand-soft); }
""")

# ---------- CABECERA Y NAVEGACIÓN ----------
rep('<header class="nav">', '<a class="skip" href="#contenido">Saltar al contenido</a>\n<header class="nav">')
rep("""    <ul>
      <li><a href="#como-funciona">Cómo funciona</a></li>
      <li><a href="#practica">Simulador</a></li>
      <li><a href="#postura">Postura</a></li>
      <li><a href="#planes">Planes</a></li>
      <li><a href="#preguntas">Preguntas</a></li>
      <li><a href="#blog">Blog</a></li>
      <li><a href="/quienes-somos/">Quiénes somos</a></li>
    </ul>
    <a href="#planes" class="btn btn-sm magnetic">Prueba 30 días gratis</a>""",
"""    <button type="button" class="nav-toggle" aria-expanded="false" aria-controls="menu">Menú</button>
    <ul id="menu">
      <li><a href="#como-funciona">Cómo funciona</a></li>
      <li><a href="/simulador/">Simulador</a></li>
      <li><a href="/planes/">Planes</a></li>
      <li><a href="/blog/">Blog</a></li>
      <li><a href="/leccion/">Lección gratis</a></li>
      <li><a href="/quienes-somos/">Quiénes somos</a></li>
    </ul>
    <a href="/prueba/?plan=starter" class="btn btn-sm magnetic" data-track="cta_trial_click" data-plan="starter" data-cta-location="nav">Solicitar prueba</a>""")
rep("<main>", '<main id="contenido">')

# ---------- HERO (LCP: el H1 se pinta sin esperar a la animación) ----------
rep('<span class="eyebrow hero-in">Escuela de inversión · Madrid</span>', '<span class="eyebrow hero-in">Escuela de inversión online · Sede en Madrid</span>')
rep('<h1 class="h-xl split" data-split>Aprende a invertir antes de arriesgar tu <em>primer euro</em>.</h1>',
    '<h1 class="h-xl">Aprende a invertir antes de arriesgar tu <em>primer euro</em>.</h1>')
rep('<p class="lede hero-in">Practica con <strong>dinero virtual sobre empresas reales</strong>, junto a una comunidad con mentores. En 90 días construyes tu primera cartera, la comparas con el S&amp;P 500 y decides tú cuándo dar el paso.</p>',
    '<p class="lede hero-in">Si no sabes <strong>cómo empezar a invertir</strong>, empieza por aprender y practicar con <strong>dinero virtual sobre empresas reales</strong>. En 90 días construyes tu primera cartera, la comparas con el S&amp;P 500 y decides tú cuándo dar el paso. Formación online para toda España.</p>')
rep("""<a href="#planes" class="btn magnetic">Empieza tus 30 días gratis
              <svg""", """<a href="/prueba/?plan=starter" class="btn magnetic" data-track="cta_trial_click" data-plan="starter" data-cta-location="hero">Solicita tus 30 días gratis
              <svg""")
rep('<a href="#practica" class="btn btn-ghost">Probar el simulador</a>', '<a href="#practica" class="btn btn-ghost">Probar el simulador</a>')
rep('<p class="hero-fine hero-in">Te avisamos antes del primer cobro y cancelas en un clic. No vendemos productos financieros.</p>',
    '<p class="hero-fine hero-in">Prototipo académico: solicitar la prueba no crea una cuenta ni genera cobros. No vendemos productos financieros.</p>')
rep("<span><b>Desafío</b>Octubre va de dividendos: construye una cartera de rentas</span>", "<span><b>Desafío</b>Este mes: construye una cartera de rentas con dividendos</span>")
rep('<span aria-hidden="true"><b>Desafío</b>Octubre va de dividendos: construye una cartera de rentas</span>', '<span aria-hidden="true"><b>Desafío</b>Este mes: construye una cartera de rentas con dividendos</span>')

# ---------- SIMULADOR: módulo compartido ----------
rep('<div class="sim glass card-in">', '<div class="sim glass card-in" data-sim-root data-page-type="home">')
rep('<svg class="chart" id="chart" viewBox="0 0 600 280" role="img" aria-labelledby="chartDesc">\n            <desc id="chartDesc">Evolución simulada de tu cartera frente al S&amp;P 500 durante 24 meses</desc>',
    '<svg class="chart" id="chart" viewBox="0 0 600 280" role="img" aria-labelledby="chartDesc">\n            <desc id="chartDesc" data-sim="desc">Evolución simulada de tu cartera frente al S&amp;P 500 durante 24 meses</desc>')
for a, b in [('<g id="chartGrid"></g>', '<g id="chartGrid" data-sim="grid"></g>'), ('<path class="ap" id="pArea"/>', '<path class="ap" id="pArea" data-sim="area"/>'),
             ('<path class="li" id="pIdx"/>', '<path class="li" id="pIdx" data-sim="idx"/>'), ('<path class="lp" id="pPort"/>', '<path class="lp" id="pPort" data-sim="port"/>'),
             ('<circle class="dot" id="pDot" r="5"/>', '<circle class="dot" id="pDot" r="5" data-sim="dot"/>'), ('<b id="mRet">0</b>', '<b id="mRet" data-sim="ret">0</b>'),
             ('<b id="mVol">0</b>', '<b id="mVol" data-sim="vol">0</b>'), ('<b id="mDd" class="down">0</b>', '<b id="mDd" class="down" data-sim="dd">0</b>'),
             ('<b id="mVs">0</b>', '<b id="mVs" data-sim="vs">0</b>'), ('<p class="verdict" id="verdict" aria-live="polite"></p>', '<p class="verdict" id="verdict" data-sim="verdict" aria-live="polite"></p>\n          <p class="sim-more"><a href="/simulador/">Abrir el simulador completo, con la tabla de resultados de las tres carteras</a></p>')]:
    rep(a, b)

# ---------- DESAFÍOS ----------
rep('<span class="eyebrow reveal">Desafíos de octubre</span>', '<span class="eyebrow reveal">Desafíos del mes</span>')
for n in ["01", "02", "03"]:
    rep(f'<span class="hint">Desafío {n} · octubre</span>', f'<span class="hint">Desafío {n}</span>')

# ---------- PLANES → landing de solicitud ----------
for plan, low, cls in [("Starter", "starter", "btn btn-ghost"), ("Pro", "pro", "btn magnetic"), ("Elite", "elite", "btn btn-ghost")]:
    old = {"Starter": '<button type="button" class="btn btn-ghost js-signup" data-plan="Starter">Probar Starter gratis</button>',
           "Pro": '<button type="button" class="btn js-signup magnetic" data-plan="Pro">Probar Pro gratis</button>',
           "Elite": '<button type="button" class="btn btn-ghost js-signup" data-plan="Elite">Probar Elite gratis</button>'}[plan]
    rep(old, f'<a class="{cls}" href="/prueba/?plan={low}" data-track="cta_trial_click" data-plan="{low}" data-cta-location="home_planes">Solicitar prueba {plan}</a>')
rep("Tutoría formativa individual con un analista</li>", "Tutoría formativa individual sobre tus ejercicios y tu cartera virtual</li>")
rep("Llamada mensual de estrategia para revisar lo aprendido</li>", "Sesión mensual para revisar tus ejercicios y lo aprendido</li>")
rep('<p class="lede reveal">En cualquier plan. Precios con IVA incluido.</p>', '<p class="lede reveal">En cualquier plan. Precios con IVA incluido. <a href="/planes/">Compara los planes en detalle</a>.</p>')

# ---------- PERSONAS Y TRANSPARENCIA ----------
rep('<p class="lede reveal">Tres perfiles tipo de las personas para las que hemos diseñado la escuela.</p>',
    '<p class="lede reveal">Tres perfiles tipo (buyer personas) con los que hemos diseñado la escuela. Son hipótesis de diseño, no testimonios de clientes.</p>')
rep('<h3 id="trial-title">Qué pasa cuando te apuntas</h3>', '<h3 id="trial-title">Qué pasará cuando te apuntes</h3>')
rep("""        </ol>
      </aside>""", """        </ol>
        <p class="demo-note">Hoy la web es un prototipo académico: la <a href="/prueba/">solicitud de prueba</a> se registra solo como demostración. No se crea cuenta, no se cobra y no se envían emails.</p>
      </aside>""")

# ---------- BLOG ----------
rep('<p class="lede reveal">Artículos gratuitos para aprender a invertir desde cero. Se abren en una pestaña nueva.</p>',
    '<p class="lede reveal">Artículos gratuitos para aprender a invertir desde cero. <a href="/blog/">Ver todos los artículos</a>.</p>')
rep("<h3>Cómo analizar un balance empresarial</h3>", "<h3>Cómo analizar el balance de una empresa</h3>")
rep("<h3>Diversificación: tu mejor aliada</h3>", "<h3>Cómo diversificar una cartera de inversión</h3>")
rep("<h3>Warren Buffett: lecciones de inversión</h3>", "<h3>Warren Buffett: 10 lecciones de inversión</h3>")

# ---------- FAQ y cierre ----------
rep("<p>Analistas con experiencia en mercados. Cada mentor muestra su formación y trayectoria en su perfil, para que sepas con quién estás aprendiendo.</p>",
    "<p>Analistas con experiencia en mercados. Cada mentor mostrará su formación y trayectoria en su perfil. En este prototipo los perfiles aún no están publicados.</p>")
rep("""<a href="#planes" class="btn magnetic">Empieza tus 30 días gratis
          <svg""", """<a href="/prueba/?plan=starter" class="btn magnetic" data-track="cta_trial_click" data-plan="starter" data-cta-location="cierre">Solicita tus 30 días gratis
          <svg""")

# ---------- PIE: enlaces legales reales ----------
rep("<p>Escuela de inversión para jóvenes que empiezan desde cero. Madrid.</p>", "<p>Escuela de inversión online para jóvenes de toda España. Sede en Madrid.</p>")
rep('<li><a href="#planes">Planes</a></li><li><a href="#para-quien">Para quién es</a></li>', '<li><a href="/planes/">Planes</a></li><li><a href="#para-quien">Para quién es</a></li>')
rep('<li><a href="#blog">Blog</a></li><li><a href="#desafios">Desafíos</a></li>', '<li><a href="/blog/">Blog</a></li><li><a href="/simulador/">Simulador</a></li><li><a href="/leccion/">Lección gratis</a></li><li><a href="#desafios">Desafíos</a></li>')
i = s.index("<div><h3>Legal</h3>"); j = s.index("</div>", i) + len("</div>")
s = s[:i] + '<div><h3>Legal</h3><ul><li><a href="/legal/aviso-legal/">Aviso legal</a></li><li><a href="/legal/privacidad/">Privacidad</a></li><li><a href="/legal/condiciones/">Condiciones</a></li><li><a href="/legal/cookies/">Cookies</a></li><li><a href="#" data-cookie-settings>Preferencias de cookies</a></li><li><a href="/quienes-somos/#contacto">Contacto</a></li></ul></div>' + s[j:]
i = s.index('<dialog class="legal" id="legal"'); j = s.index("</dialog>", i) + len("</dialog>\n")
s = s[:i] + s[j:]   # los textos legales pasan a /legal/*

# ---------- ASISTENTE (reglas) ----------
rep('<div class="cz-foot">Asistente con IA. Información educativa, no asesoramiento financiero.</div>',
    '<div class="cz-foot">Asistente de la demo: respuestas preparadas por el equipo. No da recomendaciones de inversión ni promete rentabilidades.</div>')

# ---------- SCRIPTS ----------
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>\n', '<script src="/assets/cz-simulador.js"></script>\n<script src="/assets/cz-asistente-reglas.js"></script>\n')
rep("  var scene3d = null;\n  (function initStage() {\n    if (typeof THREE === \"undefined\") { document.documentElement.classList.add(\"no-webgl\"); return; }",
    "  var scene3d = null;\n  /* Cierre: la escena 3D se difiere. En móvil o con movimiento reducido se muestra una imagen estática (clase .poster)\n     y no se descarga three.js; en escritorio se carga tras el evento load, cuando el navegador está libre. */\n  function initStage() {\n    if (typeof THREE === \"undefined\") { document.documentElement.classList.add(\"no-webgl\"); return; }")
i = s.index("    scene3d = {\n      set: function (name, x, dim) {")
j = s.index("  })();\n", i)
s = s[:j] + """  }
  if (!document.documentElement.classList.contains("poster")) {
    var startStage = function () {
      var t = document.createElement("script");
      t.src = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js";
      t.onload = function () { initStage(); if (scene3d && currentScene) { var p = currentScene.split("|"); scene3d.set(p[0], parseFloat(p[1]), parseFloat(p[2])); } };
      t.onerror = function () { document.documentElement.classList.add("poster"); };
      document.head.appendChild(t);
    };
    var idle = function () { ("requestIdleCallback" in window) ? requestIdleCallback(startStage, { timeout: 2500 }) : setTimeout(startStage, 1200); };
    if (document.readyState === "complete") idle(); else addEventListener("load", idle);
  }
""" + s[j + len("  })();\n"):]
rep("""    var heroH1 = document.querySelector(".hero h1");
    var heroWords = splitWords(heroH1);
    var tl = gsap.timeline({ delay: 0.15 });
    tl.from(heroWords, { yPercent: 115, rotateX: -85, opacity: 0, duration: 1.2, ease: "expo.out", stagger: 0.055 })
      .from(".hero-in", { y: 26, opacity: 0, duration: 1, ease: "expo.out", stagger: 0.09 }, 0.35);""",
"""    var heroH1 = document.querySelector(".hero h1");
    var tl = gsap.timeline({ delay: 0.15 });
    /* Cierre: el H1 (elemento LCP) ya no se trocea ni se oculta; solo se desplazan suavemente los textos secundarios */
    tl.from(".hero-in", { y: 18, duration: 0.8, ease: "expo.out", stagger: 0.06 }, 0);""")
rep("gsap.set(mw, { opacity: 0.14 });", "gsap.set(mw, { opacity: 0.6 }); /* Cierre: 0,6 garantiza contraste ≥ 4,1:1 en todo momento (antes 0,14 → 1,4:1) */")
rep_between("  /* ---------- simulador ---------- */", "  /* ---------- planes: facturación ---------- */",
            "  /* ---------- simulador: módulo compartido /assets/cz-simulador.js ---------- */\n  if (window.CZSim) CZSim.mount(document.querySelector(\"[data-sim-root]\"));\n\n")
rep_between("  /* ---------- aviso ---------- */", "})();\n</script>\n<script>", """  /* ---------- menú móvil ---------- */
  var tog = document.querySelector(".nav-toggle"), menu = document.getElementById("menu");
  if (tog && menu) {
    tog.addEventListener("click", function () { var o = menu.classList.toggle("open"); tog.setAttribute("aria-expanded", String(o)); });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) { menu.classList.remove("open"); tog.setAttribute("aria-expanded", "false"); } });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.classList.contains("open")) { menu.classList.remove("open"); tog.setAttribute("aria-expanded", "false"); tog.focus(); } });
  }
""")
rep_between("  /* ---------- documentos legales y contacto ---------- */", "  /* ---------- asistente ---------- */",
"""  /* Enlaces antiguos a /#aviso, /#privacidad... → páginas legales */
  var legacy = { aviso: "/legal/aviso-legal/", privacidad: "/legal/privacidad/", condiciones: "/legal/condiciones/", cookies: "/legal/cookies/", contacto: "/quienes-somos/#contacto" };
  if (legacy[location.hash.slice(1)]) location.replace(legacy[location.hash.slice(1)]);

""")
# Asistente: sustituye la lógica generativa por las reglas probadas
i = s.index("  /* ---------- asistente ---------- */"); j = s.index("})();\n</script>", i)
s = s[:i] + r"""  /* ---------- asistente (reglas en /assets/cz-asistente-reglas.js) ---------- */
  var CHIPS = ["¿Qué incluye cada plan?", "¿Cómo funciona el simulador?", "¿Qué es diversificar?", "¿Qué acciones me recomendáis comprar?"];
  var btn = document.getElementById("czBtn"), heroCta = document.querySelector(".hero-cta");
  if ("IntersectionObserver" in window && heroCta) {
    new IntersectionObserver(function (es) { btn.classList.toggle("pre", es[0].isIntersecting || es[0].boundingClientRect.top > 0); }).observe(heroCta);
  } else btn.classList.remove("pre");
  var panel = document.getElementById("czChat"), msgs = document.getElementById("czMsgs"), form = document.getElementById("czForm");
  var input = document.getElementById("czInput"), started = false;
  function esc(t) { return t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function fmt(t) {
    var out = [], list = [];
    esc(t).split("\n").forEach(function (line) {
      var l = line.trim(), m = l.match(/^([-*•]|\d+[.)])\s+(.*)/);
      if (m) { list.push("<li>" + m[2] + "</li>"); return; }
      if (list.length) { out.push("<ul>" + list.join("") + "</ul>"); list = []; }
      if (l) out.push("<p>" + l + "</p>");
    });
    if (list.length) out.push("<ul>" + list.join("") + "</ul>");
    return out.join("").replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/\[([^\]]+)\]\(((?:\/|https:\/\/)[^)\s]*)\)/g, function (m0, txt, url) { return '<a href="' + url + '"' + (url.charAt(0) === "/" ? "" : ' target="_blank" rel="noopener"') + ">" + txt + "</a>"; });
  }
  function add(cls, text) {
    var d = document.createElement("div"); d.className = "cz-msg " + cls;
    if (cls.indexOf("bot") > -1) d.innerHTML = fmt(text); else d.textContent = text;
    msgs.appendChild(d); msgs.scrollTop = msgs.scrollHeight; return d;
  }
  function chips() {
    var wrap = document.createElement("div"); wrap.className = "cz-chips";
    CHIPS.forEach(function (q) {
      var c = document.createElement("button"); c.type = "button"; c.className = "cz-chip"; c.textContent = q;
      c.onclick = function () { wrap.remove(); ask(q); };
      wrap.appendChild(c);
    });
    msgs.appendChild(wrap); msgs.scrollTop = msgs.scrollHeight;
  }
  function open() {
    panel.hidden = false; btn.setAttribute("aria-expanded", "true");
    if (!started) {
      started = true;
      add("bot", "Hola, soy el asistente de **CapitalZero**. Te ayudo con dudas sobre la escuela, los planes, el simulador o conceptos como la diversificación. **No recomiendo qué comprar o vender ni prometo rentabilidades.**");
      chips();
    }
    setTimeout(function () { input.focus(); }, 50);
  }
  function close() { panel.hidden = true; btn.setAttribute("aria-expanded", "false"); btn.focus(); }
  btn.onclick = function () { panel.hidden ? open() : close(); };
  document.getElementById("czClose").onclick = close;
  document.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && !panel.hidden) close(); });
  document.querySelectorAll(".js-chat-open").forEach(function (a) { a.addEventListener("click", function (ev) { ev.preventDefault(); open(); }); });
  function ask(q) {
    if (!q.trim()) return;
    add("user", q);
    var r = window.CZAsistente ? CZAsistente.answer(q) : { tipo: "sin_respuesta", texto: "Ahora mismo no puedo responder. Escríbenos desde Contacto." };
    add("bot" + (r.tipo === "rechazada" ? " refusal" : ""), r.texto);
    if (r.tipo === "sin_respuesta") chips();
    if (window.czAnalytics) czAnalytics.track("assistant_question", { resultado: r.tipo, tema: r.tema || r.motivo || "ninguno" });
  }
  form.onsubmit = function (ev) { ev.preventDefault(); var q = input.value; input.value = ""; input.style.height = ""; ask(q); };
  input.addEventListener("keydown", function (ev) { if (ev.key === "Enter" && !ev.shiftKey) { ev.preventDefault(); form.requestSubmit(); } });
  input.addEventListener("input", function () { input.style.height = ""; input.style.height = Math.min(input.scrollHeight, 100) + "px"; });
""" + s[j:]
rep(".cz-msg.note {", ".cz-msg.refusal { border-left: 3px solid var(--gold); }\n.cz-msg a { color: var(--teal); }\n.cz-msg.note {")
open(P, "w", encoding="utf-8").write(s)
print("Home parcheada:", len(s), "bytes")
