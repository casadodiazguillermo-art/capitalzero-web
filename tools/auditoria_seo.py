"""Auditoría SEO on-page antes/después, reproducible.
ANTES: HTML de la web publicada guardado el 02/12/2026 (entregables/evidencias/partida/html/*.txt).
DESPUÉS: HTML de la rama cierre-proyecto.
Salida: entregables/evidencias/seo/auditoria_seo.json y una tabla Markdown por la salida estándar."""
import json, os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PART = os.path.join(ROOT, "entregables/evidencias/partida/html")
PAGES = [  # ruta, archivo antes (None = 404 publicado), keyword objetivo (keyword map, pendiente de volúmenes)
    ("/", "index.html.txt", "cómo empezar a invertir"),
    ("/simulador/", None, "simulador de bolsa"),
    ("/blog/", None, "aprender a invertir"),
    ("/blog/diversificacion/", "blog_diversificacion_.html.txt", "cómo diversificar una cartera de inversión"),
    ("/blog/balance/", "blog_balance_.html.txt", "cómo analizar el balance de una empresa"),
    ("/blog/buffett/", "blog_buffett_.html.txt", "lecciones de warren buffett"),
    ("/leccion/", "leccion_.txt", "peor caída"),
    ("/planes/", None, "planes"),
    ("/prueba/", None, "prueba gratuita"),
    ("/quienes-somos/", "quienes-somos_.html.txt", "capitalzero"),
]
def norm(t): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()
def deacc(t): return t.lower().translate(str.maketrans("áéíóúü", "aeiouu"))
def audit(s, kw, route):
    g = lambda p: (re.search(p, s, re.S | re.I) or [None, None])[1]
    title = norm(g(r"<title>(.*?)</title>") or ""); desc = html.unescape(g(r'<meta name="description" content="([^"]*)"') or "")
    h1 = [norm(x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", s, re.S)]
    imgs = re.findall(r"<img\b[^>]*>", s); sin_alt = [i for i in imgs if not re.search(r'\balt="[^"]+"', i) and 'aria-hidden="true"' not in i]
    canon = g(r'<link rel="canonical" href="([^"]*)"') or ""
    ogurl = g(r'<meta property="og:url" content="([^"]*)"') or ""
    ld = re.findall(r'"@type":\s*"([A-Za-z]+)"', " ".join(re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)))
    internos = sorted(set(h.split("#")[0].split("?")[0] for h in re.findall(r'href="(/[^"]*)"', s) if not h.startswith("//")))
    rotos = [h for h in internos if h and not os.path.exists(os.path.join(ROOT, h.strip("/"), "index.html")) and not os.path.isfile(os.path.join(ROOT, h.strip("/"))) and h != "/"]
    STOP = {"de", "la", "el", "una", "un", "a", "en", "y", "como", "con"}
    toks = [t[:5] for t in re.findall(r"\w+", deacc(kw)) if t not in STOP]
    def tiene(txt):  # todas las palabras con contenido de la keyword (raíz de 5 letras) aparecen en el texto
        pal = re.findall(r"\w+", deacc(txt)); return all(any(w.startswith(t) for w in pal) for t in toks)
    return {"title": title, "description": desc, "title_len": len(title), "description_len": len(desc), "h1": h1, "h1_n": len(h1),
            "kw_en_title": tiene(title), "kw_en_h1": any(tiene(x) for x in h1), "kw_en_desc": tiene(desc),
            "canonical": canon, "og_url": ogurl, "img": len(imgs), "img_sin_alt": len(sin_alt), "jsonld": sorted(set(ld)),
            "enlaces_internos": len(internos), "enlaces_internos_a_404_en_la_rama": rotos,
            "gtm": "GTM-MPFWSC4R" in s, "google_fonts": "fonts.googleapis.com" in s}
out = []
for route, antes, kw in PAGES:
    a = audit(open(os.path.join(PART, antes), encoding="utf-8").read(), kw, route) if antes else None
    d = audit(open(os.path.join(ROOT, route.strip("/"), "index.html") if route != "/" else os.path.join(ROOT, "index.html"), encoding="utf-8").read(), kw, route)
    out.append({"ruta": route, "keyword": kw, "antes": a, "despues": d})
os.makedirs(os.path.join(ROOT, "entregables/evidencias/seo"), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, "entregables/evidencias/seo/auditoria_seo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
si = lambda b: "sí" if b else "no"
print("Criterio «KW en …»: todas las palabras con contenido de la keyword (raíz de 5 letras, sin artículos ni preposiciones) aparecen en el texto.\n")
print("| Ruta | Keyword objetivo | Title (caracteres) antes → después | KW en title | KW en H1 | Meta description (caracteres) | H1 | Canonical | Img sin alt | JSON-LD | GTM / Google Fonts |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for r in out:
    a, d = r["antes"], r["despues"]
    if a is None:
        print(f'| `{r["ruta"]}` | {r["keyword"]} | 404 → {d["title_len"]} | — → {si(d["kw_en_title"])} | — → {si(d["kw_en_h1"])} | — → {d["description_len"]} | — → {d["h1_n"]} | — → {"absoluta" if d["canonical"].startswith("https://capital-zero") else d["canonical"] or "no"} | — → {d["img_sin_alt"]} | — → {", ".join(d["jsonld"]) or "—"} | — → {si(d["gtm"])} / {si(d["google_fonts"])} |')
    else:
        c = lambda x: "absoluta" if x["canonical"].startswith("https://capital-zero") else (x["canonical"] or "no")
        print(f'| `{r["ruta"]}` | {r["keyword"]} | {a["title_len"]} → {d["title_len"]} | {si(a["kw_en_title"])} → {si(d["kw_en_title"])} | {si(a["kw_en_h1"])} → {si(d["kw_en_h1"])} | {a["description_len"]} → {d["description_len"]} | {a["h1_n"]} → {d["h1_n"]} | {c(a)} → {c(d)} | {a["img_sin_alt"]} → {d["img_sin_alt"]} | {", ".join(a["jsonld"]) or "—"} → {", ".join(d["jsonld"]) or "—"} | {si(a["gtm"])}/{si(a["google_fonts"])} → {si(d["gtm"])}/{si(d["google_fonts"])} |')
rot = {r["ruta"]: r["despues"]["enlaces_internos_a_404_en_la_rama"] for r in out if r["despues"]["enlaces_internos_a_404_en_la_rama"]}
print("\nEnlaces internos de la rama que no resuelven a un archivo:", rot or "ninguno")
for r in out:
    if r["antes"]: print(r["ruta"], "| og:url antes:", r["antes"]["og_url"] or "no", "→", r["despues"]["og_url"] or "no")
