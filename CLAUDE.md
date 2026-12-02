# CLAUDE.md · CapitalZero (cierre del «Digital Launch Challenge»)

Contexto para cualquier sesión que trabaje en este repositorio. Escrito el 2 de diciembre de 2026 a partir de la sesión de cierre del proyecto; última actualización a las 13:45 UTC de ese día.

## 0. Cómo retomar en otra sesión (leer primero)

1. Clona el repo y cambia a la rama de trabajo: `git clone https://github.com/rubenretuertagamarra-cell/capitalzero-web && cd capitalzero-web && git checkout cierre-proyecto`.
2. Arranca el servidor local con `python3 tests/servidor_local.py . 8080` y pasa `node tests/e2e_cierre.js http://127.0.0.1:8080 entregables/evidencias/e2e_local`. **La última E2E completa (63/63) es anterior a los cambios de fuentes y rendimiento de la sección 6. Hay que volver a pasarla.**
3. Sigue la lista de la sección 10 («Siguiente trabajo»), en orden.
4. Si la sesión es en la nube, la red debe permitir `capital-zero.netlify.app`, `cdnjs.cloudflare.com`, `www.googletagmanager.com`, `*.google-analytics.com` (región 1 y www) y, para fuentes, `www.cnmv.es`, `www.bde.es` y `valueschool.es`. Playwright y Chromium vienen preinstalados. Lighthouse se instala con `npm i lighthouse@12` en una carpeta temporal y se ejecuta con `CHROME_PATH=/opt/pw-browsers/chromium`.
5. Prompt sugerido para la nueva sesión: «Lee CLAUDE.md y continúa el cierre de CapitalZero desde la sección 10. No toques `main` sin preguntarme».

## 1. Qué es esto

- **Proyecto académico** de Marketing Digital (Grado en Business Analytics): «Digital Launch Challenge». La marca ficticia es **CapitalZero**, una escuela de inversión online para jóvenes.
- Estructura de la asignatura: misiones 0–9, hitos A–E, rúbrica y diez entregables. La **fuente de verdad es el PDF del profesor**, que **no está en el repo ni se ha compartido en la sesión**. Todo lo que dependa de él se marca «pendiente de contrastar con el PDF».
- Los diez entregables son dossier, web, blog, Social Media Pack, SEM, conversión, SEO, dashboard, diario y defensa. Portfolio de hasta 15 páginas, sin anexos, con índice que los enlace.
- Web publicada: https://capital-zero.netlify.app/ (Netlify, sitio estático, `publish = "."`).
- Prototipo anterior (artifact de claude.ai): https://claude.ai/artifact/3gM9mg26EmeKmGeDHQgUyQ
- Repo: `rubenretuertagamarra-cell/capitalzero-web`. Según el README, **`main` se despliega solo en Netlify**.

## 2. Reglas de trabajo (no negociables)

- **No inventar** fuentes, capturas, volúmenes de búsqueda, resultados de encuesta, conversiones ni resultados de campaña. Si falta un dato, se escribe «pendiente» y se explica qué hace falta para obtenerlo.
- Usar siempre las **cuatro etiquetas del profesor**:
  - **VERIFICADO**: comprobado en la fuente original, con URL y fecha.
  - **ESTIMADO**: cálculo o supuesto explícito, como el CPC o la tasa de conversión del escenario SEM.
  - **HIPÓTESIS**: decisión de diseño por validar, como los buyer personas o el segmento 18–27.
  - **MEDIDO**: dato observado. Debe llevar fuente, fecha, periodo y contexto, e indicar si procede de una **prueba técnica** o de **actividad de campaña**.
- Las pruebas técnicas (UTM `prueba_tecnica`, `qa`, `qa_*`) se **excluyen de las conclusiones de captación**.
- Si un denominador es 0, tasas y CPA se muestran como «sin datos».
- CapitalZero es **formación, no asesoramiento**: nada de qué comprar o vender, recomendaciones personalizadas ni promesas de rentabilidad (tampoco en el asistente ni en los artículos).
- Declarar el uso de IA en el portfolio.
- **No hacer push ni merge a `main` sin confirmación explícita del usuario**, porque desplegaría la web. Se trabaja en la rama **`cierre-proyecto`**.
- Los datos personales del usuario y del equipo no se envían a servicios externos.

## 3. Decisiones tomadas

| Tema | Decisión |
|---|---|
| Público | HIPÓTESIS de partida «18–27 años, formación online para toda España». **Sede**: Madrid. **Mercado**: España. **Modalidad**: online. Se usan así en la Home, el pie y Quiénes somos. |
| Personas | Lucía (20, Starter), Daniel (25, Pro), Marta (27, Elite). La tutoría de Marta es **formativa, sobre sus ejercicios y su cartera virtual** (nada de «diagnóstico con analista»). El código de referido de Lucía se retira mientras no tenga pieza, flujo y medición propios. |
| Conversión principal | **«Solicitud válida de prueba enviada en demo»** = evento GA4 `generate_lead`, registrado una sola vez en `/prueba/gracias/`. |
| Keyword map (punto de partida) | Home → «cómo empezar a invertir». `/simulador/` → «simulador de bolsa (con dinero virtual)». `/blog/diversificacion/` → «cómo diversificar una cartera de inversión». `/blog/balance/` → «cómo analizar el balance de una empresa». `/blog/buffett/` → «lecciones de Warren Buffett». **Pendiente de validar con volúmenes reales.** |
| Artículos y journey | Buffett: Descubrimiento, pilar «Mentalidad del inversor», CTA a `/leccion/`. Diversificación: Consideración, pilar «Construir cartera», CTA a `/simulador/`. Balance: Consideración, pilar «Analizar empresas», CTA a `/prueba/?plan=pro`. |
| Pilares del blog | Primeros pasos y riesgo · Analizar empresas · Construir cartera · Mentalidad del inversor. |
| /planes/ y /blog/ | **Se crean** como páginas reales, enlazadas desde la navegación. La sección `#planes` de la Home se mantiene como resumen. |
| FAQPage | Se **retira** el JSON-LD FAQPage de la Home: no es objetivo de resultados enriquecidos. Se mantiene EducationalOrganization. |
| Medición | **Una sola instalación**: gtag.js `G-RT4VM4F7YQ`, sin GTM. **Consentimiento básico**: sin aceptar no se carga GA ni se crean cookies. Al rechazar se borran las `_ga`. |
| Escena 3D | En móvil o con movimiento reducido, imagen estática WebP (no se descarga three.js). En escritorio, three.js se carga diferido, tras `load` e `requestIdleCallback`. |
| Rendimiento de la Home | El H1 (elemento LCP) se pinta sin animación por palabras. gsap, ScrollTrigger y los scripts propios van con `defer`, y el JS en línea se ejecuta al disparar `DOMContentLoaded`. |
| Fuentes | **Autoalojadas** en `assets/fonts/` (Archivo e IBM Plex Mono, licencia OFL, subconjuntos latin y latin-ext). Se precarga `archivo-300-900-latin.woff2`. Así se evita el CLS del cambio de fuente (0,28–0,36 con Google Fonts asíncrono) y no se envía la IP del visitante a Google. La Home lleva `@font-face` en línea y las páginas nuevas usan `/assets/fonts/fuentes.css`. **Los artículos, Quiénes somos y la lección siguen con Google Fonts** (pendiente de unificar). |
| Menú móvil | Botón de icono de 44 px con texto oculto «Menú». El menú abierto se superpone al contenido (sin cambiar la altura de la cabecera). No hay scroll horizontal de 320 a 768 px. |
| Asistente | En Netlify no hay modelo de IA (`window.claude` no existe). Se sustituye por un **asistente de reglas**: acepta escuela, planes, prueba, simulador y conceptos generales; rechaza qué comprar o vender, recomendaciones personalizadas y promesas de rentabilidad. El filtro de rechazo se evalúa antes que cualquier respuesta. |
| Simulador | Fuente única de datos `assets/cz-simulador.js`. Las semillas se recalibraron para que el ejemplo sea coherente: más riesgo implica mayor caída. Datos simulados: Prudente +8,9 % / −4,4 %; Equilibrada +9,5 % / −8,0 %; Atrevida +18,2 % / −22,7 %; S&P 500 simulado +12,8 % / −14,2 %. |
| Manifiesto | Opacidad inicial de las palabras: 0,14 → **0,6**. El contraste pasa de 1,41:1 a 5,79:1 en arena y 4,16:1 en oro (texto grande ≥ 3:1). |

## 4. Hallazgos de partida (web publicada, 02/12/2026, prueba técnica)

- **La web publicada no coincide con `main`.** Lo publicado tiene GTM, gtag y `cookies.js` que no están en el repo. El repo tiene la corrección `[hidden]` del asistente que lo publicado no tiene.
- **Asistente abierto al cargar**: `.cz-chat{display:flex}` anula `hidden`. En móvil tapa toda la Home. Capturas en `entregables/evidencias/partida/`.
- **Sin menú móvil**: `.nav ul{display:none}` por debajo de 980 px.
- **GA4 duplicado**, MEDIDO en red con Playwright de 13:04 a 13:13 UTC. Usó `utm_campaign=qa_ga4_20261202` y es una prueba técnica.
  - En la primera carga llegan **3 page_view** por página: uno sin estado de consentimiento (`gcd=13l3l3l3l1l`, el gtag directo) y otros con `G100`.
  - Las **cookies `_ga` se crean sin consentimiento** e incluso tras rechazar.
  - Tras «Rechazar», la recarga sigue enviando un page_view (`G100`).
  - Causa: GTM `GTM-MPFWSC4R`, cargado dos veces, más gtag.js directo.
- Datos de GA4 dados por el usuario (Chrome, 25/11/2026):
  - Tiempo real: 1 usuario (30 min), 2 page_view de la Home, first_visit ×1 y session_start ×1.
  - El informe principal mostraba 0 en los últimos 7 días y el aviso «sin datos en 48 h». **Discrepancia pendiente de reproducir y explicar.**
  - Eventos clave listados: close_convert_lead, purchase y qualify_lead. **No aparecía `generate_lead`.**
- 404 en `/blog/`, `/planes/`, `/aviso-legal/`, `/privacidad/` y `/cookies/`. El sitemap publicado y `og:url` apuntaban a `capitalzero-web.netlify.app` (el repo ya usa `capital-zero`).
- **Lighthouse móvil, mismo método** (Lighthouse 12 CLI, mobile, throttling simulado, `g/collect` bloqueado, 3 pasadas): rendimiento 58/72/57 (mediana **58**), LCP 3,0/1,9/3,7 s (mediana **3,0 s**), TBT 1,2–2,3 s. **Elemento LCP: el `<h1>` del hero**, no la escena 3D. Referencia del profesor: 65 y LCP 5,6 s.

## 5. Fuentes verificadas (VERIFICADO)

- **ECF, Banco de España.** Solo hay dos ediciones publicadas, 2016 (con CNMV) y 2021 (BdE), según la página «Midiendo la educación financiera». La ECF 2021 tuvo trabajo de campo del 2/11/2021 al 23/07/2022 y su informe se publicó en noviembre de 2023: https://www.bde.es/f/webbe/SES/AnalisisEconomico/Competencis_Financieras/EncuestaCompetencias_2021.pdf
  - Total 18–79 años: inflación 65 %, interés compuesto 41 %, diversificación 52 % (cuadro 2, 2021).
  - 18–34 años: 60 %, 44 % y **50 %** respectivamente.
  - El «19 % responde bien a las tres preguntas» que figuraba en Quiénes somos **no aparece en el informe**, así que se ha sustituido.
  - El inventario del INE (operación 37145) no se pudo leer; no se ha encontrado ninguna edición posterior a 2021.
- **CNMV, finfluencers** (sustituye el dato del Reino Unido):
  - Nota del **9/04/2026**: unos 100 perfiles revisados, alrededor de un 10 % con incumplimientos o posible asesoramiento sin autorización. https://www.cnmv.es/webservices/verdocumento/ver?t=%7b0ada4936-561e-4e5b-abde-c2a8802b1eb7%7d
  - Guía para inversores «Del like a la inversión», **29/04/2026**: https://www.cnmv.es/webservices/verdocumento/ver?t=%7b3132f541-e560-46eb-9099-92920b0ad6c2%7d
  - Guía para finfluencers, 25/05/2026: https://www.cnmv.es/webservices/verdocumento/ver?t=%7b0316466c-cbc2-44b3-bb8b-93544320c1bf%7d
  - Portal del inversor: https://www.cnmv.es/portal/Inversor/Indice
- **Santander**, estudio exploratorio de octubre de 2026 con jóvenes de 18 a 30 años: 42 % con interés muy alto y 12 % con conocimientos muy altos. La nota oficial bloquea el acceso automatizado (Incapsula), así que solo está verificado en prensa que la reproduce, y no se publica el tamaño de la muestra.
- **Value School** (valueschool.es, leído el 02/12/2026):
  - Summer Summit 2026: **online**, 125 €, 29/06/2026, matrícula cerrada.
  - Summer Summit 2023: becas para un máximo de **70 jóvenes de 18 a 25 años**, presenciales en Madrid (P.º de la Castellana 53), al mismo precio que la matrícula general; modalidad online para el resto (125 €).
  - /formacion/: cursos de 90 a 680 € y eventos gratuitos en modalidad online y presencial.
  - YouTube: @ValueSchoolYT. Pódcast en iVoox, Spotify y Apple.
  - Value4Young: talleres presenciales para escolares basados en juegos. Hay un videojuego en Roblox, «Tycoon Value City».
  - **No aparece «simulador», «cartera virtual» ni «paper trading»** en la home, /formacion/ ni la página del Summit 2026. El alcance de la búsqueda se limita a esas páginas más Value4Young.
- Cita de Buffett «empresa maravillosa a un precio justo…»: carta a los accionistas de Berkshire de 1989. Las «lecciones» del artículo son paráfrasis, no citas literales; así se indica en el texto.

## 6. Estado del trabajo (rama `cierre-proyecto`)

Hecho en local, sin desplegar:

- `assets/cz-analytics.js`: GA4 único con consentimiento y `czAnalytics.track`. Registro local de QA en `window.czEvents` y `?cz_debug=1` para DebugView.
- `cookies.js`: banner que llama a `czAnalytics.consent()`.
- `assets/cz-simulador.js`: datos y montaje del simulador.
- `assets/cz-asistente-reglas.js`: reglas del asistente.
- `assets/cz-paginas.css`: estilos de las páginas interiores.
- `assets/fonts/`: fuentes autoalojadas y `fuentes.css`.
- Parches reproducibles: `tools/parche_home.py` (Home), `tools/parche_rendimiento.py` (defer y fuentes), `tools/parche_paginas.py` (artículos, Quiénes somos y lección) y `tools/generar_paginas.py` (páginas nuevas). Los parches se aplican sobre el HTML original de `main` y fallan si no encuentran el texto esperado. No hay que volver a ejecutarlos sobre archivos ya parcheados.
- `assets/img/*.webp`: gráficos del simulador y del balance, generados con los mismos datos, y las imágenes estáticas de la escena.
- Páginas nuevas: `/blog/`, `/planes/`, `/prueba/` (landing con formulario accesible), `/prueba/gracias/`, `/simulador/`, `/legal/{aviso-legal,privacidad,condiciones,cookies}/` y `404.html`.
- Home parcheada:
  - Medición, title y meta para «cómo empezar a invertir», canonical absoluta y sin FAQPage.
  - Menú móvil, enlace «Saltar al contenido» y CTA a `/prueba/` con `data-track`.
  - H1 sin animación por palabras y escena diferida.
  - Manifiesto con contraste suficiente, pie legal real y asistente de reglas.
  - Copy ajustado a lo que la demo puede ofrecer.
- Artículos, Quiénes somos y lección:
  - Medición y navegación nuevas, y pie con enlaces legales.
  - Firma por área del equipo y enlaces a la CNMV y al BdE.
  - Imágenes con texto alternativo y un CTA por fase del journey.
  - Corrección de afirmaciones: cita de Markowitz atribuida, carteras con marcas sustituidas por las del simulador, Buffett revisado y datos de Quiénes somos verificados.
- `sitemap.xml`, `robots.txt` y `netlify.toml` actualizados.

Eventos GA4 (sin datos personales):

| Evento | Cuándo | Parámetros |
|---|---|---|
| `page_view` | Automático, solo con consentimiento | — |
| `cta_trial_click` | Clic en un CTA de prueba | `plan`, `cta_location` |
| `cta_simulator_click` / `cta_lesson_click` | CTA de artículos | `cta_location` |
| `simulator_use` | Primera vez que se elige cada cartera en una página | `preset`, `page_type` |
| `assistant_question` | Pregunta al asistente | `resultado` (aceptada, rechazada o sin_respuesta), `tema` |
| `generate_lead` | Una vez, al cargar `/prueba/gracias/` con el testigo `cz_lead_pendiente` de `sessionStorage`; el testigo se consume y recargar no duplica | `plan`, `cta_location`, `nivel`, `form_id=prueba_30_dias`, `lead_source=demo_web` |

El nombre y el email **no se guardan ni se envían**.

## 6 bis. Lighthouse móvil, mismo método (MEDIDO, prueba técnica en local, 02/12/2026)

Método: Lighthouse 12 CLI, `--form-factor=mobile`, throttling simulado, `g/collect` y GTM bloqueados. Las dos versiones se sirvieron con `tests/servidor_local.py` en la misma máquina, sin compresión. Informes en `entregables/evidencias/lighthouse/comparable_local/`.

| Versión | Pasadas | Rendimiento | LCP | TBT | CLS | Accesibilidad | SEO |
|---|---|---|---|---|---|---|---|
| Antes (copia de la Home publicada) | 3 | 75 | 3,17 s | 596 ms | 0,002 | 96 | 91 |
| Después (rama, versión final con fuentes autoalojadas) | 5 | **95** | **2,55 s** | 138 ms | 0,002 | 100 | 92 |

Notas:
- Las cifras son medianas.
- El elemento LCP es el `<h1>` en ambas versiones.
- Hubo una versión intermedia con Google Fonts asíncrono: LCP 1,70 s, pero CLS de hasta 0,36 por el cambio de fuente. Se descartó: un LCP bajo no compensa ese salto de diseño.
- El objetivo de LCP < 2,5 s **está al límite** (2,48–2,71 s). Margen pendiente: subconjunto de fuente más pequeño, CSS crítico más ligero y compresión (Netlify comprime y el servidor local no).
- **Falta medir sobre la URL publicada** tras desplegar. La referencia del profesor es 65 de rendimiento y LCP 5,6 s; la medición propia de la web publicada antes de los cambios dio 58 y 3,0 s (mediana de 3, en la nube).

## 7. Pendiente (necesita al usuario o al equipo)

- **PDF del profesor**, para contrastar la matriz de requisitos con la rúbrica real.
- **Nombres reales y bios** de los cuatro socios, en `tools/autores.json`. Después: `python3 tools/generar_paginas.py && python3 tools/parche_paginas.py` (el parche de páginas es para el HTML original: en un árbol ya parcheado, solo hay que actualizar la firma).
- **Herramientas con login**:
  - Google Trends: captura con consultas, geografía (España) y periodo.
  - Keyword Planner: volumen y competencia publicitaria.
  - Ubersuggest o Ahrefs: dificultad SEO y keywords por las que posicionan los competidores.
  - GA4: Tiempo real, DebugView e informes procesados; marcar `generate_lead` como evento clave.
- **Encuesta**: el instrumento está listo, pero no se distribuye sin acceso, respuestas y autorización. No se inventan resultados.
- **Misión 9 (imprevisto oficial)**: no se ha recibido. Solo hay plantilla, y cualquier ensayo se marca como SIMULACIÓN.
- **Despliegue**: decidir si `cierre-proyecto` se fusiona en `main`, que despliega en Netlify. Después, repetir sobre la URL publicada Lighthouse, la prueba de red de GA4 y la prueba UTM externa, y revisar los informes procesados de GA4.
- **GTM `GTM-MPFWSC4R`**: si el equipo lo quiere conservar, debe despublicar en el contenedor la etiqueta de GA4 para no duplicar, o volver a GTM y quitar gtag. No deben convivir.

## 10. Siguiente trabajo (en orden)

1. Volver a pasar la E2E completa y Lighthouse tras los últimos cambios; hacer commit.
2. Unificar las fuentes autoalojadas en artículos, Quiénes somos y lección (quitar Google Fonts, incluida la variante itálica).
3. Generar los documentos en `entregables/`. No se ha hecho todavía ninguno:
   - **Matriz inicial de requisitos**: una fila por requisito y por observación del profesor, con misión, estado, evidencia, acción web, acción documental y criterio de cierre.
   - **Dossier** del Hito A: ficha de marca, personas, Trends pendiente, encuesta (instrumento), 3–5 evidencias, competencia con Value School y precio.
   - **Customer journey único**: etapa, canal, contenido, CTA y KPI.
   - **SEO**: diccionario, keyword map, competencia, auditoría antes/después y dos fichas SEO.
   - **Social Media Pack**: calendario maestro de un mes, objetivos SMART y ocho piezas.
   - **SEM**: grupos, keywords, concordancias, negativas, anuncios con UTM, presupuesto y escenario ESTIMADO.
   - **Conversión**: landing, diagrama de flujo y email de seguimiento (ya está en `/prueba/gracias/`).
   - **Plan de medición y dashboard**: tabla de objetivo, KPI, fórmula, fuente, frecuencia, responsable, meta y umbral; separa campaña, prueba técnica y estimado; «sin datos» si el denominador es 0; tres decisiones por escenario.
   - **Diario**: herramienta → dato → interpretación → decisión.
   - **Defensa**: pitch de 15 minutos, reparto por persona, demo y preguntas.
   - **Plantilla de la misión 9**.
   - **Portfolio** de 15 páginas como máximo y **matriz final** de los hitos A–E y los 10 criterios, distinguiendo publicado, listo para aplicar y pendiente.
4. Hacer las cinco capturas UX comentadas a partir de `entregables/evidencias/e2e_local/ux*.png` y el mapa web.
5. Con permiso del usuario, fusionar en `main` (despliega). Después:
   - Repetir la prueba de red de GA4 (`tests/ga4_red.js`) y Lighthouse sobre la URL publicada.
   - Hacer la prueba UTM externa (por ejemplo, `?utm_source=prueba_externa&utm_medium=test&utm_campaign=qa_utm_AAAAMMDD&utm_content=articulo_diversificacion`) y revisar Tiempo real, DebugView (`?cz_debug=1`) y los informes procesados.
   - Marcar `generate_lead` como evento clave en GA4 (lo hace el equipo, que es quien tiene acceso).

## 8. Cómo trabajar y probar

```bash
python3 tests/servidor_local.py . 8080                              # servidor tipo Netlify (index.html por carpeta, 404.html)
node tests/asistente.test.js                                        # límites del asistente (19/19)
node tests/ga4_red.js https://capital-zero.netlify.app salida.json "/,/blog/"   # prueba de red GA4 en la web publicada (envía hits reales: etiquetar como técnica)
node tests/capturas_partida.js <url> <carpeta>                    # capturas de escritorio y móvil de las rutas
node tests/e2e_cierre.js http://127.0.0.1:8080 entregables/evidencias/e2e_local   # rutas, consentimiento, conversión, anclas, simulador, asistente
python3 tools/generar_graficos.py                                   # regenera las WebP desde cz-simulador.js (requiere matplotlib)
python3 tools/generar_paginas.py                                    # regenera las páginas interiores nuevas
```

- Las pruebas E2E interceptan `google-analytics.com/g/collect` y responden en local: **no envían datos a la propiedad real**.
- GA4 envía por lotes: hay que esperar unos 6 s antes de contar hits o cambiar de página.
- Lighthouse comparable: CLI 12, `--form-factor=mobile`, throttling simulado por defecto, `--blocked-url-patterns='*google-analytics.com/g/collect*'`, 3 pasadas, mediana. Medir antes y después con el mismo método y la misma máquina.
- Para cambiar el simulador: editar `assets/cz-simulador.js`, regenerar los gráficos y las páginas, y volver a pasar la E2E, que comprueba que tarjetas, texto e imágenes coinciden.
- Red de la sesión en la nube: se permitieron los hosts de Netlify, los CDN, GA4, CNMV, BdE, INE, Value School, Santander y Finanzas para Todos. Google Trends y las herramientas SEO no están permitidas ni accesibles sin login.

## 9. Evidencias guardadas en el repo

`entregables/evidencias/` contiene:
- `partida/`: capturas de escritorio y móvil de la web publicada antes de los cambios, y el HTML publicado guardado como `.txt` para que no ejecute GA si se sirve.
- `lighthouse/antes_publicado/`: Lighthouse sobre la URL publicada (58 y 3,0 s).
- `lighthouse/comparable_local/`: antes y después con el mismo método.
- `ga4/`: prueba de red de GA4 sobre la web publicada, en JSON y TXT.
- `e2e_local/`: resultados de la E2E y capturas UX.
- `fuentes/`: PDF de la ECF 2021 y notas de la CNMV, y textos extraídos de Value School y del BdE.

Netlify sirve `/entregables/` con `noindex`. `CLAUDE.md`, `README.md`, `/tools/` y `/tests/` devuelven 404 en la web publicada.
