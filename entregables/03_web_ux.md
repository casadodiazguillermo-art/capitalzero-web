# Web y UX · Pieza 2

Responsable: Guillermo Casado Diaz (Web y SEO). Web: https://capital-zero.netlify.app/. Se publica en Netlify desde la rama `main` del repositorio `casadodiazguillermo-art/capitalzero-web`.

## 1. Mapa web

```
/  Home · «cómo empezar a invertir»
├── /#como-funciona          Cómo funciona (aprende, practica, compárate)
├── /simulador/              Producto: simulador de bolsa con dinero virtual
├── /planes/                 Producto: Starter, Pro y Elite con comparativa
├── /prueba/                 Landing de conversión (formulario de 30 días gratis)
│   └── /prueba/gracias/     Confirmación + email de seguimiento  → generate_lead
├── /leccion/                Lección gratis «La peor caída»
├── /blog/                   Blog: 4 pilares
│   ├── /blog/buffett/           Descubrimiento · Mentalidad del inversor
│   ├── /blog/diversificacion/   Consideración · Construir cartera
│   └── /blog/balance/           Consideración · Analizar empresas
├── /quienes-somos/          Misión, datos de contexto, equipo
│   └── #contacto            Contacto (formulario de prototipo)
├── /legal/aviso-legal/ · /legal/privacidad/ · /legal/condiciones/ · /legal/cookies/
└── 404.html
```

Lo que pide el enunciado → página: inicio `/` · productos o servicios `/planes/`, `/simulador/` y `/leccion/` · contacto `/quienes-somos/#contacto` · blog `/blog/`.

**Menú principal** (igual en todas las páginas): Cómo funciona · Simulador · Planes · Blog · Lección gratis · Quiénes somos · Contacto · botón «Solicitar prueba». En móvil, la Home tiene un botón de menú de 44 px; en las demás páginas el menú se ve en una segunda fila que se desplaza de lado.

**Contacto**: el formulario pide nombre, correo, motivo y mensaje, y avisa de los errores. Es una demostración: valida los datos, pero no los guarda ni los envía. Lo decidimos así para no tratar datos personales en un proyecto académico, y la página lo dice.

## 2. Cinco decisiones de diseño y UX (capturas comentadas)

Capturas de la prueba automática (`tests/e2e_cierre.js`, 02/12/2026), hechas en local. Las de «antes» son de la web publicada antes de los cambios (`evidencias/partida/`).

| # | Captura | Problema de partida | Decisión | Cómo se comprueba |
|---|---|---|---|---|
| 1 | `evidencias/partida/home_movil.png` → `evidencias/e2e_local/ux1_home_movil.png` | En móvil el asistente se abría solo y tapaba la Home (`.cz-chat{display:flex}` anulaba `hidden`) | Asistente cerrado al cargar; el H1 (elemento LCP) se pinta sin animación; dos CTA jerarquizados («Solicita tus 30 días gratis», «Probar el simulador») | E2E «Móvil: el panel del asistente está cerrado al cargar» |
| 2 | `evidencias/e2e_local/ux1b_menu_movil.png` | No había menú por debajo de 980 px (`.nav ul{display:none}`) | Botón de menú de 44 px con texto oculto «Menú»; el menú se superpone sin mover la cabecera (sin CLS) | E2E «Móvil: el menú se abre y muestra Blog y Planes»; sin desplazamiento horizontal de 320 a 768 px. El 15/12 se añadió «Contacto» (`evidencias/entrega_20261215/menu_movil.png`) |
| 3 | `evidencias/e2e_local/ux2_ancla_planes_movil.png` | Al saltar a `#planes`, la cabecera fija tapaba el titular | `scroll-padding-top: 80px` en la página (más que la altura de la cabecera fija, 65 px) | E2E: el menú termina en 65 px y el titular empieza en 218 px (móvil) |
| 4 | `evidencias/e2e_local/ux3_landing_errores.png` | No existía landing (`/prueba/` daba 404) | Formulario accesible: resumen de errores con foco y enlaces a cada campo, `aria-invalid`, mensajes concretos y aviso de prototipo antes del botón | E2E casos 2 y 2b (vacío y email inválido): `generate_lead` = 0 |
| 5 | `evidencias/e2e_local/ux5_asistente_acepta_y_rechaza.png` | El asistente dependía de un modelo de IA que no existe en Netlify | Asistente de reglas: responde conceptos y dudas de la escuela, rechaza «qué comprar» y enlaza al registro de la CNMV | `tests/asistente.test.js` (19/19) y E2E |

Captura adicional: `evidencias/e2e_local/ux4_confirmacion.png` (confirmación con el siguiente paso y el email de seguimiento).

## 3. Accesibilidad y adaptación móvil

| Comprobación | Resultado | Etiqueta |
|---|---|---|
| Lighthouse accesibilidad (móvil) | Home 100; artículo de diversificación 96 → 100 (migas subrayadas) | MEDIDO, prueba técnica en local, 02/12/2026 |
| «Saltar al contenido» como primer elemento de foco | Sí en `/`, `/blog/diversificacion/` y `/prueba/` | MEDIDO (E2E) |
| Imágenes con texto alternativo | Todas | MEDIDO (E2E) |
| Campos de formulario con etiqueta | Todos | MEDIDO (E2E) |
| Contraste del manifiesto | 1,41:1 → 5,79:1 (arena) y 4,16:1 (oro, texto grande) | Calculado (fórmula WCAG) |
| Movimiento reducido | Con `prefers-reduced-motion` no se carga la escena 3D | Revisión de código |

## 4. Rendimiento (Lighthouse móvil)

| Versión | Rendimiento | LCP | CLS | Fuente |
|---|---|---|---|---|
| Web publicada antes de los cambios (URL real, 3 pasadas) | 58 | 3,0 s | — | `evidencias/lighthouse/antes_publicado/` |
| Copia local de la Home publicada (3 pasadas) | 75 | 3,17 s | 0,002 | `evidencias/lighthouse/comparable_local/` |
| Home con los cambios, en local (3 pasadas) | 94 | 2,48 s | 0,002 | `evidencias/lighthouse/cierre_20261202/` |
| Artículo de diversificación, antes → después | 91 → 98 | 3,37 → 2,10 s | 0,218 → 0 (máx.) | Idem |
| **Home publicada tras el despliegue (URL real, 3 pasadas, 04/12/2026)** | **80** | **2,26 s** | 0,005 (máx. 0,284) | `evidencias/lighthouse/publicado_20261204/` |
| **Artículo de diversificación publicado (URL real, 3 pasadas, 04/12/2026)** | **99** | **1,98 s** | 0,003 | Idem |

Todas son MEDIDO, prueba técnica. Las locales no llevan compresión. Referencia del profesor: 65 y LCP de 5,6 s.

**En la URL publicada (04/12/2026)** la Home pasa de 58 a 80 y de 3,0 a 2,26 s de LCP, con accesibilidad, buenas prácticas y SEO de 100. Cumple el objetivo de LCP (< 2,5 s), pero **no el de rendimiento (≥ 90)**. Lo que más resta es el TBT (mediana de 447 ms): el JS de la propia página y gsap. El CLS máximo de 0,284 de una pasada incluye la insignia «Powered by Netlify», que Netlify inyecta y no está en el repo. El artículo de diversificación cumple los dos objetivos (99 y 1,98 s). Mejora propuesta, sin aplicar: cargar gsap y ScrollTrigger tras la interacción o en `requestIdleCallback`.

## 5. Proceso de contratación hasta la conversión

| Paso | Qué hace la persona | Página | Qué se mide |
|---|---|---|---|
| 1. Llega | Entra desde redes, Google, un anuncio o el blog. El enlace lleva UTM | Home, artículo, simulador o lección | Sesiones por canal |
| 2. Elige plan | Compara Starter (9 €/mes), Pro (29 €/mes) y Elite (99 €/mes), con IVA incluido | `/planes/` | `cta_trial_click`, con el plan |
| 3. Pide la prueba | Rellena nombre, email, plan y, si quiere, su nivel. No se pide tarjeta | `/prueba/` | Errores del formulario: no cuentan como solicitud |
| 4. Recibe la confirmación | Ve su primera tarea y el email de bienvenida de ejemplo | `/prueba/gracias/` | **`generate_lead`**, una sola vez |
| 5. Decide | Tiene 30 días gratis y un aviso el día 25. Sigue pagando o cancela en un clic | Versión real | Conversión a pago y cancelaciones |

La demo llega hasta el paso 4: no hay pagos reales ni pasarela, como indica el enunciado. El detalle del formulario y de los emails está en `07_conversion.md`.
