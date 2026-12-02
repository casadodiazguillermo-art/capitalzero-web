"""Genera las imágenes estáticas (WebP) de los gráficos informativos a partir de los MISMOS datos del simulador
(assets/cz-simulador.js -> node -> JSON) y del ejemplo del artículo de balance.
Uso: python3 tools/generar_graficos.py   (requiere node y matplotlib)"""
import json, subprocess, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img")
os.makedirs(OUT, exist_ok=True)
d = json.loads(subprocess.check_output(["node", "-e", "process.stdout.write(JSON.stringify(require('./assets/cz-simulador.js').data()))"], cwd=ROOT))
NIGHT, SAND, TEAL, GOLD, MUTE, DOWN = "#06182a", "#f4e3d1", "#4cc7da", "#e0b787", "#8ea2b4", "#f08a6c"
def es(x, n=1): return f"{x:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def save(fig, name):
    png = os.path.join(OUT, name + ".png"); fig.savefig(png, dpi=150, facecolor=NIGHT); plt.close(fig)
    Image.open(png).save(os.path.join(OUT, name + ".webp"), "WEBP", quality=82, method=6); os.remove(png)
    print(name + ".webp", os.path.getsize(os.path.join(OUT, name + ".webp")))
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": SAND, "axes.labelcolor": SAND, "xtick.color": MUTE, "ytick.color": MUTE})
idx = d["indice"]["serie"]
for k, c in d["carteras"].items():
    fig, ax = plt.subplots(figsize=(8, 4.2)); ax.set_facecolor(NIGHT)
    ax.plot(range(25), idx, color=SAND, lw=2, ls="--", label=f"S&P 500 simulado ({'+' if d['indice']['stats']['ret']>=0 else '−'}{es(abs(d['indice']['stats']['ret']))} %)")
    ax.plot(range(25), c["serie"], color=TEAL, lw=2.6, label=f"Cartera {c['nombre'].lower()} {c['mezcla']} ({'+' if c['stats']['ret']>=0 else '−'}{es(abs(c['stats']['ret']))} %)")
    ax.fill_between(range(25), c["serie"], min(min(c["serie"]), min(idx)) - 3, color=TEAL, alpha=.12)
    ax.set_xticks([0, 6, 12, 18, 24], ["Inicio", "Mes 6", "Mes 12", "Mes 18", "Mes 24"]); ax.set_ylabel("Valor (base 100)")
    for s in ax.spines.values(): s.set_color("#2a4057")
    ax.grid(axis="y", color="#2a4057", lw=.6)
    ax.set_title(f"Cartera {c['nombre'].lower()} vs S&P 500 · peor caída −{es(abs(c['stats']['mdd']))} % (índice −{es(abs(d['indice']['stats']['mdd']))} %)", fontsize=11, color=SAND, loc="left")
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    fig.text(0.01, 0.01, "Datos simulados con fines educativos. No son rentabilidades reales, pasadas ni futuras. CapitalZero", fontsize=7.5, color=MUTE)
    fig.tight_layout(rect=(0, .04, 1, 1)); save(fig, f"simulador-cartera-{k}-vs-sp500-24-meses")
# Riesgo frente a rentabilidad de las tres carteras
fig, ax = plt.subplots(figsize=(8, 4.2)); ax.set_facecolor(NIGHT)
names = [c["nombre"] for c in d["carteras"].values()] + ["S&P 500 sim."]
rets = [c["stats"]["ret"] for c in d["carteras"].values()] + [d["indice"]["stats"]["ret"]]
dds = [c["stats"]["mdd"] for c in d["carteras"].values()] + [d["indice"]["stats"]["mdd"]]
x = range(len(names)); w = .38
b1 = ax.bar([i - w/2 for i in x], rets, w, color=TEAL, label="Rentabilidad 24 meses")
b2 = ax.bar([i + w/2 for i in x], dds, w, color=DOWN, label="Peor caída")
for b, v in list(zip(b1, rets)) + list(zip(b2, dds)):
    ax.text(b.get_x() + b.get_width()/2, v + (0.6 if v >= 0 else -1.6), ("+" if v >= 0 else "−") + es(abs(v)) + " %", ha="center", fontsize=9, color=SAND)
ax.axhline(0, color=MUTE, lw=.8); ax.set_xticks(list(x), names); ax.set_ylabel("%")
for s in ax.spines.values(): s.set_color("#2a4057")
ax.set_title("Más rentabilidad esperada viene con caídas más profundas", fontsize=11, color=SAND, loc="left")
ax.legend(loc="lower left", frameon=False, fontsize=9)
fig.text(0.01, 0.01, "Datos simulados con fines educativos. No son rentabilidades reales ni una recomendación. CapitalZero", fontsize=7.5, color=MUTE)
fig.tight_layout(rect=(0, .04, 1, 1)); save(fig, "simulador-rentabilidad-vs-peor-caida-tres-carteras")
# Balance de ejemplo (artículo /blog/balance/): datos ficticios del propio artículo
fig, ax = plt.subplots(figsize=(8, 4.6)); ax.set_facecolor(NIGHT)
ax.bar(0, 110, .6, color="#17a2b8"); ax.bar(0, 50, .6, bottom=110, color=TEAL)
ax.bar(1, 90, .6, color=GOLD); ax.bar(1, 45, .6, bottom=90, color=DOWN, alpha=.75); ax.bar(1, 25, .6, bottom=135, color=DOWN)
for (xx, y, t) in [(0, 55, "Activo no corriente\n110 M€"), (0, 135, "Activo corriente\n50 M€"), (1, 45, "Patrimonio neto\n90 M€"), (1, 112.5, "Pasivo no corriente\n45 M€"), (1, 147.5, "Pasivo corriente 25 M€")]:
    ax.text(xx, y, t, ha="center", va="center", fontsize=9.5, color=NIGHT, fontweight="bold")
ax.set_xticks([0, 1], ["ACTIVO · 160 M€", "PASIVO + PATRIMONIO NETO · 160 M€"]); ax.set_yticks([])
for s in ax.spines.values(): s.set_visible(False)
ax.set_title("Balance de ejemplo: liquidez 2,0 · endeudamiento 0,78 · solvencia 2,29", fontsize=11, color=SAND, loc="left")
fig.text(0.01, 0.01, "Empresa ficticia del artículo «Cómo analizar el balance de una empresa». CapitalZero", fontsize=7.5, color=MUTE)
fig.tight_layout(rect=(0, .04, 1, 1)); save(fig, "balance-empresa-ejemplo-activo-pasivo-patrimonio-neto")
json.dump({k: {"ret": round(c["stats"]["ret"], 1), "vol": round(c["stats"]["vol"], 1), "mdd": round(c["stats"]["mdd"], 1), "vs": round(c["vs"], 1)} for k, c in d["carteras"].items()} | {"indice": {kk: round(v, 1) for kk, v in d["indice"]["stats"].items()}}, open(os.path.join(OUT, "datos-simulador.json"), "w"), indent=1)
