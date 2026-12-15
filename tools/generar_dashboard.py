"""Genera entregables/dashboard_capitalzero.xlsx (cuadro de mando, pieza 6).
Los KPI se calculan con fórmulas sobre la hoja Datos, solo con filas de tipo «Campaña».
Si un denominador es 0 o no hay filas, el KPI muestra «sin datos»."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "entregables", "dashboard_capitalzero.xlsx")
F = "Arial"
f = lambda **k: Font(name=F, **k)
NAVY = "0C2338"; TEAL = "17A2B8"; SAND = "F4E3D1"
H = PatternFill("solid", fgColor=NAVY); YEL = PatternFill("solid", fgColor="FFFF00"); GREY = PatternFill("solid", fgColor="EEEEEE")
thin = Side(style="thin", color="BBBBBB"); B = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical="top")

def header(ws, row, cols):
    for i, c in enumerate(cols, 1):
        x = ws.cell(row=row, column=i, value=c); x.font = f(bold=True, color="FFFFFF"); x.fill = H; x.alignment = Alignment(wrap_text=True, vertical="center"); x.border = B

wb = Workbook()
# ---------------- Léeme ----------------
ws = wb.active; ws.title = "Leeme"
rows = [
 ("Cuadro de mando · CapitalZero", True),
 ("Responsable: Manuel Flores Clemente. Revisión semanal (lunes). Periodo de lanzamiento: 11/01–07/02/2027.", False),
 ("", False),
 ("Cómo se usa", True),
 ("1. Cada lunes, añade en la hoja «Datos» una fila por semana y canal. Solo se editan las celdas con fondo amarillo.", False),
 ("2. Elige el tipo de dato: «Campaña» (actividad real de captación), «Prueba técnica» (UTM prueba_tecnica, qa, qa_*: se excluye de las conclusiones) o «Estimado» (escenario, no observado).", False),
 ("3. La hoja «Dashboard» calcula los KPI SOLO con filas de tipo «Campaña». Si un denominador es 0 o no hay filas, muestra «sin datos» (nunca 0 %).", False),
 ("4. Fuentes: GA4 (sesiones, eventos y generate_lead por utm_medium), Google Ads (inversión, impresiones, clics), estadísticas de Instagram y TikTok (alcance, interacciones, seguidores).", False),
 ("5. En «Escenario SEM» se pueden cambiar los supuestos (celdas amarillas) y el escenario se recalcula. Son datos ESTIMADOS.", False),
 ("", False),
 ("Etiquetas de datos", True),
 ("MEDIDO: dato observado, con fuente, fecha, periodo y contexto (campaña o prueba técnica). ESTIMADO: cálculo con supuesto explícito. HIPÓTESIS: meta o decisión por validar. VERIFICADO: fuente original con URL y fecha.", False),
 ("", False),
 ("Ejemplo de formato de una fila (NO es un dato real, no lo copies en «Datos»):", True),
 ("Semana 1 · 11/01/2027 · Social · Campaña · utm_campaign=lanzamiento_2027_01 · Sesiones 40 · Sesiones en /prueba/ 6 · cta_trial_click 8 · simulator_use 9 · generate_lead 2 · Inversión 0 · Impresiones (vacío) · Clics (vacío) · Alcance 1.800 · Interacciones 75 · Seguidores 60 · Fuente: GA4 + Instagram, consultado el 18/01/2027", False),
 ("", False),
 ("Estado de los datos a 15/12/2026: no hay actividad de campaña. Todas las filas de «Datos» son pruebas técnicas o estimaciones, así que el Dashboard muestra «sin datos» en los KPI de campaña. Las estadísticas orgánicas de TikTok van en un bloque aparte.", True),
]
for i, (t, b) in enumerate(rows, 1):
    c = ws.cell(row=i, column=1, value=t); c.font = f(bold=b, size=14 if i == 1 else 10); c.alignment = Alignment(wrap_text=True)
ws.column_dimensions["A"].width = 140

# ---------------- Datos ----------------
ds = wb.create_sheet("Datos")
cols = ["Semana", "Fecha inicio", "Canal", "Tipo de dato", "Campaña / UTM", "Sesiones", "Sesiones en /prueba/", "cta_trial_click", "simulator_use", "generate_lead", "Inversión (€)", "Impresiones (anuncios)", "Clics (anuncios)", "Alcance RRSS", "Interacciones RRSS", "Seguidores (total)", "Fuente y fecha de consulta"]
header(ds, 1, cols)
data = [
 ("QA", date(2026, 12, 2), "Web (local)", "Prueba técnica", "utm_source=prueba_tecnica (E2E local)", None, None, 1, 6, 1, None, None, None, None, None, None,
  "MEDIDO · tests/e2e_cierre.js en local, 02/12/2026; hits interceptados, no llegan a GA4. Excluido de conclusiones."),
 ("QA", date(2026, 12, 2), "Web publicada", "Prueba técnica", "utm_campaign=qa_ga4_20261202", None, None, None, None, 0, None, None, None, None, None, None,
  "MEDIDO · tests/ga4_red.js sobre la URL publicada, 13:04–13:13 UTC: 3 page_view por carga (GA4 duplicado). Excluido de conclusiones."),
 ("QA", date(2026, 12, 4), "Web publicada", "Prueba técnica", "utm_campaign=qa_ga4_20261204", None, None, None, None, 0, None, None, None, None, None, None,
  "MEDIDO · tests/ga4_red.js sobre la URL publicada, 7 rutas × 3 estados: 0 envíos sin aceptar las cookies y 1 page_view por carga al aceptar. Excluido de conclusiones."),
 ("QA", date(2026, 12, 15), "Web publicada", "Prueba técnica", "prueba_externa / test · utm_campaign=qa_utm_20261215", 1, None, None, None, 1, None, None, None, None, None, None,
  "MEDIDO · GA4 Tiempo real, 15:31: 1 generate_lead contado como evento clave, con su fuente UTM (evidencias/ga4/qa_utm_20261215_REGISTRO.md). Excluido de conclusiones."),
 ("Esc. base", date(2027, 1, 11), "SEM", "Estimado", "lanzamiento_2027_01 (escenario base)", 350, 350, None, None, 14, 280, None, 350, None, None, None,
  "ESTIMADO · 06_sem.md §7: CPC 0,80 € y conversión de la landing 4 % (supuestos, no observados)."),
]
for r, row in enumerate(data, 2):
    for c, v in enumerate(row, 1):
        x = ds.cell(row=r, column=c, value=v); x.font = f(); x.border = B; x.fill = GREY
        if c == 2: x.number_format = "dd/mm/yyyy"
for r in range(2 + len(data), 41):  # filas para rellenar
    for c in range(1, len(cols) + 1):
        x = ds.cell(row=r, column=c); x.fill = YEL; x.border = B; x.font = f(color="0000FF")
        if c == 2: x.number_format = "dd/mm/yyyy"
        if c == 11: x.number_format = "#,##0.00 €"
widths = [9, 12, 13, 15, 34, 10, 12, 12, 12, 12, 12, 13, 11, 12, 13, 12, 70]
for i, w in enumerate(widths, 1): ds.column_dimensions[ds.cell(row=1, column=i).column_letter].width = w
ds.freeze_panes = "A2"
dv1 = DataValidation(type="list", formula1='"Campaña,Prueba técnica,Estimado"', allow_blank=True); ds.add_data_validation(dv1); dv1.add("D2:D40")
dv2 = DataValidation(type="list", formula1='"SEM,Social,Orgánico,Email,Directo,Web (local),Web publicada"', allow_blank=True); ds.add_data_validation(dv2); dv2.add("C2:C40")
ds["D1"].comment = Comment("Solo las filas «Campaña» entran en los KPI del Dashboard.", "CapitalZero")

# ---------------- Dashboard ----------------
db = wb.create_sheet("Dashboard", 1)
db["A1"] = "Cuadro de mando · lanzamiento 11/01–07/02/2027"; db["A1"].font = f(bold=True, size=14)
db["A2"] = "KPI calculados solo con filas «Campaña» de la hoja Datos. «sin datos» = denominador 0 o sin filas. Metas y umbrales: HIPÓTESIS del equipo."; db["A2"].font = f(italic=True, size=9)
hdr = ["Objetivo", "KPI", "Fórmula", "Fuente", "Frecuencia", "Responsable", "Meta (4 semanas)", "Umbral de alerta", "Mejor si", "Valor (campaña)", "Estado", "Pruebas técnicas (excluidas)"]
header(db, 4, hdr)
R = "Datos!$D$2:$D$40"; CN = "Datos!$C$2:$C$40"
def col(letter): return f"Datos!${letter}$2:${letter}$40"
def s(letter, canal=None, tipo="Campaña"):
    return f'SUMIFS({col(letter)},{R},"{tipo}"' + (f',{CN},"{canal}"' if canal else "") + ")"
def n(canal=None, tipo="Campaña"):
    return f'COUNTIFS({R},"{tipo}"' + (f',{CN},"{canal}"' if canal else "") + ")"
kpis = [
 ("Captar solicitudes de prueba", "Solicitudes de prueba (generate_lead)", "Σ generate_lead", "GA4 · eventos clave", "Semanal", "Manuel Flores Clemente", 24, 10, "mayor",
  f'=IF({n()}=0,"sin datos",{s("J")})', f'={s("J", tipo="Prueba técnica")}', "0"),
 ("Convertir el tráfico en la landing", "Conversión de la landing", "generate_lead / sesiones en /prueba/", "GA4 · páginas y eventos", "Semanal", "Guillermo Casado Diaz", 0.04, 0.02, "mayor",
  f'=IF({s("G")}=0,"sin datos",{s("J")}/{s("G")})', None, "0.0%"),
 ("Captar con eficiencia en SEM", "Coste por solicitud SEM (CPL)", "inversión SEM / generate_lead SEM", "Google Ads + GA4", "Semanal", "Manuel Flores Clemente", 20, 40, "menor",
  f'=IF({s("J","SEM")}=0,"sin datos",{s("K","SEM")}/{s("J","SEM")})', None, '#,##0.00 "€"'),
 ("Anuncios relevantes", "CTR SEM", "clics / impresiones", "Google Ads", "Semanal", "Manuel Flores Clemente", 0.04, 0.02, "mayor",
  f'=IF({s("L","SEM")}=0,"sin datos",{s("M","SEM")}/{s("L","SEM")})', None, "0.0%"),
 ("Llevar tráfico desde redes", "Sesiones desde redes (utm_medium=social)", "Σ sesiones canal Social", "GA4 · adquisición de tráfico", "Semanal", "Pol Sanabria Gris", 150, 75, "mayor",
  f'=IF({n("Social")}=0,"sin datos",{s("F","Social")})', None, "0"),
 ("Generar interacción", "Tasa de interacción RRSS", "interacciones / alcance", "Instagram y TikTok", "Semanal", "Pol Sanabria Gris", 0.04, 0.02, "mayor",
  f'=IF({s("N","Social")}=0,"sin datos",{s("O","Social")}/{s("N","Social")})', None, "0.0%"),
 ("Construir comunidad", "Seguidores (Instagram + TikTok)", "máximo semanal de seguidores", "Instagram y TikTok", "Semanal", "Pol Sanabria Gris", 300, 150, "mayor",
  f'=IF({n("Social")}=0,"sin datos",MAX(IF(({R}="Campaña")*({CN}="Social"),{col("P")})))', None, "0"),
 ("Que la práctica enganche", "Uso del simulador por sesión", "simulator_use / sesiones", "GA4 · eventos", "Semanal", "Guillermo Casado Diaz", 0.15, 0.05, "mayor",
  f'=IF({s("F")}=0,"sin datos",{s("I")}/{s("F")})', f'={s("I", tipo="Prueba técnica")}', "0.0%"),
 ("Intención de prueba", "Clics en CTA de prueba por sesión", "cta_trial_click / sesiones", "GA4 · eventos", "Semanal", "Guillermo Casado Diaz", 0.10, 0.04, "mayor",
  f'=IF({s("F")}=0,"sin datos",{s("H")}/{s("F")})', f'={s("H", tipo="Prueba técnica")}', "0.0%"),
]
for i, k in enumerate(kpis, 5):
    obj, kpi, form, fuente, freq, resp, meta, umb, mejor, val, tec, fmt = k
    vals = [obj, kpi, form, fuente, freq, resp, meta, umb, mejor, val]
    for c, v in enumerate(vals, 1):
        x = db.cell(row=i, column=c, value=v); x.font = f(); x.border = B; x.alignment = wrap
    for c in (7, 8, 10): db.cell(row=i, column=c).number_format = fmt
    for c in (7, 8): db.cell(row=i, column=c).font = f(color="0000FF"); db.cell(row=i, column=c).fill = YEL
    db.cell(row=i, column=11, value=f'=IF(ISNUMBER(J{i}),IF(I{i}="mayor",IF(J{i}>=G{i},"En meta",IF(J{i}>=H{i},"Vigilar","Actuar")),IF(J{i}<=G{i},"En meta",IF(J{i}<=H{i},"Vigilar","Actuar"))),"sin datos")').font = f(bold=True)
    db.cell(row=i, column=11).border = B
    t = db.cell(row=i, column=12, value=tec if tec else "—"); t.font = f(color="808080"); t.border = B
db["G5"].comment = Comment("Meta 24 = 10 de redes (05_contenidos_y_social.md, S2) + 14 del escenario SEM base (ESTIMADO).", "CapitalZero")
# fórmula matricial para el MAX condicional
from openpyxl.worksheet.formula import ArrayFormula
db["J11"] = ArrayFormula("J11", db["J11"].value)
last = 4 + len(kpis)
rng = f"K5:K{last}"
db.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"En meta"'], fill=PatternFill("solid", fgColor="C6EFCE")))
db.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"Vigilar"'], fill=PatternFill("solid", fgColor="FFEB9C")))
db.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"Actuar"'], fill=PatternFill("solid", fgColor="FFC7CE")))
db.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"sin datos"'], fill=PatternFill("solid", fgColor="E7E6E6")))

r0 = last + 2
db.cell(row=r0, column=1, value="Indicadores técnicos de la web (MEDIDO, prueba técnica: no son captación)").font = f(bold=True, size=11)
header(db, r0 + 1, ["Indicador", "Valor", "Fecha", "Método", "Meta", "Fuente"])
tech = [
 ("Lighthouse móvil · rendimiento Home (URL publicada)", 80, "04/12/2026", "Lighthouse 12, mediana de 3", "≥ 90 (ref. profesor 65): no cumple", "evidencias/lighthouse/publicado_20261204"),
 ("Lighthouse móvil · LCP Home (URL publicada)", "2,26 s", "04/12/2026", "Idem", "< 2,5 s: cumple", "Idem"),
 ("Lighthouse móvil · artículo de diversificación (URL publicada)", "99 · LCP 1,98 s", "04/12/2026", "Idem", "≥ 90 y < 2,5 s: cumple", "Idem"),
 ("Lighthouse móvil · rendimiento Home (URL publicada, antes)", "58 · LCP 3,0 s", "02/12/2026", "Idem", "Punto de partida", "evidencias/lighthouse/antes_publicado"),
 ("page_view por carga (URL publicada, con consentimiento)", 1, "04/12/2026", "Prueba de red con Playwright", "1: cumple", "evidencias/ga4"),
 ("page_view por carga (URL publicada, antes)", 3, "02/12/2026", "Idem", "Punto de partida", "evidencias/ga4"),
 ("Prueba de principio a fin con UTM", "1 generate_lead", "15/12/2026", "GA4 Tiempo real", "1: cumple", "evidencias/ga4/qa_utm_20261215_REGISTRO.md"),
 ("Pruebas E2E superadas (local)", "63/63", "02/12/2026", "tests/e2e_cierre.js", "100 %: cumple", "evidencias/e2e_local"),
]
for j, t in enumerate(tech, r0 + 2):
    for c, v in enumerate(t, 1):
        x = db.cell(row=j, column=c, value=v); x.font = f(); x.border = B; x.alignment = wrap
rt = r0 + 2 + len(tech) + 1
db.cell(row=rt, column=1, value="TikTok, 7–13/12/2026 (MEDIDO, orgánico y sin publicidad: anterior a la campaña, no entra en los KPI)").font = f(bold=True, size=11)
header(db, rt + 1, ["Métrica", "Valor", "Fecha", "Método", "Lectura", "Fuente"])
EV = "evidencias/entrega_20261215/tiktok_estadisticas_7_13_dic.png"
tik = [
 ("Visualizaciones de vídeos", 1900, "Dato de toda la cuenta; TikTok muestra «1.9K»"),
 ("Visualizaciones del perfil", 52, "Unas 3 por cada 100 visualizaciones"),
 ("Me gusta", 67, ""), ("Comentarios", 9, ""), ("Veces compartido", 3, ""),
 ("Interacciones por visualización", f"=SUM(B{rt+4}:B{rt+6})/B{rt+2}", "Sobre visualizaciones, no sobre alcance"),
 ("Visualizaciones desde «Para ti»", 0.955, "TikTok sirve para descubrir la marca"),
 ("Visualizaciones desde el perfil", 0.044, ""),
 ("Única consulta de búsqueda", "gano miles de euros con libertad financiera", "Apoya regrabar los ganchos sobre ganar dinero"),
]
for j, (m, v, lec) in enumerate(tik, rt + 2):
    for c, x0 in enumerate((m, v, "7–13/12/2026", "Estadísticas de TikTok", lec, EV), 1):
        x = db.cell(row=j, column=c, value=x0); x.font = f(); x.border = B; x.alignment = wrap
    if m.startswith(("Interacciones", "Visualizaciones desde")): db.cell(row=j, column=2).number_format = "0.0%"
    elif isinstance(v, int): db.cell(row=j, column=2).number_format = "#,##0"
for c, w in zip("ABCDEFGHIJKL", [30, 30, 26, 22, 10, 20, 12, 12, 8, 13, 11, 16]): db.column_dimensions[c].width = w
db.freeze_panes = "A5"

# ---------------- Decisiones ----------------
dc = wb.create_sheet("Decisiones")
header(dc, 1, ["Escenario", "Señal en el Dashboard", "Decisión", "Responsable", "Plazo"])
dec = [
 ("Bueno", "Solicitudes ≥ 24 y CPL SEM ≤ 20 €", "Subir el presupuesto SEM un 30 % en el grupo con menor CPL; pasar a Maximizar conversiones si hay ≥ 15 conversiones en 30 días; convertir la pieza social con más interacción en anuncio de Meta Ads como prueba", "Manuel Flores Clemente", "Semana siguiente"),
 ("Medio", "Solicitudes entre 10 y 23, o CPL entre 20 y 40 €", "Mantener presupuesto; test A/B del H1 y del CTA de /prueba/; añadir negativas desde el informe de términos; reforzar en redes el formato con mejor tasa de interacción", "Guillermo Casado Diaz y Pol Sanabria Gris", "2 semanas"),
 ("Malo", "Solicitudes < 10, o CPL > 40 €, o conversión de la landing < 2 %", "Pausar el grupo SEM con peor CPL y mover su presupuesto; revisar la promesa de la landing frente al anuncio; reducir campos del formulario; si el uso del simulador es < 5 %, llevar el tráfico a la lección gratis antes que a la prueba", "Ruben Retuerta Gamarra (decide) con todo el equipo", "Inmediato"),
 ("Sin datos", "Los KPI muestran «sin datos»", "No se sacan conclusiones de captación. Se revisa que GA4 reciba eventos (Tiempo real y DebugView con ?cz_debug=1) y que las UTM estén bien", "Manuel Flores Clemente", "Antes de la siguiente revisión"),
]
for i, d in enumerate(dec, 2):
    for c, v in enumerate(d, 1):
        x = dc.cell(row=i, column=c, value=v); x.font = f(); x.alignment = wrap; x.border = B
for c, w in zip("ABCDE", [12, 38, 80, 30, 18]): dc.column_dimensions[c].width = w

# ---------------- Escenario SEM ----------------
es = wb.create_sheet("Escenario SEM")
es["A1"] = "Escenario SEM (ESTIMADO). Cambia las celdas amarillas; el resto se recalcula."; es["A1"].font = f(bold=True, size=12)
es["A3"] = "Presupuesto diario (€)"; es["B3"] = 10
es["A4"] = "Días de campaña"; es["B4"] = 28
es["A5"] = "Presupuesto total (€)"; es["B5"] = "=B3*B4"
es["A6"] = "Umbral de CPL (€)"; es["B6"] = 40
for c in ("B3", "B4", "B6"): es[c].fill = YEL; es[c].font = f(color="0000FF")
es["B3"].comment = Comment("Supuesto del equipo (06_sem.md §7).", "CapitalZero")
header(es, 8, ["Escenario", "CPC (€)", "Conversión de la landing", "Clics", "Solicitudes", "CPL (€)", "¿Supera el umbral?"])
for i, (name, cpc, cvr) in enumerate([("Pesimista", 1.2, 0.02), ("Base", 0.8, 0.04), ("Optimista", 0.5, 0.06)], 9):
    es.cell(row=i, column=1, value=name)
    es.cell(row=i, column=2, value=cpc).number_format = '0.00 "€"'
    es.cell(row=i, column=3, value=cvr).number_format = "0.0%"
    es.cell(row=i, column=4, value=f'=IF(B{i}=0,"sin datos",$B$5/B{i})').number_format = "0"
    es.cell(row=i, column=5, value=f'=IF(ISNUMBER(D{i}),D{i}*C{i},"sin datos")').number_format = "0.0"
    es.cell(row=i, column=6, value=f'=IF(AND(ISNUMBER(E{i}),E{i}>0),$B$5/E{i},"sin datos")').number_format = '0.00 "€"'
    es.cell(row=i, column=7, value=f'=IF(ISNUMBER(F{i}),IF(F{i}>$B$6,"Sí: actuar","No"),"sin datos")')
    for c in (2, 3): es.cell(row=i, column=c).fill = YEL; es.cell(row=i, column=c).font = f(color="0000FF")
    for c in range(1, 8): es.cell(row=i, column=c).border = B
    for c in range(1, 8):
        if c not in (2, 3): es.cell(row=i, column=c).font = f()
es["A13"] = "Supuestos: el CPC no procede de Keyword Planner y la conversión de la landing es una hipótesis. Sustituir por datos reales en cuanto existan."; es["A13"].font = f(italic=True, size=9)
for c, w in zip("ABCDEFG", [24, 10, 22, 10, 12, 12, 18]): es.column_dimensions[c].width = w
for wsx in wb.worksheets:
    for row in wsx.iter_rows():
        for c in row:
            if c.font and c.font.name != F: c.font = Font(name=F, bold=c.font.bold, italic=c.font.italic, size=c.font.size, color=c.font.color)
wb.save(OUT); print(OUT)

# ---------------- Valores ya calculados ----------------
# openpyxl no calcula fórmulas. Se guardan los resultados (comprobados con Excel el 15/12/2026) para que se vean
# en visores que no recalculan; Excel los vuelve a calcular al abrir el archivo.
import re, shutil, zipfile
val = {"Dashboard": {}, "Escenario SEM": {"B5": 280}}
for i in range(5, last + 1): val["Dashboard"][f"J{i}"] = val["Dashboard"][f"K{i}"] = "sin datos"  # sin filas «Campaña»
assert not any(d[3] == "Campaña" for d in data), "Con datos de campaña, recalcula y guarda el archivo en Excel"
tec = lambda i: sum(d[i] or 0 for d in data if d[3] == "Prueba técnica")
val["Dashboard"][f"B{rt+7}"] = (67 + 9 + 3) / 1900
val["Dashboard"].update(L5=tec(9), L12=tec(8), L13=tec(7))
for i, (cpc, cvr) in enumerate([(1.2, 0.02), (0.8, 0.04), (0.5, 0.06)], 9):
    clics = 280 / cpc; sol = clics * cvr; cpl = 280 / sol
    val["Escenario SEM"].update({f"D{i}": clics, f"E{i}": sol, f"F{i}": cpl, f"G{i}": "Sí: actuar" if cpl > 40 else "No"})
hojas = {f"xl/worksheets/sheet{n}.xml": val.get(w.title, {}) for n, w in enumerate(wb.worksheets, 1)}
tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT) as a, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as b:
    for it in a.infolist():
        x = a.read(it)
        if it.filename in hojas:
            t = x.decode("utf-8"); puestos = set()
            def pon(m):
                ref = m[1]; v = hojas[it.filename].get(ref)
                assert v is not None, f"Falta el valor de {it.filename} {ref}"
                puestos.add(ref); attrs = re.sub(r' t="\w+"', "", m[2]) + (' t="str"' if isinstance(v, str) else "")
                return f'<c r="{ref}"{attrs}>{m[3]}<v>{v}</v></c>'
            t = re.sub(r'<c r="([A-Z]+\d+)"([^>]*)>(<f[ >].*?</f>)<v ?/?>(?:</v>)?</c>', pon, t)
            assert puestos == set(hojas[it.filename]), (it.filename, set(hojas[it.filename]) ^ puestos)
            x = t.encode("utf-8")
        elif it.filename == "xl/workbook.xml":
            x = re.sub(rb"<calcPr[^>]*/>", b'<calcPr calcId="191029" fullCalcOnLoad="1"/>', x)
        b.writestr(it.filename, x)
shutil.move(tmp, OUT); print("Valores guardados:", sum(map(len, hojas.values())))
