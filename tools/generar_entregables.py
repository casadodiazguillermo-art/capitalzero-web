"""Convierte entregables/*.md en páginas HTML legibles (entregables/html/*.html) con la identidad de CapitalZero.
Netlify las sirve con noindex (netlify.toml). Requiere: pip install markdown."""
import glob, html, os, re
import markdown
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "entregables"); OUT = os.path.join(SRC, "html"); os.makedirs(OUT, exist_ok=True)
CSS = """
:root{--ink:#0c2338;--teal:#17a2b8;--sand:#f4e3d1;--mute:#5b6b7a;--line:#d9d2c8;--bg:#fbf8f4}
@media (prefers-color-scheme: dark){:root:not([data-theme=light]){--ink:#f4e3d1;--teal:#4cc7da;--sand:#0c2338;--mute:#a9b6c2;--line:#28415a;--bg:#06182a}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Archivo,system-ui,sans-serif}
main{max-width:1100px;margin:0 auto;padding:24px 16px 64px}
nav{font-size:14px;margin-bottom:12px}a{color:var(--teal)}
h1{font-size:2rem;font-stretch:80%;line-height:1.1}h2{margin-top:2rem;border-bottom:2px solid var(--line);padding-bottom:4px}
table{border-collapse:collapse;width:100%;font-size:14px;margin:12px 0;display:block;overflow-x:auto}
th,td{border:1px solid var(--line);padding:6px 8px;vertical-align:top;text-align:left}th{background:#0c2338;color:#f4e3d1}p,li,code{overflow-wrap:anywhere}td{overflow-wrap:break-word}td code{overflow-wrap:break-word}
code{font-family:'IBM Plex Mono',monospace;font-size:.9em}pre code{overflow-wrap:normal}pre{background:rgba(127,127,127,.1);padding:12px;overflow-x:auto;border-radius:8px}
blockquote{border-left:4px solid var(--teal);margin:12px 0;padding:4px 16px;color:var(--mute)}
"""
docs = sorted(glob.glob(os.path.join(SRC, "*.md")))
idx = []
for p in docs:
    name = os.path.splitext(os.path.basename(p))[0]
    md = open(p, encoding="utf-8").read()
    # enlaces a otros .md del portfolio → .html
    md = re.sub(r"`(\d\d_[a-z0-9_]+)\.md`", lambda m: f"[`{m.group(1)}`]({m.group(1)}.html)", md)
    body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"])
    title = re.search(r"^# (.+)$", md, re.M).group(1)
    page = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>{html.escape(title)}</title><link rel="stylesheet" href="/assets/fonts/fuentes.css"><style>{CSS}</style></head>
<body><main><nav><a href="index.html">← Índice de entregables</a> · <a href="/">Web de CapitalZero</a></nav>{body}</main></body></html>"""
    open(os.path.join(OUT, name + ".html"), "w", encoding="utf-8").write(page); idx.append((name, title)); print(name)
lis = "".join(f'<li><a href="{n}.html">{html.escape(t)}</a></li>' for n, t in idx)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Entregables CapitalZero</title><link rel="stylesheet" href="/assets/fonts/fuentes.css"><style>{CSS}</style></head>
<body><main><h1>Entregables · CapitalZero</h1><p>Digital Launch Challenge · Marketing Digital · UNIE Universidad · 2026/2027. Equipo: Ruben Retuerta Gamarra, Guillermo Casado Diaz, Pol Sanabria Gris y Manuel Flores Clemente.</p>
<ul>{lis}<li><a href="../portfolio/portfolio_capitalzero.pdf">Portfolio (PDF)</a></li><li><a href="../presentacion/presentacion_capitalzero.pdf">Presentación de la defensa (PDF)</a></li><li><a href="../dashboard_capitalzero.xlsx">Dashboard (Excel)</a></li><li><a href="../social/hoja_de_contactos.png">Publicaciones para redes (hoja de contactos)</a></li><li><a href="../videos/">Vídeos cortos (galería con los 16)</a></li></ul></main></body></html>""")
