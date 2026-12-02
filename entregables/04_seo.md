# SEO · Hito B, misión 3 (y fichas SEO de la misión 4)

Responsable: Guillermo Casado Diaz (Web y SEO). Fecha: 02/12/2026.

**Límite honesto**: no hay volúmenes de búsqueda ni dificultad. Keyword Planner, Google Trends y Ubersuggest o Ahrefs necesitan una cuenta con sesión iniciada, y no se han podido usar. La intención de búsqueda y la prioridad son HIPÓTESIS del equipo. **No hay ninguna cifra de volumen en este documento.** Qué falta para cerrarlo está en §6.

## 1. Diccionario de palabras clave por intención

Intención: **I** informacional, **C** comercial (investiga opciones), **T** transaccional, **N** navegacional (marca).

| Keyword | Intención | Etapa | Página destino | Prioridad (HIPÓTESIS) | Volumen | Uso |
|---|---|---|---|---|---|---|
| cómo empezar a invertir | I | Descubrimiento | `/` | Alta | Pendiente | SEO + SEM |
| cómo empezar a invertir con poco dinero | I | Descubrimiento | `/` | Media | Pendiente | SEO |
| aprender a invertir | I | Descubrimiento | `/blog/` | Alta | Pendiente | SEO + SEM |
| lecciones de warren buffett | I | Descubrimiento | `/blog/buffett/` | Media | Pendiente | SEO |
| qué es el drawdown · peor caída inversión | I | Descubrimiento | `/leccion/` | Baja | Pendiente | SEO |
| cómo diversificar una cartera de inversión | I | Consideración | `/blog/diversificacion/` | Alta | Pendiente | SEO |
| cómo analizar el balance de una empresa | I | Consideración | `/blog/balance/` | Alta | Pendiente | SEO |
| ratios financieros del balance | I | Consideración | `/blog/balance/` | Media | Pendiente | SEO (secundaria) |
| simulador de bolsa | C | Consideración | `/simulador/` | Alta | Pendiente | SEO + SEM |
| simulador de bolsa con dinero virtual · cartera virtual | C | Consideración | `/simulador/` | Alta | Pendiente | SEO + SEM |
| curso de inversión online | C | Conversión | `/planes/` | Alta | Pendiente | SEM |
| curso de bolsa para principiantes | C | Conversión | `/planes/` | Media | Pendiente | SEM |
| escuela de inversión online | C | Conversión | `/` | Media | Pendiente | SEM |
| curso de inversión gratis · prueba gratuita | T | Conversión | `/prueba/` | Media | Pendiente | SEM |
| capitalzero | N | Todas | `/` | — | Pendiente | Marca |

**Negativas de SEO y SEM** (intenciones que no queremos captar): «qué acciones comprar», «mejores acciones», «señales de trading», «invertir en cripto», «bróker», «abrir cuenta de valores», «ganar dinero rápido». Van contra el posicionamiento «formación, no asesoramiento» y se reutilizan en `06_sem.md`.

## 2. Keyword map (una keyword principal por URL, sin canibalización)

| URL | Keyword principal | Secundarias | Title actual | H1 |
|---|---|---|---|---|
| `/` | cómo empezar a invertir | aprender a invertir desde cero; escuela de inversión online | Cómo empezar a invertir desde cero · CapitalZero | Aprende a invertir antes de arriesgar tu primer euro. |
| `/simulador/` | simulador de bolsa | dinero virtual; cartera de práctica; S&P 500 | Simulador de bolsa con dinero virtual (demo) · CapitalZero | Simulador de bolsa con dinero virtual |
| `/blog/` | aprender a invertir | blog de inversión para principiantes | Blog para aprender a invertir desde cero · CapitalZero | Aprende a invertir, paso a paso |
| `/blog/diversificacion/` | cómo diversificar una cartera de inversión | tipos de diversificación; riesgo sistemático | Cómo diversificar una cartera de inversión · CapitalZero | Cómo diversificar una cartera de inversión |
| `/blog/balance/` | cómo analizar el balance de una empresa | ratios financieros; activo, pasivo y patrimonio neto | Cómo analizar el balance de una empresa · CapitalZero | Cómo analizar el balance de una empresa |
| `/blog/buffett/` | lecciones de Warren Buffett | value investing; margen de seguridad | Warren Buffett: 10 lecciones de inversión · CapitalZero | Warren Buffett: 10 lecciones de inversión |
| `/leccion/` | peor caída (drawdown) | qué es el drawdown | Peor caída (drawdown): lección gratis · CapitalZero | La peor caída |
| `/planes/` | (comercial) planes y precios | curso de inversión online | Planes y precios: Starter, Pro y Elite · CapitalZero | Elige cómo quieres aprender |
| `/prueba/` | prueba gratuita | — | Solicita tu prueba gratuita de 30 días · CapitalZero | Solicita tu prueba gratuita de 30 días |

La Home tiene la keyword en el title, la meta description y la primera frase del texto («Si no sabes **cómo empezar a invertir**…»), pero no en el H1. Se decidió mantener el H1 de marca: es el elemento LCP y el mensaje principal.

## 3. Competencia: qué keywords trabajan

Método: análisis on-page (title, meta description, H1 y H2) de las páginas públicas, leído con curl el 02/12/2026. VERIFICADO; evidencia en `evidencias/seo/competencia_onpage_20261202.txt`. **No incluye posiciones ni volúmenes**: para eso hace falta Ubersuggest o Ahrefs (pendiente).

| Competidor | Lo que trabaja (title, H1 y H2) | Debilidades on-page observadas | Oportunidad para CapitalZero |
|---|---|---|---|
| Value School | Marca («Inversión Consciente»); blog con temas como «Cómo saber si una acción está cara o barata», «Interés compuesto…», «Plan de pensiones o fondo…»; rutas y eventos | Sin meta description; varios H1 por página (carrusel); title de /formacion/ genérico («Formacion Segunda») | Compite en análisis de empresas: nuestro artículo del balance debe ser más práctico (ejemplo resuelto y checklist). No trabajan «simulador» |
| Finanzas para Todos | «¿Cómo invertir mi dinero?», «Herramientas» (calculadoras de presupuesto, objetivos y ahorro-inversión), educación escolar | Sin meta description; H1 genéricos («Blog», «Herramientas») | Autoridad institucional en «cómo invertir»: no competir de frente en la consulta genérica; enlazarles como fuente fiable (CNMV y BdE) y diferenciarse con la práctica (simulador) |

**Decisión**: priorizar «simulador de bolsa con dinero virtual» y las consultas de Consideración (diversificar, balance), donde ninguno de los dos competidores tiene una página específica en lo revisado, frente a la consulta genérica «cómo invertir», donde Finanzas para Todos tiene autoridad institucional.

## 4. Fichas SEO de los dos artículos principales (misión 4)

### Ficha 1 · `/blog/diversificacion/`

| Campo | Valor |
|---|---|
| Keyword principal | cómo diversificar una cartera de inversión |
| Secundarias | tipos de diversificación; riesgo sistemático y específico; cartera diversificada |
| Intención y etapa | Informacional · Consideración |
| Pilar | Construir cartera |
| Persona | Daniel (y Lucía) |
| Title (56 caracteres) | Cómo diversificar una cartera de inversión · CapitalZero |
| Meta description (152 caracteres) | Cómo diversificar una cartera de inversión: qué riesgo elimina y cuál no, los 5 tipos de diversificación y 3 carteras para practicar con dinero virtual. |
| URL | `/blog/diversificacion/` (corta, sin fecha) |
| H1 | Cómo diversificar una cartera de inversión (keyword exacta) |
| H2 | ¿Por qué la diversificación es tu mejor aliada? · Entendiendo el riesgo y la volatilidad · Tipos de diversificación · Construcción de una cartera diversificada · Ejemplos prácticos: tres carteras para probar en el simulador · Errores comunes en diversificación · Ahora, compara las tres carteras |
| Extensión | ≈1.540 palabras |
| Enlaces internos | `/simulador/`, `/leccion/`, `/blog/balance/`, `/blog/buffett/`, `/blog/`, `/quienes-somos/#equipo` |
| Enlaces externos (autoridad) | ECF 2021 del Banco de España; portal del inversor de la CNMV |
| Imagen y alt | `simulador-rentabilidad-vs-peor-caida-tres-carteras.webp` (WebP, carga diferida), alt con las cifras del gráfico |
| Datos estructurados | BlogPosting (autor Person: Pol Sanabria Gris), BreadcrumbList |
| CTA y medición | «Prueba el simulador» → `/simulador/` · evento `cta_simulator_click` (`cta_location=articulo_diversificacion`) |
| Cambios aplicados | H1 alineado con la keyword («tu cartera» → «una cartera»); cita de Markowitz atribuida; dato del BdE con fuente; carteras con marcas sustituidas por las del simulador; meta 164 → 152 caracteres con la keyword al inicio; firma con nombre |

### Ficha 2 · `/blog/balance/`

| Campo | Valor |
|---|---|
| Keyword principal | cómo analizar el balance de una empresa |
| Secundarias | ratios financieros (liquidez, endeudamiento, solvencia y ROE); activo, pasivo y patrimonio neto |
| Intención y etapa | Informacional · Consideración (hacia Conversión) |
| Pilar | Analizar empresas |
| Persona | Daniel |
| Title (53 caracteres) | Cómo analizar el balance de una empresa · CapitalZero |
| Meta description (151 caracteres) | Cómo analizar el balance de una empresa: activo, pasivo y patrimonio neto, los 4 ratios clave (liquidez, deuda, solvencia y ROE) y un ejemplo resuelto. |
| URL | `/blog/balance/` |
| H1 | Cómo analizar el balance de una empresa (keyword exacta) |
| H2 | ¿Qué es el balance empresarial? · Estructura del balance: los tres pilares · Ratios financieros fundamentales · Análisis práctico: ejemplo real · Errores comunes al analizar balances · Conclusión: tu checklist de análisis · Analiza empresas reales, sin arriesgar dinero |
| Extensión | ≈1.280 palabras |
| Enlaces internos | `/prueba/?plan=pro`, `/leccion/`, `/blog/diversificacion/`, `/blog/buffett/`, `/blog/` |
| Enlaces externos | Portal del inversor de la CNMV |
| Imagen y alt | `balance-empresa-ejemplo-activo-pasivo-patrimonio-neto.webp`, alt que describe las dos barras y sus cifras |
| Datos estructurados | BlogPosting (autor Person: Guillermo Casado Diaz), BreadcrumbList |
| CTA y medición | «Solicita la prueba Pro» → `/prueba/?plan=pro` · `cta_trial_click` (`plan=pro`, `cta_location=articulo_balance`) |
| Cambios aplicados | Meta 176 → 151 caracteres (se cortaba en el resultado de búsqueda); gráfico con alt; CTA de conversión acorde a la etapa; firma con nombre |

Tercer artículo (extra): `/blog/buffett/`, Descubrimiento, keyword «lecciones de Warren Buffett», CTA a `/leccion/` (`cta_lesson_click`), meta 166 → 142 caracteres. **No tiene imagen**: mejora pendiente (añadir un gráfico propio, por ejemplo una línea temporal, con alt).

## 5. Auditoría antes/después y registro de mejoras

Script reproducible: `python3 tools/auditoria_seo.py`. **Antes**: HTML de la web publicada guardado el 02/12/2026. **Después**: rama `cierre-proyecto`. Tabla completa en `evidencias/seo/auditoria_seo.md`.

| Ruta | Antes | Después |
|---|---|---|
| `/` | Title sin keyword («Escuela de inversión para aprender desde cero»); canonical relativa; `og:url` con el dominio antiguo (`capitalzero-web.netlify.app`); FAQPage; GTM y Google Fonts | Title «Cómo empezar a invertir desde cero»; canonical absoluta; `og:url` correcto; sin FAQPage; sin GTM ni Google Fonts |
| `/simulador/`, `/blog/`, `/planes/`, `/prueba/` | **404** | 200, con title y meta propios y canonical absoluta |
| `/blog/diversificacion/` | H1 sin la keyword exacta; meta de 164 caracteres; `og:url` antiguo | H1 y meta con la keyword; 152 caracteres; autor Person |
| `/blog/balance/` | Meta de 176 caracteres | 151 caracteres |
| `/blog/buffett/` | Meta de 166 caracteres | 142 caracteres |
| `/leccion/` | Title sin «peor caída»; meta de 169 | Title con la keyword; 152 caracteres |
| Todas | Enlaces a páginas inexistentes (`/blog/`, `/planes/`, legales); sitemap con dominio antiguo | 0 enlaces internos rotos; sitemap y robots con `capital-zero.netlify.app` |

**Registro de mejoras técnicas**

| Mejora | Objetivo | Evidencia |
|---|---|---|
| Crear `/blog/`, `/planes/`, `/prueba/`, `/simulador/` y las legales | Eliminar 404 y dar una URL indexable por keyword | Auditoría; E2E (rutas) |
| Canonical absoluta y `og:url` con el dominio real | Evitar duplicidades y señales a otro dominio | Auditoría |
| Retirar FAQPage | No marcar preguntas que no buscan resultados enriquecidos | Auditoría |
| Meta descriptions ≤155 caracteres con keyword al inicio | Que no se corten en el resultado de búsqueda | `tools/parche_seo_meta.py` |
| Fuentes autoalojadas | LCP y CLS (artículo: LCP 3,37 → 2,10 s; CLS máx. 0,218 → 0) | `evidencias/lighthouse/cierre_20261202/RESUMEN.md` |
| Scripts diferidos y escena 3D diferida | LCP de la Home (rendimiento 75 → 94 en local) | Idem |
| Enlace descriptivo en el banner de cookies | Auditoría `link-text` (SEO Home 92 → 100) | Idem |
| Imágenes WebP con alt y carga diferida | Accesibilidad y peso | E2E |
| Autor Person en JSON-LD y firma con nombre | Señales de autoría (E-E-A-T) en contenido financiero | Fichas |

## 6. Pendiente (necesita al equipo)

| Tarea | Herramienta | Qué guardar | Responsable propuesto |
|---|---|---|---|
| Volumen y competencia de las keywords del §1 | Google Ads Keyword Planner (España, español, últimos 12 meses) | Captura y CSV exportado | Manuel Flores Clemente |
| Tendencia | Google Trends | Captura con la URL de la consulta | Ruben Retuerta Gamarra |
| Dificultad y keywords de los competidores | Ubersuggest (versión gratuita) o Ahrefs | Captura de valueschool.es y finanzasparatodos.es | Guillermo Casado Diaz |
| Indexación | Google Search Console (propiedad de dominio o prefijo de URL) | Sitemap enviado y captura de cobertura | Guillermo Casado Diaz |
| PageSpeed sobre la URL publicada | PageSpeed Insights | Captura tras desplegar | Guillermo Casado Diaz |

Cuando lleguen los volúmenes: si una keyword principal no tiene volumen, se sustituye por la secundaria con más volumen y se vuelve a pasar `tools/auditoria_seo.py`.
