"""Parche de cierre de páginas existentes: artículos, Quiénes somos y lección.
Cada sustitución se comprueba; si un texto no aparece, el script se detiene."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://capital-zero.netlify.app"
A = json.load(open(os.path.join(ROOT, "tools", "autores.json"), encoding="utf-8"))
CNMV_REV = "https://www.cnmv.es/webservices/verdocumento/ver?t=%7b0ada4936-561e-4e5b-abde-c2a8802b1eb7%7d"
CNMV_GUIA = "https://www.cnmv.es/webservices/verdocumento/ver?t=%7b3132f541-e560-46eb-9099-92920b0ad6c2%7d"
CNMV_INV = "https://www.cnmv.es/portal/Inversor/Indice"
CNMV_REG = "https://www.cnmv.es/portal/consultas/busqueda-entidades"
ECF = "https://www.bde.es/f/webbe/SES/AnalisisEconomico/Competencis_Financieras/EncuestaCompetencias_2021.pdf"
D = json.load(open(os.path.join(ROOT, "assets", "img", "datos-simulador.json"), encoding="utf-8"))
def es(x): return f"{x:.1f}".replace(".", ",")
def sg(x): return ("+" if x >= 0 else "−") + es(abs(x))

def patch(path, fn):
    p = os.path.join(ROOT, path); s = open(p, encoding="utf-8").read()
    def rep(old, new, count=1):
        nonlocal s
        n = s.count(old)
        if n != count: sys.exit(f"ERROR {path}: esperado {count}, hay {n}: {old[:100]!r}")
        s = s.replace(old, new)
    def sub(pattern, new, flags=re.S):
        nonlocal s
        s2, n = re.subn(pattern, new, s, count=1, flags=flags)
        if n != 1: sys.exit(f"ERROR {path}: patrón no encontrado {pattern[:80]!r}")
        s = s2
    fn(rep, sub)
    common(rep, sub, path)
    open(p, "w", encoding="utf-8").write(s); print("parcheado", path)

def common(rep, sub, path):
    rep('<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MPFWSC4R"></script>\n', "")
    sub(r'(<meta name="viewport"[^>]*>\n)', r'\1<script src="/assets/cz-analytics.js"></script>\n<script src="/cookies.js" defer></script>\n')
    url = "/" + os.path.dirname(path).strip("/") + "/"
    sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{SITE}{url}">')
    sub(r'<nav aria-label="Secciones">\s*<ul>.*?</ul>', '<nav aria-label="Secciones">\n      <ul>\n        <li><a href="/#como-funciona">Cómo funciona</a></li>\n        <li><a href="/simulador/">Simulador</a></li>\n        <li><a href="/planes/">Planes</a></li>\n        <li><a href="/blog/">Blog</a></li>\n        <li><a href="/leccion/">Lección gratis</a></li>\n        <li><a href="/quienes-somos/">Quiénes somos</a></li>\n      </ul>')
    loc = "nav_" + url.strip("/").replace("/", "_")
    rep('<a class="btn btn-sm" href="/#planes">Prueba 30 días gratis</a>', f'<a class="btn btn-sm" href="/prueba/?plan=starter" data-track="cta_trial_click" data-plan="starter" data-cta-location="{loc}">Solicitar prueba</a>')
    sub(r'<footer class="foot">\s*<div class="wrap foot-row">\s*<a class="logo logo-sm" href="/">Capital<span>Zero</span></a>\s*<p>.*?</p>',
        '<footer class="foot">\n  <div class="wrap foot-row">\n    <a class="logo logo-sm" href="/">Capital<span>Zero</span></a>\n    <p><a href="/quienes-somos/">Quiénes somos</a> · <a href="/quienes-somos/#contacto">Contacto</a> · <a href="/legal/aviso-legal/">Aviso legal</a> · <a href="/legal/privacidad/">Privacidad</a> · <a href="/legal/cookies/">Cookies</a> · <a href="#" data-cookie-settings>Preferencias de cookies</a> · © 2026 CapitalZero Escuela de Inversión. Proyecto académico: esta web es un prototipo.</p>')
    rep("<main>", '<main id="contenido">')
    if True:
        sub(r'<body>\n', '<body>\n<a class="skip" href="#contenido" style="position:absolute;left:12px;top:-60px;z-index:100;background:#0f3e66;color:#f4e3d1;padding:10px 16px;border-radius:99px;font-weight:700" onfocus="this.style.top=\'12px\'" onblur="this.style.top=\'-60px\'">Saltar al contenido</a>\n')

def byline(rep, old_tail, key):
    a = A[key]
    rep(old_tail + " · Equipo de CapitalZero</p>", old_tail + f' · <a href="/quienes-somos/#equipo">{a["firma"]}</a></p>')

def author_box(key):
    a = A[key]
    nombre = a["firma"] if a["nombre"].startswith("[PENDIENTE") else a["nombre"]
    bio = "Área del equipo fundador de CapitalZero, proyecto académico del Grado en Business Analytics." if a["bio"].startswith("[PENDIENTE") else a["bio"]
    return f'''      <aside class="note" aria-label="Autoría" style="margin-top:2rem"><p><strong>Escrito por {nombre}</strong> ({a["rol"]}). {bio} Revisión de contenidos: equipo de CapitalZero. Última revisión: 2 de diciembre de 2026.</p></aside>\n'''

CTA_BTN = '''        <a class="btn" href="/#planes">Empieza tus 30 días gratis
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>'''
ARROW = '\n          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>'

# ---------- Diversificación: consideración · «cómo diversificar una cartera de inversión» · CTA simulador ----------
def diversificacion(rep, sub):
    sub(r'<h1([^>]*)>Cómo diversificar tu cartera de inversión</h1>', r'<h1\1>Cómo diversificar una cartera de inversión</h1>')
    rep('<p class="crumbs"><a href="/#blog">Blog</a><span>/</span>Estrategia</p>', '<p class="crumbs"><a href="/blog/">Blog</a><span>/</span>Construir cartera</p>')
    byline(rep, '<p class="byline num fade" style="--d: 600ms"><b>Estrategia</b> · 25 de septiembre de 2026 · 14 min de lectura', "contenidos")
    rep("<p>La diversificación es la única comida gratis en finanzas. Se trata de repartir tu dinero entre diferentes activos para reducir el riesgo sin necesariamente reducir el rendimiento esperado.</p>",
        f"<p>Diversificar es repartir tu dinero entre activos distintos para reducir el riesgo sin renunciar necesariamente a la rentabilidad esperada. Por eso se suele decir, en una frase atribuida al economista Harry Markowitz, que es lo más parecido a una «comida gratis» en finanzas.</p>\n            <p>No es un concepto que se domine por intuición: en la <a href=\"{ECF}\" rel=\"noopener\">Encuesta de Competencias Financieras 2021 del Banco de España</a> (trabajo de campo entre noviembre de 2021 y julio de 2022, publicada en noviembre de 2023), solo el 50 % de las personas de 18 a 34 años respondió bien a la pregunta sobre diversificación del riesgo.</p>")
    sub(r'En 68.{1,8}de los años, sus retornos estarán ±30.{1,8}del promedio\.', 'Si sus rentabilidades siguieran una distribución normal, en torno a 2 de cada 3 años quedarían a menos de 30 puntos del promedio.')
    i0 = '<div class="part" id="ejemplos">'
    sub(r'<div class="part" id="ejemplos">.*?</div>\s*</div>\s*\n\s*<div class="part" id="errores">',
        f'''<div class="part" id="ejemplos">
            <h2>Ejemplos prácticos: tres carteras para probar en el simulador</h2>
            <p>Son las tres carteras de ejemplo del <a href="/simulador/">simulador de CapitalZero</a>, con datos simulados a 24 meses. Sirven para ver el efecto de repartir el riesgo. No son recomendaciones de inversión ni rentabilidades reales.</p>
            <figure style="margin:1.2rem 0">
              <img src="/assets/img/simulador-rentabilidad-vs-peor-caida-tres-carteras.webp" width="1200" height="630" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"
                   alt="Gráfico de barras, datos simulados. Prudente 30/70: {sg(D['prudente']['ret'])} % de rentabilidad y peor caída −{es(abs(D['prudente']['mdd']))} %. Equilibrada 60/40: {sg(D['equilibrada']['ret'])} % y −{es(abs(D['equilibrada']['mdd']))} %. Atrevida 95/5: {sg(D['atrevida']['ret'])} % y −{es(abs(D['atrevida']['mdd']))} %. S&amp;P 500 simulado: {sg(D['indice']['ret'])} % y −{es(abs(D['indice']['mdd']))} %.">
              <figcaption>Más rentabilidad esperada viene con caídas más profundas. Fuente: simulador de CapitalZero (datos simulados).</figcaption>
            </figure>
            <h3>Cartera prudente (30/70)</h3>
            <div class="box box-ex"><p>30 % acciones y 70 % renta fija. En el simulador: {sg(D['prudente']['ret'])} % en 24 meses, con una peor caída de −{es(abs(D['prudente']['mdd']))} %. Crece menos, pero cae poco.</p></div>
            <h3>Cartera equilibrada (60/40)</h3>
            <div class="box box-ex"><p>60 % acciones y 40 % renta fija. En el simulador: {sg(D['equilibrada']['ret'])} % y peor caída de −{es(abs(D['equilibrada']['mdd']))} %. Es el reparto clásico para entender el equilibrio entre riesgo y rentabilidad.</p></div>
            <h3>Cartera atrevida (95/5, concentrada en tecnología)</h3>
            <div class="box box-ex"><p>95 % acciones, casi todas de un mismo sector. En el simulador: {sg(D['atrevida']['ret'])} %, pero con una peor caída de −{es(abs(D['atrevida']['mdd']))} %, peor que la del índice (−{es(abs(D['indice']['mdd']))} %). Así se ve la <em>falsa diversificación</em>: muchas posiciones que se mueven a la vez.</p></div>
        </div>

        <div class="part" id="errores">''')
    rep('''      <section class="art-cta" aria-labelledby="cta-title">
        <h2 id="cta-title">Ahora, practícalo</h2>
        <p>En CapitalZero aplicas lo que acabas de leer en un simulador con empresas reales y dinero virtual, y comparas tu cartera con el S&amp;P 500. Los primeros 30 días son gratis.</p>
''' + CTA_BTN, f'''      <p>Para ampliar con fuentes oficiales, la CNMV tiene <a href="{CNMV_INV}" rel="noopener">guías y fichas para el inversor</a> sobre productos, riesgos y diversificación.</p>
{author_box("contenidos")}      <section class="art-cta" aria-labelledby="cta-title">
        <h2 id="cta-title">Ahora, compara las tres carteras</h2>
        <p>Abre el simulador y mira cómo cambian la rentabilidad y la peor caída al repartir el riesgo. Es gratis y usa dinero virtual.</p>
        <a class="btn" href="/simulador/" data-track="cta_simulator_click" data-plan="sin_plan" data-cta-location="articulo_diversificacion">Probar el simulador{ARROW}''')

# ---------- Balance: consideración · «cómo analizar el balance de una empresa» · CTA prueba Pro ----------
def balance(rep, sub):
    rep('<p class="crumbs"><a href="/#blog">Blog</a><span>/</span>Análisis</p>', '<p class="crumbs"><a href="/blog/">Blog</a><span>/</span>Analizar empresas</p>')
    byline(rep, '<p class="byline num fade" style="--d: 600ms"><b>Análisis</b> · 28 de septiembre de 2026 · 12 min de lectura', "web_seo")
    sub(r'(<p>Imaginemos que analizamos el balance de una empresa de tecnología \(datos ficticios pero realistas\):</p>)',
        r'''\1
            <figure style="margin:1.2rem 0">
              <img src="/assets/img/balance-empresa-ejemplo-activo-pasivo-patrimonio-neto.webp" width="1200" height="690" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"
                   alt="Balance de una empresa ficticia en dos barras de 160 millones de euros. Activo: 110 M€ no corriente y 50 M€ corriente. Pasivo y patrimonio neto: 90 M€ de patrimonio neto, 45 M€ de pasivo no corriente y 25 M€ de pasivo corriente. Ratios: liquidez 2,0, endeudamiento 0,78 y solvencia 2,29.">
              <figcaption>El balance siempre cuadra: lo que la empresa tiene (activo) es igual a lo que debe (pasivo) más lo que es de sus dueños (patrimonio neto). Datos ficticios del ejemplo.</figcaption>
            </figure>''')
    rep('''      <section class="art-cta" aria-labelledby="cta-title">
        <h2 id="cta-title">Ahora, practícalo</h2>
        <p>En CapitalZero aplicas lo que acabas de leer en un simulador con empresas reales y dinero virtual, y comparas tu cartera con el S&amp;P 500. Los primeros 30 días son gratis.</p>
''' + CTA_BTN, f'''      <p>Las cuentas anuales de las empresas cotizadas españolas son públicas: puedes consultarlas en la web de la CNMV. Para empezar, sus <a href="{CNMV_INV}" rel="noopener">guías para el inversor</a> explican cómo leer la información financiera.</p>
{author_box("web_seo")}      <section class="art-cta" aria-labelledby="cta-title">
        <h2 id="cta-title">Analiza empresas reales, sin arriesgar dinero</h2>
        <p>En el plan Pro analizas balances de empresas cotizadas con más de 50 cursos y lo pones a prueba en el simulador. Solicita 30 días de prueba (demo académica: no se cobra nada).</p>
        <a class="btn" href="/prueba/?plan=pro" data-track="cta_trial_click" data-plan="pro" data-cta-location="articulo_balance">Solicitar prueba Pro{ARROW}''')

# ---------- Buffett: descubrimiento · «lecciones de Warren Buffett» · CTA lección gratuita ----------
def buffett(rep, sub):
    rep('<p class="crumbs"><a href="/#blog">Blog</a><span>/</span>Grandes inversores</p>', '<p class="crumbs"><a href="/blog/">Blog</a><span>/</span>Mentalidad del inversor</p>')
    byline(rep, '<p class="byline num fade" style="--d: 600ms"><b>Grandes inversores</b> · 22 de septiembre de 2026 · 15 min de lectura', "estrategia")
    rep("Es ampliamente considerado el mejor inversor del mundo y probablemente el más rico que ha llegado ahí mediante inversión de valores.",
        "Es uno de los inversores más conocidos del mundo y presidió Berkshire Hathaway durante décadas. A finales de 2025 dejó el cargo de consejero delegado, que asumió Greg Abel.")
    rep("«Es lejos mejor comprar una empresa maravillosa a un precio justo que una empresa mediocre a un precio maravilloso.»",
        "«Es mucho mejor comprar una empresa maravillosa a un precio justo que una empresa normal a un precio maravilloso.» <small>(Carta a los accionistas de Berkshire Hathaway de 1989; traducción propia)</small>")
    rep("Buffett compra empresas para «siempre». Su cartera es muy estable. En 2024, sus principales posiciones siguen siendo Coca-Cola (desde 1988) y American Express (desde 1991).",
        "Buffett habla de mantener las buenas empresas «para siempre». Berkshire compró Coca-Cola en 1988 y empezó a invertir en American Express a principios de los noventa, y décadas después las seguía manteniendo.")
    for n, t in [(1, "La mejor inversión es en ti mismo"), (2, "No inviertas en lo que no entiendes"), (3, "Paciencia es poder"), (4, "Calidad es más importante que cantidad"),
                 (5, "Sigue la tendencia de las ganancias"), (6, "Los ciclos existen, pero el valor es eterno"), (7, "Compra empresas con ventajas competitivas duraderas"),
                 (8, "La gestión importa, mucho"), (9, "El efectivo es una opción call sobre el futuro"), (10, "Piensa como empresario, no como especulador")]:
        rep(f"<h3>Lección {n}: «{t}»</h3>", f"<h3>Lección {n}: {t}</h3>")
    rep("Si compraste Apple en 2016 y la vendiste en 2017 por «poco rendimiento», te perdiste una subida de más del 500 %. La paciencia es ingrediente necesario.",
        "Berkshire empezó a comprar Apple en 2016. Quien hubiera vendido al año siguiente por «poco rendimiento» se habría perdido buena parte de la subida posterior. Eso no garantiza que esperar funcione siempre: la paciencia sirve cuando el análisis del negocio es bueno.")
    sub(r'(<div class="part" id="lecciones">\s*<h2>[^<]*</h2>)', r'\1\n            <p class="note">Los títulos de las lecciones resumen ideas de Buffett con nuestras palabras: <strong>no son citas literales</strong>. Las citas entre comillas indican su fuente.</p>')
    rep('''      <section class="art-cta" aria-labelledby="cta-title">
        <h2 id="cta-title">Ahora, practícalo</h2>
        <p>En CapitalZero aplicas lo que acabas de leer en un simulador con empresas reales y dinero virtual, y comparas tu cartera con el S&amp;P 500. Los primeros 30 días son gratis.</p>
''' + CTA_BTN, f'''      <p>Una advertencia útil: en redes abundan las cuentas que prometen «invertir como Buffett». La CNMV revisó en 2026 unos 100 perfiles de finfluencers y detectó que alrededor de un 10 % incumplía las normas sobre recomendaciones o podía estar asesorando sin autorización (<a href="{CNMV_REV}" rel="noopener">nota de prensa del 9 de abril de 2026</a>). También publicó una <a href="{CNMV_GUIA}" rel="noopener">guía para relacionarse con finfluencers con más seguridad</a>.</p>
{author_box("estrategia")}      <section class="art-cta" aria-labelledby="cta-title">
        <h2 id="cta-title">Empieza por la lección de 10 minutos</h2>
        <p>Antes de pensar como Buffett, aprende la cifra que decide si aguantas una inversión: la peor caída. Es gratis y no necesitas registrarte.</p>
        <a class="btn" href="/leccion/" data-track="cta_lesson_click" data-plan="sin_plan" data-cta-location="articulo_buffett">Hacer la lección gratis{ARROW}''')

# ---------- Quiénes somos: datos verificados ----------
def quienes(rep, sub):
    rep('''<div><span class="stat num">19&nbsp;%</span><p>de los adultos en España responde bien a las tres preguntas financieras básicas (inflación, interés compuesto y diversificación).</p><span class="src">Banco de España y CNMV, Encuesta de Competencias Financieras 2021</span></div>''',
        f'''<div><span class="stat num">50&nbsp;%</span><p>de las personas de 18 a 34 años en España responde bien a la pregunta sobre diversificación del riesgo, y solo el 44 % a la de interés compuesto.</p><span class="src"><a href="{ECF}" rel="noopener">Banco de España, Encuesta de Competencias Financieras 2021</a> (trabajo de campo de noviembre de 2021 a julio de 2022, publicada en noviembre de 2023)</span></div>''')
    rep('''<div><span class="stat num">42&nbsp;%</span><p>de los jóvenes de 18 a 30 años tiene un interés muy alto en invertir, pero solo 1 de cada 10 cree que sabe mucho de inversión.</p><span class="src">Banco Santander, encuesta a jóvenes, octubre de 2026</span></div>''',
        '''<div><span class="stat num">42&nbsp;%</span><p>de los jóvenes de 18 a 30 años consultados tiene un interés muy alto en invertir, pero solo el 12 % cree que sus conocimientos son muy altos.</p><span class="src">Banco Santander, estudio exploratorio, octubre de 2026 (nota de prensa; no publica el tamaño de la muestra)</span></div>''')
    rep('''<div><span class="stat num">10&nbsp;%</span><p>de unos 100 perfiles de finfluencers revisados por la CNMV incumplía la normativa o podía estar asesorando sin autorización.</p><span class="src">CNMV, revisión de perfiles en redes, abril de 2026</span></div>''',
        f'''<div><span class="stat num">10&nbsp;%</span><p>de unos 100 perfiles de finfluencers revisados por la CNMV incumplía las normas sobre recomendaciones o podía estar asesorando sin autorización.</p><span class="src"><a href="{CNMV_REV}" rel="noopener">CNMV, nota de prensa del 9 de abril de 2026</a></span></div>''')
    rep('<a class="btn btn-ghost" href="/#planes">Ver planes</a>', '<a class="btn btn-ghost" href="/planes/">Ver planes</a>')

# ---------- Lección: descubrimiento → CTA prueba ----------
def leccion(rep, sub):
    rep('''<a class="btn" href="/#planes">Empieza tus 30 días gratis''', '''<a class="btn" href="/prueba/?plan=starter" data-track="cta_trial_click" data-plan="starter" data-cta-location="leccion">Solicita tus 30 días gratis''')

for path, fn in [("blog/diversificacion/index.html", diversificacion), ("blog/balance/index.html", balance), ("blog/buffett/index.html", buffett),
                 ("quienes-somos/index.html", quienes), ("leccion/index.html", leccion)]:
    patch(path, fn)
