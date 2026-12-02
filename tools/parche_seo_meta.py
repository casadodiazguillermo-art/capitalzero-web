"""Optimización SEO aplicada el 02/12/2026: meta descriptions de 155 caracteres como máximo
(antes 162-176, se cortaban en el resultado de búsqueda) y keyword principal al inicio.
Cambia meta description, og:description y la description del JSON-LD. Idempotente.
También actualiza tools/generar_paginas.py para que las páginas generadas no vuelvan atrás."""
import html, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = {
 "blog/balance/index.html": ("Aprende a analizar el balance de una empresa: activo, pasivo y patrimonio neto, los 4 ratios financieros clave (liquidez, endeudamiento, solvencia y ROE) y un ejemplo resuelto.",
   "Cómo analizar el balance de una empresa: activo, pasivo y patrimonio neto, los 4 ratios clave (liquidez, deuda, solvencia y ROE) y un ejemplo resuelto."),
 "blog/buffett/index.html": ("Las 10 lecciones de inversión de Warren Buffett explicadas para principiantes: value investing, margen de seguridad y qué enseñan Coca-Cola, American Express y Apple.",
   "Las 10 lecciones de Warren Buffett para principiantes: value investing, margen de seguridad y qué enseñan Coca-Cola, American Express y Apple."),
 "blog/diversificacion/index.html": ("Qué es la diversificación, qué riesgo elimina y cuál no, los 5 tipos de diversificación y 3 carteras de ejemplo para practicar en el simulador sin arriesgar dinero.",
   "Cómo diversificar una cartera de inversión: qué riesgo elimina y cuál no, los 5 tipos de diversificación y 3 carteras para practicar con dinero virtual."),
 "leccion/index.html": ("Lección gratis y sin registro: qué es la peor caída (drawdown) de una inversión, cómo se calcula y por qué decide si aguantas. Con pregunta y calculadora para practicar.",
   "Lección gratis y sin registro: qué es la peor caída (drawdown), cómo se calcula y por qué decide si aguantas. Con pregunta y calculadora para practicar."),
 "quienes-somos/index.html": ("Conoce a CapitalZero: la escuela de inversión para jóvenes que enseña a invertir a largo plazo practicando con dinero virtual. Misión, valores, equipo y contacto.",
   "Conoce CapitalZero, la escuela de inversión para jóvenes que enseña a invertir a largo plazo con dinero virtual. Misión, valores, equipo y contacto."),
 "simulador/index.html": ("Prueba gratis un simulador de bolsa con dinero virtual: compara tres carteras de ejemplo con el S&P 500 y mira su rentabilidad junto a su peor caída. Datos simulados.",
   "Simulador de bolsa con dinero virtual: compara tres carteras de ejemplo con el S&P 500 y mira su rentabilidad junto a su peor caída. Datos simulados."),
 "blog/index.html": ("Artículos para aprender a invertir desde cero: diversificación, análisis de balances y lecciones de grandes inversores, explicados con ejemplos y sin recomendaciones.",
   "Artículos para aprender a invertir desde cero: diversificación, balances y lecciones de grandes inversores, con ejemplos y sin recomendaciones."),
}
gen = os.path.join(ROOT, "tools/generar_paginas.py"); g = open(gen, encoding="utf-8").read()
for path, (old, new) in C.items():
    if len(new) > 155: sys.exit(f"ERROR {path}: {len(new)} caracteres")
    p = os.path.join(ROOT, path); s = open(p, encoding="utf-8").read()
    n = 0
    for o, nw in ((old, new), (html.escape(old, quote=True), html.escape(new, quote=True))):
        if o != nw or o in s:
            n += s.count(o); s = s.replace(o, nw)
    if n == 0 and html.escape(new, quote=True) not in s and new not in s: sys.exit(f"ERROR {path}: descripción no encontrada")
    open(p, "w", encoding="utf-8").write(s)
    g = g.replace(old, new)
    print(f"{path}: {len(old)} → {len(new)} caracteres ({n} sustituciones)")
open(gen, "w", encoding="utf-8").write(g)

# Title de la lección: la keyword del keyword map («peor caída») no estaba en el title.
p = os.path.join(ROOT, "leccion/index.html"); s = open(p, encoding="utf-8").read()
s = s.replace("<title>Qué es el drawdown: lección gratis · CapitalZero</title>", "<title>Peor caída (drawdown): lección gratis · CapitalZero</title>")
if "<title>Peor caída (drawdown): lección gratis · CapitalZero</title>" not in s: sys.exit("ERROR leccion: title")
open(p, "w", encoding="utf-8").write(s); print("leccion/index.html: title con la keyword «peor caída»")
