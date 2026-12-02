"""Sustituye Google Fonts por las fuentes autoalojadas en artículos, Quiénes somos y lección.
Idempotente: si la página ya usa /assets/fonts/fuentes.css, no hace nada."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GF = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
      '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
      '<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,100..900;1,62..125,100..900&display=swap" rel="stylesheet">\n')
NUEVO = ('<link rel="preload" href="/assets/fonts/archivo-300-900-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
         '<link rel="stylesheet" href="/assets/fonts/fuentes.css">\n')
for path in ["blog/balance/index.html", "blog/buffett/index.html", "blog/diversificacion/index.html", "quienes-somos/index.html", "leccion/index.html"]:
    p = os.path.join(ROOT, path); s = open(p, encoding="utf-8").read()
    if "/assets/fonts/fuentes.css" in s and "fonts.googleapis" not in s:
        print("ya aplicado", path); continue
    if s.count(GF) != 1: sys.exit(f"ERROR {path}: bloque de Google Fonts no encontrado")
    s = s.replace(GF, NUEVO)
    open(p, "w", encoding="utf-8").write(s); print("fuentes", path)
