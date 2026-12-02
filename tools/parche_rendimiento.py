"""Parche de rendimiento de la Home: scripts diferidos y fuentes sin bloqueo de render (LCP)."""
import sys
P = "index.html"; s = open(P, encoding="utf-8").read()
def rep(old, new):
    global s
    if s.count(old) != 1: sys.exit(f"ERROR: {s.count(old)} apariciones de {old[:80]!r}")
    s = s.replace(old, new)
FONTS = "https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..900&family=IBM+Plex+Mono:wght@400;500&display=swap"
rep('<script src="/assets/cz-analytics.js"></script>\n<script src="/cookies.js" defer></script>', '<script src="/assets/cz-analytics.js" defer></script>\n<script src="/cookies.js" defer></script>')
rep(f'<link href="{FONTS}" rel="stylesheet">', f'<link rel="preload" as="style" href="{FONTS}" onload="this.onload=null;this.rel=\'stylesheet\'">\n<noscript><link href="{FONTS}" rel="stylesheet"></noscript>')
rep('<script src="/assets/cz-simulador.js"></script>\n<script src="/assets/cz-asistente-reglas.js"></script>\n<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>\n<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>\n<script>\n(function () {',
    '<script src="/assets/cz-simulador.js" defer></script>\n<script src="/assets/cz-asistente-reglas.js" defer></script>\n<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" defer></script>\n<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js" defer></script>\n<script>\n/* Cierre: se ejecuta tras los scripts diferidos (DOMContentLoaded) para no bloquear el primer pintado */\ndocument.addEventListener("DOMContentLoaded", function () {')
# Cierre de los dos bloques en línea
i = s.index('document.addEventListener("DOMContentLoaded", function () {')
j = s.index("})();\n</script>\n<script>\n(function () {", i)
s = s[:j] + "});\n</script>\n<script>\ndocument.addEventListener(\"DOMContentLoaded\", function () {" + s[j + len("})();\n</script>\n<script>\n(function () {"):]
k = s.index('document.addEventListener("DOMContentLoaded", function () {', j)
m = s.index("})();\n</script>", k)
s = s[:m] + "});\n</script>" + s[m + len("})();\n</script>"):]
open(P, "w", encoding="utf-8").write(s); print("ok")
