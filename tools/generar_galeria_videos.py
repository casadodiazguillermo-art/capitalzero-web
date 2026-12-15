"""Genera entregables/videos/index.html: galería con los 16 vídeos verticales del proyecto.
Uso: python3 tools/generar_galeria_videos.py   (las portadas están en entregables/videos/portadas/)"""
import html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "entregables", "videos", "index.html")
# id, archivo, título, duración, gancho o idea, función, CTA en pantalla, destacado
TIKTOK = [
 ("T2", "tk2-invertir-no-es-apostar", "Invertir no es apostar", "26 s", "«Si estás invirtiendo a lo loco o haciendo caso a gurús, no estás invirtiendo, estás apostando.»", "Alcance y posicionamiento", "Prueba 30 días gratis", True),
 ("T1", "tk1-cansado-de-gurus", "Cansado de los gurús", "26 s", "Hacer caso a quien habla de muchísimo dinero y perder un 30 % en una semana. «Lo importante es cómo levantarse.»", "Alcance y confianza", "Prueba 30 días gratis", True),
 ("T5", "tk5-amigos-hablan-de-inversiones", "Tus amigos hablan de inversiones", "21 s", "Todos hablan de inversiones y tú no sabes qué decir. «Es normal.»", "Alcance e identificación", "Prueba 30 días gratis", True),
 ("T7", "tk7-error-de-lectura", "No es mala suerte", "23 s", "Crees que va a subir, entras y baja. «No es mala suerte, es un error de lectura.»", "Alcance", "Prueba 30 días gratis", False),
 ("T3", "tk3-amigo-30-por-ciento", "Mi amigo ha ganado un 30 %", "23 s", "Un amigo te enseña que ha ganado un 30 %: «¿tú también quieres?».", "Alcance (prueba de gancho)", "Prueba 30 días gratis", False),
 ("T4", "tk4-mas-pobre-mas-rico", "Más pobre y más rico", "25 s", "«Te estás haciendo más pobre y el rico más rico.»", "Alcance (prueba de gancho)", "Prueba 30 días gratis", False),
 ("T6", "tk6-leer-graficos", "Leer gráficos", "22 s", "«¿Quieres leer gráficos como un profesional […] o simplemente saber cómo funciona el mercado?»", "Alcance (prueba de gancho)", "Prueba 30 días gratis", False),
 ("T8", "tk8-independizarte", "¿Quieres independizarte?", "21 s", "Independizarse o tener un dinero extra como motivación para aprender.", "Alcance (prueba de gancho)", "Prueba 30 días gratis", False),
]
GENERADOS = [
 ("V1", "v1-caida-de-mercado", "La caída del mercado", "15 s", "La cartera sube, el mercado cae: «¿Venderías en pánico o aguantarías?».", "Alcance y solicitud", "Prueba 30 días gratis", True),
 ("V2", "v2-balance-en-pizarra", "El balance en 30 segundos", "30 s", "Activo, pasivo y patrimonio neto dibujados en una pizarra, con el ratio de deuda.", "Tráfico a la lección", "Empieza la lección gratis", True),
 ("V3", "galton-riesgo", "¿Dónde caerá tu inversión?", "14 s", "Cada bolita rebota al azar, pero juntas forman una campana: «Diversificar es no jugártelo a una bolita».", "Alcance educativo", "Prueba 30 días gratis", False),
 ("P4·v", "p4-tres-carteras", "Tres carteras, tres caídas", "15 s", "Versión en vídeo de P4: la cartera que más sube es la que más cae (datos simulados).", "Tráfico al simulador", "Prueba el simulador", False),
 ("P6·v", "p6-30-dias-gratis", "30 días gratis", "14 s", "Versión en vídeo de la story P6: simulador, planes y primer mes gratis.", "Conversión", "Prueba 30 días gratis", False),
 ("R1", "reel-web", "Recorrido por la web", "14 s", "Aprende, practica y compárate: la web en seis pantallas.", "Consideración", "Prueba 30 días gratis", False),
 ("R2", "reel-app", "Recorrido por la app", "15 s", "Lecciones de 5 minutos, retos y cartera virtual en el prototipo de la app.", "Consideración", "Empieza tu ruta hoy", False),
 ("R3", "reel-web-app", "Aprende en la web, practica en la app", "12 s", "Resumen de la web y del prototipo de la app.", "Consideración", "Prueba 30 días gratis", False),
]
def card(v, carpeta):
    i, f, t, d, g, fn, cta, top = v
    e = html.escape
    return f"""<article class="v" id="{f}"><video controls playsinline preload="none" poster="portadas/{f}.webp" aria-label="{e(t)}, vídeo de {d}"><source src="{carpeta}/{f}.mp4" type="video/mp4"></video>
<h3><span>{i}</span> {e(t)}</h3><p class="m">{d}{' · destacado en el portfolio' if top else ''}</p><p>{e(g)}</p><p><b>Función:</b> {e(fn)}<br><b>CTA:</b> {e(cta)}</p></article>"""
CSS = """:root{--bg:#06182a;--card:#0c2338;--ink:#f4e3d1;--mute:#b9c3cc;--teal:#4cc7da;--line:#28415a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Archivo,system-ui,sans-serif}
main{max-width:1200px;margin:0 auto;padding:24px 16px 64px}a{color:var(--teal)}nav{font-size:14px;margin-bottom:20px}
h1{font-size:2.3rem;font-stretch:75%;line-height:1.05;margin:0 0 10px}h2{font-stretch:80%;margin:44px 0 6px}.lede{max-width:70ch;color:var(--mute);margin:0 0 8px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:20px;margin-top:18px}
.v{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px;font-size:14.5px}.v p{margin:6px 0}
.v video{width:100%;aspect-ratio:9/16;background:#000;border-radius:8px;display:block}.v h3{margin:12px 0 0;font-size:1.05rem;line-height:1.25}
.v h3 span{font-family:'IBM Plex Mono',monospace;font-size:.8rem;color:var(--teal);margin-right:4px}.m{color:var(--mute);font-size:13px}"""
page = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Vídeos cortos · CapitalZero</title><link rel="stylesheet" href="/assets/fonts/fuentes.css"><style>{CSS}</style></head>
<body><main><nav><a href="/entregables/html/">← Índice de entregables</a> · <a href="/entregables/html/05_contenidos_y_social.html">Contenidos y redes</a> · <a href="/">Web de CapitalZero</a></nav>
<h1>16 vídeos cortos terminados</h1>
<p class="lede">Todos son verticales (9:16), duran entre 12 y 30 segundos y acaban con una llamada a la acción hacia capital-zero.netlify.app. Formación, no asesoramiento: las demostraciones usan dinero virtual y datos simulados.</p>
<h2>De nuestra página de TikTok</h2>
<p class="lede">Una persona habla a cámara, con subtítulos, y al final se enseñan la web y el prototipo de la app.</p>
<div class="g">{''.join(card(v, 'tiktok') for v in TIKTOK)}</div>
<h2>Animaciones de marca</h2>
<p class="lede">Creadas con ayuda de inteligencia artificial y voz sintética, con la tipografía y los colores de la marca.</p>
<div class="g">{''.join(card(v, 'generados') for v in GENERADOS)}</div>
<p class="lede" style="margin-top:36px">La app que aparece en varios vídeos es un prototipo educativo independiente de esta web: practica con 10.000 € virtuales y escenarios ficticios.</p>
</main></body></html>
"""
open(OUT, "w", encoding="utf-8", newline="\n").write(page)
faltan = [f for c, l in (("tiktok", TIKTOK), ("generados", GENERADOS)) for _, f, *_ in l if not all(os.path.exists(os.path.join(os.path.dirname(OUT), p)) for p in (f"{c}/{f}.mp4", f"portadas/{f}.webp"))]
print(len(TIKTOK) + len(GENERADOS), "vídeos; faltan archivos:", faltan or "ninguno")
