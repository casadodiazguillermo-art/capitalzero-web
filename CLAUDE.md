# CLAUDE.md · CapitalZero (cierre del «Digital Launch Challenge»)

Contexto para cualquier sesión que trabaje en este repositorio. Escrito el 2 de diciembre de 2026 a partir de la sesión de cierre del proyecto; actualizado el 02/12/2026 por la tarde (segunda sesión: PDF del profesor, nombres del equipo y entregables) y el 04/12/2026 (relevo).

## 0. Cómo retomar en otra sesión (leer primero)

**Estado a 15/12/2026 (vigente; manda sobre todo lo que sigue)**

- **Enunciado vigente**: «Digital Launch Challenge: lo que tenéis que entregar». Pide ocho piezas, 6 publicaciones, 2 vídeos cortos terminados y un portfolio de unas 15 páginas sin anexos. Se entrega el **17/12/2026**. Sustituye al PDF de las misiones 0–9 y los hitos A–E que se cita más abajo.
- Versión final publicada en `main` el 15/12/2026, con permiso del usuario (fast-forward desde `entrega-final`). **`main` publica en Netlify: no se toca sin confirmación explícita del usuario.**
- Hecho: portfolio y anexos reorganizados por las ocho piezas; «Contacto» en el menú; galería con 16 vídeos en `entregables/videos/` (`tools/generar_galeria_videos.py`); prueba de GA4 del 15/12 (`evidencias/ga4/qa_utm_20261215_REGISTRO.md`); margen lateral corregido en `assets/cz-paginas.css` (`.page-head` y `.section` lo anulaban en móvil).
- Anexos renombrados: `01_dossier_marca_cliente.md` (antes `01_dossier_hito_A.md`) y `10_caso_practico.md` (antes `10_mision9_plantilla.md`).
- Estadísticas de TikTok del 7 al 13/12/2026 incluidas (portfolio p. 10, anexo 05 §6, Excel): dato orgánico de toda la cuenta, no de campaña.
- Si cambia `assets/cz-paginas.css`, hay que subir el `?v=` de los enlaces: Netlify guarda `/assets/` una semana en caché.
- `generate_lead` ya es evento clave. GTM: asunto resuelto, ninguna página lo carga.
- `tools/generar_dashboard.py` guarda también los resultados de las fórmulas. Si se añaden filas «Campaña», hay que recalcular y guardar en Excel.
- Sin hacer: informe procesado de GA4 (desde el 17/12 a las 15:31), Keyword Planner, Trends, encuesta. Están declarados como límites. La prueba E2E (63/63) es del 02/12 y no se ha repetido tras los cambios del 15/12.

**Publicación del 04/12/2026 (histórico)**

- **Repo canónico: `casadodiazguillermo-art/capitalzero-web`**, el que despliega Netlify (`main` → https://capital-zero.netlify.app/). El de `rubenretuertagamarra-cell` queda como histórico.
- Con confirmación del usuario se publicó el cierre: fast-forward `c6a971b → bf3c9d2` en `main`. Netlify lo desplegó solo en unos 2 min: no había bloqueo de publicación. Netlify inyecta en el HTML `/.netlify/scripts/hud?variant=public` (insignia «Powered by Netlify»), que no está en el repo.
- Medido sobre la URL publicada (MEDIDO, prueba técnica):
  - GA4 en red (`tests/ga4_red.js`, `QA_CAMPAIGN=qa_ga4_20261204`, 7 rutas × 3 estados): todas 200; sin elegir o al rechazar, 0 hits y 0 cookies `_ga`; al aceptar, 1 `page_view` y 1 por recarga (`gcs=G101`). Evidencia en `entregables/evidencias/ga4/ga4_red_publicado_20261204.*`.
  - Lighthouse (mismo método, 3 pasadas, mediana): Home **80**, LCP **2,26 s**, TBT 447 ms, CLS 0,005 (máx. 0,284), accesibilidad/BP/SEO 100. Artículo de diversificación **99**, LCP 1,98 s. Evidencia y lectura en `entregables/evidencias/lighthouse/publicado_20261204/RESUMEN.md`.
  - La Home **no llega a la meta ≥ 90**: siguiente mejora propuesta, diferir gsap/ScrollTrigger y aligerar el JS en línea (sin aplicar).
- Actualizados `03_web_ux.md` §4, `08_medicion_dashboard.md`, `00_matriz_requisitos.md` (leyenda y filas de publicación), portfolio (páginas 6, 12, 14 y 15), anexos HTML y PDF.
- Se trabaja en ramas (p. ej. `cierre-mediciones`); **`main` despliega: no se toca sin confirmación explícita del usuario.**
- Pendiente de §10.1: prueba UTM externa y revisión de GA4 (Tiempo real, DebugView, informes a 48 h), que necesitan el login del equipo.

**Actualización del 04/12/2026 por la tarde (leer antes que el relevo)**

- Con confirmación del usuario se fusionó `cierre-proyecto` en `main` de este repo (fast-forward `449890c → 1411c45`). Antes, en local: E2E 63/63 y asistente 19/19.
- **Ese push no publica nada.** El sitio de Netlify `capital-zero` está vinculado a **`casadodiazguillermo-art/capitalzero-web`** (rama `main`), no a este repo. Por eso la web publicada nunca coincidió con este `main`.
- El `main` de ese repo divergió en `fbc0a11` con 7 commits: GTM `GTM-MPFWSC4R`, banner de cookies, gtag directo y el PR #4 (diálogo de prueba en demo, 25/11/2026).
- **El PR #4 tampoco está publicado.** El despliegue de producción vigente es del 03/11/2026 (`f56d4f4`, deploy `6aea1b8c1d0a517111432e6a`). En Netlify parece que la publicación automática está bloqueada o los despliegues fallan desde el 25/11. Hay que revisarlo en Netlify (Deploys) antes de dar la web por publicada.
- En la rama `claude/epic-volta-dtxln0` de este repo está `d86460e`: une el historial de ese repo (`c6a971b`) con estrategia *ours*. El contenido es idéntico al del cierre y ese repo puede avanzar por **fast-forward**, sin conflictos. Si se fusionara normalmente, habría conflictos en la Home, los artículos, la lección, Quiénes somos y `cookies.js`; se resuelven a favor del cierre, que sustituye la medición duplicada.
- Para publicar, desde un clon de `casadodiazguillermo-art/capitalzero-web`: `git fetch https://github.com/rubenretuertagamarra-cell/capitalzero-web claude/epic-volta-dtxln0 && git push origin FETCH_HEAD:main`. Una sesión en la nube no puede tener los dos repos a la vez, porque se llaman igual: hay que abrir otra sesión con ese repo como fuente. Después: desbloquear la publicación en Netlify si hace falta, y medir GA4 y Lighthouse sobre la URL publicada (§10).
- La Oficina BA·IA del usuario (artefacto) tiene un proyecto «CapitalZero» con el estado del cierre por especialista.

**Relevo del 04/12/2026 (estado exacto)**

- La rama `cierre-proyecto` está **subida a GitHub** y al día con `origin/cierre-proyecto`. Contiene `main` (`449890c`) más 5 commits del cierre, así que la fusión sería un *fast-forward* sin conflictos.
- `main` **no se ha tocado**: la web publicada sigue siendo la de partida (GTM duplicado, asistente abierto, 404 en `/blog/` y `/planes/`, etc.).
- **Pregunta abierta al usuario**: «¿Fusiono `cierre-proyecto` en `main` para publicar?». Sin un «sí» explícito, no se fusiona ni se hace push a `main`.
- Todo lo que depende de la IA está hecho: web, pruebas (E2E 63/63, asistente 19/19), Lighthouse local, auditoría SEO, los 13 documentos de `entregables/`, dashboard, 24 piezas sociales y portfolio PDF de 15 páginas. Lo que queda es del equipo (§7) o va después del despliegue (§10).
- Si una sesión en la nube no puede clonar o hacer push (403), el repo no está en las fuentes de la sesión: hay que añadirlo (en claude.ai/code, con `add_repo` o desde la configuración de la sesión) antes de trabajar.

1. Clona el repo y cambia a la rama de trabajo: `git clone https://github.com/rubenretuertagamarra-cell/capitalzero-web && cd capitalzero-web && git checkout cierre-proyecto`.
2. Arranca el servidor local con `python3 tests/servidor_local.py . 8080` y pasa `node tests/e2e_cierre.js http://127.0.0.1:8080 entregables/evidencias/e2e_local`. Última E2E: **63/63 el 02/12/2026**, después de todos los cambios de la web.
3. Sigue la lista de la sección 10 («Siguiente trabajo»), en orden.
4. Si la sesión es en la nube, la red debe permitir `capital-zero.netlify.app`, `cdnjs.cloudflare.com`, `www.googletagmanager.com`, `*.google-analytics.com` (región 1 y www) y, para fuentes, `www.cnmv.es`, `www.bde.es` y `valueschool.es`. Playwright y Chromium vienen preinstalados. Lighthouse se instala con `npm i lighthouse@12` en una carpeta temporal y se ejecuta con `CHROME_PATH=/opt/pw-browsers/chromium`.
5. Prompt sugerido para la nueva sesión: «Lee CLAUDE.md y continúa el cierre de CapitalZero desde la sección 10. No toques `main` sin preguntarme».

## 1. Qué es esto

- **Proyecto académico** de Marketing Digital (Grado en Business Analytics): «Digital Launch Challenge». La marca ficticia es **CapitalZero**, una escuela de inversión online para jóvenes.
- Estructura de la asignatura: misiones 0–9, hitos A–E, rúbrica de 10 criterios (1 punto cada uno) y diez entregables. La **fuente de verdad es el PDF del profesor** («Digital Launch Challenge», Dr. José Manuel Martín Herrero, UNIE Universidad, curso 2026/2027), compartido el 02/12/2026 en la sesión. **No está en el repo**: su contenido está volcado fila a fila en `entregables/00_matriz_requisitos.md`.
- Los diez entregables son portfolio, web, blog, Social Media Pack, SEM, conversión, SEO, dashboard, diario y defensa. Portfolio con un **máximo recomendado de 15 páginas sin contar anexos** (los anexos se permiten).
- **Equipo** (autoría en la web): Ruben Retuerta Gamarra (Estrategia y posicionamiento; artículo de Buffett), Guillermo Casado Diaz (Web y SEO; artículo del balance), Pol Sanabria Gris (Contenidos y redes; artículo de diversificación) y Manuel Flores Clemente (Medios pagados y analítica). Datos en `tools/autores.json`; se aplican con `python3 tools/parche_autores.py` (idempotente).
- Web publicada: https://capital-zero.netlify.app/ (Netlify, sitio estático, `publish = "."`).
- Prototipo anterior (artifact de claude.ai): https://claude.ai/artifact/3gM9mg26EmeKmGeDHQgUyQ
- Repo: `rubenretuertagamarra-cell/capitalzero-web`. El README dice que `main` se despliega solo en Netlify, pero **no es así**: Netlify está vinculado a `casadodiazguillermo-art/capitalzero-web` (ver la actualización del 04/12/2026 en la §0).

## 2. Reglas de trabajo (no negociables)

- **No inventar** fuentes, capturas, volúmenes de búsqueda, resultados de encuesta, conversiones ni resultados de campaña. Si falta un dato, se escribe «pendiente» y se explica qué hace falta para obtenerlo.
- Usar siempre las **cuatro etiquetas** (convención del equipo; el PDF no las nombra, pero la misión 8 pide distinguir datos reales y estimados):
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
| Fuentes | **Autoalojadas** en `assets/fonts/` (Archivo normal e itálica e IBM Plex Mono, licencia OFL, subconjuntos latin y latin-ext). Se precarga `archivo-300-900-latin.woff2`. Así se evita el CLS del cambio de fuente (0,28–0,36 con Google Fonts asíncrono) y no se envía la IP del visitante a Google. La Home lleva `@font-face` en línea; el resto de páginas usan `/assets/fonts/fuentes.css`. **Ya no queda Google Fonts en ninguna página** (`tools/parche_fuentes_paginas.py`). |
| Menú móvil | Botón de icono de 44 px con texto oculto «Menú». El menú abierto se superpone al contenido (sin cambiar la altura de la cabecera). No hay scroll horizontal de 320 a 768 px. |
| Asistente | En Netlify no hay modelo de IA (`window.claude` no existe). Se sustituye por un **asistente de reglas**: acepta escuela, planes, prueba, simulador y conceptos generales; rechaza qué comprar o vender, recomendaciones personalizadas y promesas de rentabilidad. El filtro de rechazo se evalúa antes que cualquier respuesta. |
| Simulador | Fuente única de datos `assets/cz-simulador.js`. Las semillas se recalibraron para que el ejemplo sea coherente: más riesgo implica mayor caída. Datos simulados: Prudente +8,9 % / −4,4 %; Equilibrada +9,5 % / −8,0 %; Atrevida +18,2 % / −22,7 %; S&P 500 simulado +12,8 % / −14,2 %. |
| Competidores | Value School (directo) y **Finanzas para Todos** (sustituto gratuito: CNMV, BdE y Ministerio). La misión 0 pide dos. |
| SEO on-page | Meta descriptions ≤ 155 caracteres con la keyword al inicio; title de la lección «Peor caída (drawdown): lección gratis» (`tools/parche_seo_meta.py`). Auditoría reproducible: `python3 tools/auditoria_seo.py`. |
| Contacto | Se mantiene como sección `/quienes-somos/#contacto`, enlazada en el pie. Decisión abierta del equipo: subirlo a la navegación o crear `/contacto/`. |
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
- **Santander**, nota de prensa oficial del **2/10/2026** (leída el 02/12/2026 con un agente de fetch; curl la bloquea con Incapsula): https://www.santander.com/es/sala-de-comunicacion/notas-de-prensa/2026/10/solo-uno-de-cada-diez-jovenes-consultados-por-santander-cree-tener-conocimientos-elevados-sobre-inversion-pese-al-interes-por-aprender
  - Estudio exploratorio con jóvenes de 18 a 30 años: 42 % con interés muy elevado por la inversión y **12 %** con conocimientos muy altos (el titular dice «uno de cada diez»; el cuerpo, 12 %). También: 13 % con conocimientos financieros altos y 67 % cree que serán muy importantes. Sin tamaño de muestra.
- **Finanzas para Todos** (finanzasparatodos.es, leído el 02/12/2026; textos en `evidencias/fuentes/finanzasparatodos.es_*.txt`): Plan de Educación Financiera de la CNMV, el BdE y el Ministerio de Economía. Gratuito; calculadoras de finanzas personales, guías, vídeos, pódcast, curso de criptoactivos (180 min) y programa escolar. No aparece «simulador», «cartera virtual» ni «bolsa» en las páginas guardadas.
- **On-page de competidores** (`evidencias/seo/competencia_onpage_20261202.txt`): Value School sin meta description y con varios H1; Finanzas para Todos sin meta description y con title «¿Cómo invertir mi dinero?».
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
- **Cierre del 02/12/2026** (mismo método, 3 pasadas, informes HTML y `RESUMEN.md` en `entregables/evidencias/lighthouse/cierre_20261202/`): Home 94 / LCP 2,48 s / TBT 167 ms / CLS 0,002 / accesibilidad 100 / SEO 100. Artículo de diversificación antes (Google Fonts) → después: 91 → 98, LCP 3,37 → 2,10 s, CLS máx. 0,218 → 0, accesibilidad 96 → 100, SEO 92 → 100.
- **Medido sobre la URL publicada el 04/12/2026**: Home 80 / LCP 2,26 s; artículo 99 / 1,98 s (`lighthouse/publicado_20261204/`). Antes del despliegue: la referencia del profesor es 65 de rendimiento y LCP 5,6 s; la medición propia de la web publicada antes de los cambios dio 58 y 3,0 s (mediana de 3, en la nube).

## 7. Pendiente (necesita al usuario o al equipo)

- **Fusión en `main`** (pendiente de la confirmación del usuario): despliega la web en Netlify. La rama ya está subida (el 403 del 02/12/2026 se resolvió añadiendo el repo a la sesión; no se usó ningún bundle).
- **Herramientas con login**: Google Trends (captura España, 12 meses), Keyword Planner (volumen y CPC: sustituye el CPC ESTIMADO del SEM), Ubersuggest o Ahrefs, Search Console y GA4 (Tiempo real, DebugView, informes; marcar `generate_lead` como evento clave).
- **Encuesta**: instrumento de 10 preguntas en `entregables/01_dossier_marca_cliente.md` §6. No se distribuye sin acceso, respuestas y autorización. No se inventan resultados.
- **Perfiles sociales**: crear Instagram y TikTok (usuario propuesto `capitalzero.es`, disponibilidad sin comprobar) y publicar las piezas de `entregables/social/`.
- **Misión 9 (imprevisto oficial)**: no se ha recibido. Plantilla en `entregables/10_mision9_plantilla.md`; cualquier ensayo se marca como SIMULACIÓN.
- **Despliegue**: decidir si `cierre-proyecto` se fusiona en `main`, que despliega en Netlify. Después, repetir sobre la URL publicada Lighthouse, la prueba de red de GA4 y la prueba UTM externa, y revisar los informes procesados de GA4.
- **GTM `GTM-MPFWSC4R`**: si el equipo lo quiere conservar, debe despublicar en el contenedor la etiqueta de GA4 para no duplicar, o volver a GTM y quitar gtag. No deben convivir.
- **Decisiones abiertas**: contacto en la navegación o `/contacto/`; quién lidera la defensa del imprevisto; imagen para el artículo de Buffett; los dos artículos planificados (interés compuesto y PER).

## 10. Siguiente trabajo (en orden)

1. Con permiso del usuario, fusionar `cierre-proyecto` en `main` (despliega). Después: `tests/ga4_red.js` y Lighthouse sobre la URL publicada (actualizar `03_web_ux.md` §4, `08_medicion_dashboard.md` y la página 6 y 12 del portfolio), prueba UTM externa y revisión de GA4.
2. Cuando el equipo aporte volúmenes y CPC: actualizar `04_seo.md` §1–2, `06_sem.md` §7, la hoja «Escenario SEM» (`python3 tools/generar_dashboard.py` y editar supuestos) y el diario.
3. Cuando llegue la misión 9: rellenar la plantilla, aplicar al menos un cambio y añadir una página o anexo al portfolio.
4. Regenerar los entregables tras cualquier cambio: `python3 tools/generar_entregables.py` (HTML de los anexos) y `node tools/generar_portfolio_pdf.js http://127.0.0.1:8080` (PDF; avisa si una página desborda).

### Entregables generados (02/12/2026)

`entregables/`: `00_matriz_requisitos.md` (PDF fila a fila, diferencias con lo supuesto) · `01_dossier_hito_A.md` · `02_customer_journey.md` · `03_web_ux.md` · `04_seo.md` · `05_contenidos_y_social.md` · `06_sem.md` · `07_conversion.md` · `08_medicion_dashboard.md` · `09_diario_herramientas.md` · `10_mision9_plantilla.md` · `11_defensa.md` · `12_uso_ia.md` · `dashboard_capitalzero.xlsx` (`tools/generar_dashboard.py`) · `social/` (24 PNG + plantillas en `social/fuente/`, `tools/generar_piezas_sociales.js`) · `portfolio/portfolio_capitalzero.{html,pdf}` (15 páginas) · `html/` (anexos en HTML, `tools/generar_entregables.py`).

## 8. Cómo trabajar y probar

```bash
python3 tests/servidor_local.py . 8080                              # servidor tipo Netlify (index.html por carpeta, 404.html)
node tests/asistente.test.js                                        # límites del asistente (19/19)
node tests/ga4_red.js https://capital-zero.netlify.app salida.json "/,/blog/"   # prueba de red GA4 en la web publicada (envía hits reales: etiquetar como técnica)
node tests/capturas_partida.js <url> <carpeta>                    # capturas de escritorio y móvil de las rutas
node tests/e2e_cierre.js http://127.0.0.1:8080 entregables/evidencias/e2e_local   # rutas, consentimiento, conversión, anclas, simulador, asistente
python3 tools/auditoria_seo.py > entregables/evidencias/seo/auditoria_seo.md      # auditoría SEO antes/después
python3 tools/generar_dashboard.py                                  # dashboard Excel (recalcular con LibreOffice para ver valores)
node tools/generar_piezas_sociales.js http://127.0.0.1:8080         # piezas sociales PNG desde plantillas
python3 tools/generar_entregables.py                                # anexos .md → HTML (requiere pip install markdown)
node tools/generar_portfolio_pdf.js http://127.0.0.1:8080           # portfolio PDF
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
- `fuentes/`: PDF de la ECF 2021 y notas de la CNMV, y textos extraídos de Value School, del BdE y de Finanzas para Todos.
- `seo/`: auditoría antes/después (`auditoria_seo.md` y `.json`) y análisis on-page de los competidores.
- `lighthouse/cierre_20261202/`: Lighthouse de cierre (Home y artículo antes/después) con `RESUMEN.md`.

Netlify sirve `/entregables/` con `noindex`. `CLAUDE.md`, `README.md`, `/tools/` y `/tests/` devuelven 404 en la web publicada.
