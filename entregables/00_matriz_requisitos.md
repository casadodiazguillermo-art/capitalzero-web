# Matriz de requisitos · CapitalZero

**Fuente de verdad**: PDF del profesor «Digital Launch Challenge · Yincana práctica de Marketing Digital» (Dr. José Manuel Martín Herrero, Grado en Business Analytics, UNIE Universidad, curso 2026/2027, 11 páginas). Contrastado el 02/12/2026.

**Equipo**: Ruben Retuerta Gamarra (Estrategia y posicionamiento) · Guillermo Casado Diaz (Web y SEO) · Pol Sanabria Gris (Contenidos y redes) · Manuel Flores Clemente (Medios pagados y analítica).

**Estados**
- **Publicado**: visible hoy en https://capital-zero.netlify.app/.
- **Listo para aplicar**: hecho y probado en la rama `cierre-proyecto`. **Publicado el 04/12/2026** en https://capital-zero.netlify.app/ (commit `bf3c9d2`); las comprobaciones sobre la URL publicada están en `evidencias/ga4/ga4_red_publicado_20261204.*` y `evidencias/lighthouse/publicado_20261204/`.
- **Hecho (documento)**: está en `entregables/`.
- **Pendiente (equipo)**: necesita una cuenta, un login o una decisión del equipo. Se explica qué falta.
- **Pendiente (profesor)**: depende de algo que todavía no se ha recibido.

**Etiquetas de datos** (convención del equipo, en línea con la misión 8 del PDF, que pide «distinguir entre datos reales obtenidos durante la actividad y datos objetivo/estimados»): **VERIFICADO** (fuente original con URL y fecha), **MEDIDO** (dato observado, con fuente, fecha, periodo y contexto, e indicando si es prueba técnica o campaña), **ESTIMADO** (cálculo con supuesto explícito) e **HIPÓTESIS** (decisión de diseño por validar).

## Diferencias entre el PDF y lo que dábamos por supuesto

| Supuesto anterior (CLAUDE.md) | Lo que dice el PDF | Consecuencia |
|---|---|---|
| Portfolio de 15 páginas «sin anexos» | «Máximo recomendado: 15 páginas, **sin contar anexos**» (p. 9) | Se pueden adjuntar anexos. El portfolio resume y enlaza; el detalle va en anexos. |
| Las cuatro etiquetas son «del profesor» | El PDF no las nombra; pide distinguir datos reales y estimados (misión 8) | Se mantienen como convención del equipo y se explica su relación con la misión 8. |
| Un competidor verificado (Value School) | La misión 0 pide **dos** competidores | Se añade Finanzas para Todos (CNMV, Banco de España y Ministerio), VERIFICADO el 02/12/2026. |
| «Contacto» como sección de Quiénes somos | La misión 2 pide Home, producto/servicio, quiénes somos, **contacto** y blog | Cumple como sección enlazada desde el pie (`/quienes-somos/#contacto`). Decisión pendiente del equipo: subirlo a la navegación principal o crear `/contacto/`. |
| Social Media Pack con «ocho piezas» | **Mínimo 6 publicaciones y 2 vídeos cortos**, con al menos una pieza de interacción y otra de tráfico o conversión (misión 5) | Las 8 piezas se reparten 6 + 2 y se marca la función de cada una. |
| Calendario solo social | La misión 4 pide además un **calendario editorial de 1 mes** para el blog | El calendario maestro integra blog y redes. |
| — | El PDF pide «Perfiles» en redes (p. 2) | Crear los perfiles es tarea del equipo (requiere cuentas). Se dejan definidos el nombre de usuario, la bio y el enlace con UTM. |

## Matriz por misión

| ID | Misión · requisito del PDF | Estado | Evidencia | Acción web | Acción documental | Criterio de cierre |
|---|---|---|---|---|---|---|
| M0.1 | Nombre e identidad visual básica | Publicado | Web; `01_dossier_hito_A.md` §1 | — | Ficha con logotipo, paleta y tipografías | Ficha de marca de 1 página |
| M0.2 | Producto o servicio en ≤100 palabras | Hecho (documento) | Dossier §1 | — | Texto de 100 palabras como máximo, contado | ≤100 palabras |
| M0.3 | Propuesta de valor y USP | Publicado | Home («Nuestra postura»), dossier §1 | — | Propuesta de valor y USP en una frase | Coinciden web y dossier |
| M0.4 | Mercado, dos competidores y diferencial | Hecho (documento) | Dossier §2; `evidencias/fuentes/valueschool*`, `finanzasparatodos*` | — | Tabla comparativa con fuentes VERIFICADAS | 2 competidores con URL y fecha |
| M1.1 | Público objetivo y segmentos prioritarios | Hecho (documento) | Dossier §3 | Home: «Formación online para toda España» | Segmento 18–27 (HIPÓTESIS) y segmentos por plan | Segmentos ligados a planes y personas |
| M1.2 | ≥3 buyer personas: necesidades, frenos, objetivos y comportamiento digital | Publicado (resumen) + Hecho (documento) | Home («Para quién es»); dossier §4 | — | 3 fichas completas | 4 campos por persona |
| M1.3 | Investigación digital: mercado, tendencias, competencia y conversación | Parcial | Dossier §5; `evidencias/fuentes/` | — | 5 evidencias VERIFICADAS; Trends y encuesta pendientes | Trends: captura de España y 12 meses (equipo). Encuesta: solo si hay respuestas reales |
| M1.4 | Customer journey: descubrimiento, consideración, conversión y relación | Hecho (documento) | `02_customer_journey.md` | CTA por fase en los artículos | Journey único con canal, contenido, CTA y KPI | Cada canal y pieza cae en una etapa |
| M1.E | Entrega: buyer persona + journey + 3–5 evidencias que condicionaron decisiones | Hecho (documento) | Dossier §5 (columna «decisión») | — | — | Cada evidencia cambia una decisión |
| M2.1 | Web real o prototipo con Home, producto/servicio, quiénes somos, contacto y blog | Publicado (parcial) / Listo para aplicar | `/`, `/planes/`, `/simulador/`, `/leccion/`, `/quienes-somos/#contacto`, `/blog/` | Antes daban 404 `/blog/` y `/planes/`; tras publicar, las 7 rutas probadas dan 200 (04/12/2026) | Mapa web en `03_web_ux.md` | Todas las rutas 200 en la URL publicada |
| M2.2 | Arquitectura coherente y fácil de navegar | Listo para aplicar | Mapa web; navegación común | Menú móvil, «Saltar al contenido» | Mapa web | E2E 63/63 |
| M2.3 | Llamadas a la acción claras | Listo para aplicar | CTA «Solicitar prueba» en todas las páginas; un CTA por fase en los artículos | `data-track` en los CTA | Tabla de CTA en el journey | CTA medidos con evento |
| M2.4 | Adaptación móvil, usabilidad y accesibilidad básica | Listo para aplicar | Lighthouse accesibilidad 100 (Home) y 96 → corregido (artículo); E2E de teclado, alt y etiquetas | Asistente cerrado al cargar; menú móvil; contraste del manifiesto | 5 capturas UX comentadas | Sin scroll horizontal de 320 a 768 px; foco visible |
| M2.E | Entrega: URL + mapa web + 5 capturas UX | Hecho (documento) | `03_web_ux.md`; `evidencias/e2e_local/ux*.png` | — | — | 5 capturas con comentario |
| M3.1 | Diccionario de keywords por intención | Hecho (documento); volúmenes pendientes | `04_seo.md` §1 | — | Diccionario con intención y página | Volúmenes de Keyword Planner (equipo) |
| M3.2 | Keywords que trabajan los competidores | Parcial | `evidencias/seo/competencia_onpage_20261202.txt` | — | Análisis on-page VERIFICADO; Ubersuggest o Ahrefs pendiente | Captura de la herramienta (equipo) |
| M3.3 | Optimizar títulos, meta, encabezados, URL, imágenes y enlazado interno | Listo para aplicar | `evidencias/seo/auditoria_seo.md` | Titles, meta ≤155, H1, canonical absoluta, alt, enlaces | Antes/después por página | Auditoría sin incidencias |
| M3.4 | Revisión técnica: velocidad, enlaces rotos, duplicidades y errores | Listo para aplicar | Lighthouse antes/después; 0 enlaces internos rotos; GA4 duplicado corregido | 404 corregidos; sitemap y `og:url` con el dominio correcto | Auditoría técnica | Hecho en la URL publicada el 04/12/2026: Home 80 y LCP 2,26 s; artículo 99 y 1,98 s (MEDIDO, prueba técnica) |
| M3.5 | Registro de mejoras aplicadas y su objetivo | Hecho (documento) | `04_seo.md` §5 | — | Tabla mejora → objetivo → evidencia | — |
| M3.E | Entrega: keyword map + auditoría + capturas | Hecho (documento) | `04_seo.md` | — | — | — |
| M4.1 | 3–4 pilares de contenido | Listo para aplicar | `/blog/` (4 pilares) | — | `05_contenidos_y_social.md` §1 | — |
| M4.2 | ≥2 contenidos publicados en el blog | Publicado (3 artículos) | `/blog/diversificacion/`, `/blog/balance/`, `/blog/buffett/` | Versión optimizada en la rama | — | 2 artículos optimizados en la URL publicada |
| M4.3 | Optimizados para una keyword principal y términos relacionados | Listo para aplicar | Fichas SEO en `04_seo.md` §4 | — | Ficha SEO por artículo | — |
| M4.4 | Enlaces, elementos visuales, CTA y texto alternativo | Listo para aplicar | E2E «todas las imágenes tienen alt» | Gráficos WebP con alt; CTA por fase | — | — |
| M4.5 | Fase del journey de cada contenido | Hecho (documento) | Journey; fichas SEO | — | — | — |
| M4.E | Entrega: 2 entradas + ficha SEO de cada una + calendario editorial de 1 mes | Hecho (documento) | `04_seo.md` §4; `05_contenidos_y_social.md` §4 | — | — | — |
| M5.1 | Redes elegidas y justificadas | Hecho (documento) | `05_contenidos_y_social.md` §2 | — | — | — |
| M5.2 | Objetivos SMART y pilares | Hecho (documento) | Idem §3 | — | — | Cada objetivo con KPI, meta y fecha |
| M5.3 | Calendario editorial de lanzamiento | Hecho (documento) | Idem §4 | — | — | — |
| M5.4 | ≥6 publicaciones y 2 vídeos cortos | Hecho (prototipos) | `entregables/social/` (6 imágenes + 2 guiones con fotogramas) | — | Copy, formato y CTA por pieza | 8 piezas |
| M5.5 | ≥1 pieza de interacción y ≥1 de tráfico o conversión | Hecho (prototipos) | Idem, columna «función» | Enlaces con UTM a la web | — | — |
| M5.P | Perfiles creados (p. 2: «Perfiles, contenidos y planificación») | Pendiente (equipo) | — | — | Usuario, bio y enlace propuestos | Captura de los perfiles creados |
| M6.1 | Objetivo de campaña y KPI principal | Hecho (documento) | `06_sem.md` §1 | — | — | — |
| M6.2 | Plataforma elegida y justificada | Hecho (documento) | Idem §2 | — | — | — |
| M6.3 | Estructura, grupos, segmentación y keywords | Hecho (documento) | Idem §3–4 | — | — | — |
| M6.4 | Negativas | Hecho (documento) | Idem §5 | — | — | — |
| M6.5 | Anuncios y extensiones o activos | Hecho (documento) | Idem §6 | — | — | — |
| M6.6 | Presupuesto, duración, CPC estimado y criterio de optimización | Hecho (documento, ESTIMADO) | Idem §7–8 | — | Supuestos explícitos | CPC de Keyword Planner (equipo) |
| M6.7 | Cada anuncio conectado con una landing adecuada | Listo para aplicar | Idem §6 (URL final con UTM) | `/prueba/`, `/simulador/`, `/leccion/` | — | Landings con 200 en la URL publicada |
| M7.1 | Conversión prioritaria | Listo para aplicar | `generate_lead` en `/prueba/gracias/` | — | `07_conversion.md` | — |
| M7.2 | Landing o formulario | Listo para aplicar | `/prueba/` | Formulario accesible con validación | — | E2E casos 1–3 |
| M7.3 | Propuesta de intercambio de valor | Listo para aplicar | `/prueba/`, `/planes/` | — | — | — |
| M7.4 | Mensaje de seguimiento | Listo para aplicar (email de bienvenida) + Hecho (documento, secuencia) | `/prueba/gracias/`; `07_conversion.md` §4 | — | Secuencia de nurturing | — |
| M7.5 | Flujo completo de captación a conversión | Hecho (documento) | `07_conversion.md` §3 (diagrama) | — | — | — |
| M8.1 | Objetivo → KPI → métrica | Hecho (documento) | `08_medicion_dashboard.md` | — | — | — |
| M8.2 | Fuente de datos y frecuencia | Hecho (documento) | Idem | — | — | — |
| M8.3 | Cuadro de mando sencillo | Hecho (hoja de cálculo) | `entregables/dashboard_capitalzero.xlsx` | — | Looker Studio pendiente (equipo, requiere acceso a GA4) | Se rellena con datos de GA4 |
| M8.4 | Distinguir datos reales y estimados | Hecho (documento) | Columna «tipo de dato» del dashboard | — | — | — |
| M8.5 | ≥3 decisiones ante resultados buenos, medios y malos | Hecho (documento) | `08_medicion_dashboard.md` §5 | — | — | — |
| M9 | Imprevisto: incidencia, partes afectadas, respuesta priorizada, cambio aplicado y defensa | Pendiente (profesor) | `10_mision9_plantilla.md` | — | Plantilla lista | Respuesta aplicada al recibir el imprevisto |

## Hitos de control (PDF, p. 8–9)

| Hito | Entregable parcial | Misiones | Estado | Documento |
|---|---|---|---|---|
| A | Marca + cliente | 0–1 | Hecho; Trends y encuesta pendientes | `01_dossier_hito_A.md`, `02_customer_journey.md` |
| B | Web + SEO | 2–3 | Publicado el 04/12/2026 | `03_web_ux.md`, `04_seo.md` |
| C | Contenido + Social | 4–5 | Hecho (prototipos); perfiles pendientes | `05_contenidos_y_social.md`, `social/` |
| D | Paid + Conversión | 6–7 | Hecho (documento) + listo para aplicar | `06_sem.md`, `07_conversion.md` |
| E | Medición + Imprevisto | 8–9 | Medición hecha; imprevisto pendiente | `08_medicion_dashboard.md`, `10_mision9_plantilla.md` |

## Requisitos transversales

| Requisito del PDF | Dónde se cumple |
|---|---|
| «Las palabras clave deben aparecer en la web y el blog» (p. 3) | Keyword map en `04_seo.md`; auditoría: la keyword aparece en el title de 9 de 10 páginas (la excepción es Quiénes somos, de marca) |
| «El contenido social debe responder al público definido» | Cada pieza de `social/` nombra su persona y su etapa |
| «Las campañas deben dirigir a una landing» | `06_sem.md` §6: URL final por anuncio |
| «Las métricas deben medir objetivos reales» | `08_medicion_dashboard.md`: conversión `generate_lead` y KPI ligados a objetivos |
| Diario: herramienta → dato/evidencia → interpretación → decisión (p. 9) | `09_diario_herramientas.md` con las columnas del formato recomendado |
| Pitch de 15 minutos; todos conocen el proyecto completo | `11_defensa.md`: reparto por persona y banco de preguntas cruzadas |
| Declarar el uso de IA (misión 4: «IA con uso declarado») | `12_uso_ia.md` y apartado en el portfolio |

## Entregables obligatorios (PDF, p. 9–10)

| # | Entregable | Qué debe contener | Dónde |
|---|---|---|---|
| 01 | Portfolio o dossier estratégico | Sintético, visual y profesional; máximo recomendado de 15 páginas sin contar anexos | `portfolio/portfolio_capitalzero.pdf` |
| 02 | Web | URL o prototipo navegable | https://capital-zero.netlify.app/ (tras publicar la rama) |
| 03 | Blog | Al menos dos contenidos publicados y optimizados | `/blog/` + fichas SEO |
| 04 | Social Media Pack | Plan, calendario y piezas | `05_contenidos_y_social.md` + `social/` |
| 05 | Paid Media / SEM | Anuncios, segmentación, presupuesto y landing | `06_sem.md` |
| 06 | Conversión | Landing, formulario, CTA y flujo de seguimiento | `07_conversion.md` |
| 07 | SEO | Diccionario, auditoría y evidencias de optimización | `04_seo.md` |
| 08 | Dashboard | Cuadro de mando y sistema de KPI | `08_medicion_dashboard.md` + `dashboard_capitalzero.xlsx` |
| 09 | Diario de herramientas | Evidencias de uso y decisiones | `09_diario_herramientas.md` |
| 10 | Defensa final | Pitch y preguntas | `11_defensa.md` |

## Rúbrica (PDF, p. 10–11): 10 criterios, 1 punto cada uno

La matriz final con el estado de cada criterio está en el portfolio (`portfolio/`).
