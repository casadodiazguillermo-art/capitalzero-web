"""Pone los nombres reales del equipo (tools/autores.json) en firmas, cajas de autoría,
JSON-LD de los artículos, tarjetas del blog y sección Equipo de Quiénes somos.
Idempotente: reconoce tanto la firma genérica por área como un nombre ya aplicado."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(os.path.join(ROOT, "tools", "autores.json"), encoding="utf-8"))
SITE = "https://capital-zero.netlify.app"
GENERICA = {"estrategia": "Equipo de Estrategia de CapitalZero", "web_seo": "Equipo de Web y SEO de CapitalZero",
            "contenidos": "Equipo de Contenidos de CapitalZero", "medios": "Equipo de Medios y analítica de CapitalZero"}
ART = {"blog/buffett/index.html": "estrategia", "blog/balance/index.html": "web_seo", "blog/diversificacion/index.html": "contenidos"}

def alias(k):  # textos que pueden ocupar el lugar de la firma
    return [GENERICA[k], A[k]["nombre"]]

def check(n, what, path):
    if n != 1: sys.exit(f"ERROR {path}: {what} encontrado {n} veces")

for path, k in ART.items():
    p = os.path.join(ROOT, path); s = open(p, encoding="utf-8").read(); a = A[k]
    alt = "|".join(re.escape(x) for x in alias(k))
    s, n = re.subn(rf'(<a href="/quienes-somos/#equipo">)(?:{alt})(</a></p>)', rf'\g<1>{a["nombre"]}\2', s); check(n, "firma", path)
    s, n = re.subn(rf'<strong>Escrito por (?:{alt})</strong> \([^)]*\)\. [^<]*?Revisión de contenidos',
                   f'<strong>Escrito por {a["nombre"]}</strong> ({a["rol"]}). {a["bio"]} Revisión de contenidos', s); check(n, "caja de autoría", path)
    autor = json.dumps({"@type": "Person", "name": a["nombre"], "jobTitle": a["rol"],
                        "affiliation": {"@type": "EducationalOrganization", "name": "CapitalZero Escuela de Inversión", "url": SITE + "/"}}, ensure_ascii=False)
    s, n = re.subn(r'"author": \{"@type": "(?:EducationalOrganization|Person)".*?\}\}?(?=, "publisher")', '"author": ' + autor, s); check(n, "author JSON-LD", path)
    if k == "contenidos":
        s = s.replace('"headline": "Cómo diversificar tu cartera de inversión"', '"headline": "Cómo diversificar una cartera de inversión"')
    open(p, "w", encoding="utf-8").write(s); print("autoría", path)

p = os.path.join(ROOT, "blog/index.html"); s = open(p, encoding="utf-8").read()
for k in ART.values():
    alt = "|".join(re.escape(x) for x in alias(k))
    s, n = re.subn(rf'( min · )(?:{alt})(</p>)', rf'\g<1>{A[k]["nombre"]}\2', s); check(n, "tarjeta " + k, "blog/index.html")
open(p, "w", encoding="utf-8").write(s); print("autoría blog/index.html")

p = os.path.join(ROOT, "quienes-somos/index.html"); s = open(p, encoding="utf-8").read()
DESC = {"estrategia": "Propuesta de valor, planes y alianzas con escuelas y universidades.",
        "web_seo": "Producto digital, simulador y experiencia de aprendizaje.",
        "contenidos": "Lecciones, blog, vídeos cortos y comunidad.",
        "medios": "Campañas, medición y mejora continua del embudo."}
items = "\n".join(f'    <li><b>{A[k]["nombre"]}</b><span>{A[k]["rol"]}. {DESC[k]}</span></li>' for k in ["estrategia", "web_seo", "contenidos", "medios"])
s, n = re.subn(r'(<ul class="team">\n).*?(\n  </ul>)', lambda m: m.group(1) + items + m.group(2), s, flags=re.S); check(n, "lista del equipo", "quienes-somos")
s, n = re.subn(r'<p>CapitalZero lo fundan cuatro socios[^<]*</p>',
               '<p>CapitalZero lo fundan cuatro socios, estudiantes del Grado en Business Analytics de UNIE Universidad. Cada uno lleva un área:</p>', s); check(n, "intro del equipo", "quienes-somos")
open(p, "w", encoding="utf-8").write(s); print("autoría quienes-somos/index.html")
