# Lighthouse móvil · web publicada, 04/12/2026 (MEDIDO, prueba técnica)

URL: https://capital-zero.netlify.app/ (despliegue del commit `bf3c9d2`, publicado el 04/12/2026). Método, el mismo que en `antes_publicado/`: Lighthouse 12.8.2 CLI, `--form-factor=mobile`, throttling simulado, `--blocked-url-patterns='*google-analytics.com/g/collect*'`, 3 pasadas por URL y mediana. Se ejecutó desde un contenedor en la nube, entre las 18:41 y las 18:43 UTC. Se guardan los informes HTML; los JSON se borran para no pesar en el repo.

| Página | Pasadas | Rendimiento | LCP | TBT | CLS (máx.) | FCP | Accesibilidad | Buenas prácticas | SEO |
|---|---|---|---|---|---|---|---|---|---|
| Home · antes (publicada, 02/12/2026) | 3 | 58 (58/72/57) | 3,0 s | 1,2–2,3 s | — | — | — | — | — |
| **Home · después (publicada)** | 3 | **80** (79/87/80) | **2,26 s** | 447 ms | 0,005 (0,284) | 1,29 s | 100 | 100 | 100 |
| **Artículo de diversificación (publicado)** | 3 | **99** (99/99/99) | **1,98 s** | 32 ms | 0,003 (0,003) | 0,83 s | 100 | 100 | 100 |

Lectura:
- Home: rendimiento 58 → 80 y LCP 3,0 → 2,26 s. **Cumple el objetivo de LCP (< 2,5 s), pero no el de rendimiento (≥ 90).** Supera la referencia del profesor (65 y 5,6 s).
- Lo que más resta en la Home es el TBT (269–555 ms): JavaScript de la propia página (~340 ms de *scripting*) y gsap (~240 ms). En local daba 94 porque allí el TBT fue de 167 ms; la diferencia entre la red real y el servidor local es parte de la variación.
- La pasada 3 de la Home tuvo un CLS de 0,284. Entre los elementos que se mueven está la insignia «Powered by Netlify», que Netlify inyecta en las cuentas gratuitas (`/.netlify/scripts/hud?variant=public`) y que no está en el código del repo. La mediana del CLS es 0,005.
- El artículo cumple los dos objetivos con margen.
- Mejora propuesta para la Home (no aplicada): retrasar gsap y ScrollTrigger hasta la interacción o el `requestIdleCallback`, y dividir el JS en línea.
