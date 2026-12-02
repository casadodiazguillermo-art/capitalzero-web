# Lighthouse móvil · cierre del 02/12/2026 (MEDIDO, prueba técnica en local)

Método: Lighthouse 12 CLI, `--form-factor=mobile`, throttling simulado, `g/collect` y `gtm.js` bloqueados, 3 pasadas por versión y mediana. Servidor `tests/servidor_local.py` sin compresión, misma máquina (contenedor en la nube). No es la URL publicada: falta repetirlo tras desplegar.

| Versión | Pasadas | Rendimiento | LCP | TBT | CLS | Accesibilidad | SEO |
|---|---|---|---|---|---|---|---|
| Artículo diversificación · antes (Google Fonts, commit f039df7) | 3 | 91 | 3,37 s | 0 ms | 0,000 (máx. 0,218) | 96 | 92 |
| Artículo diversificación · después (fuentes autoalojadas) | 3 | 98 | 2,10 s | 0 ms | 0,000 (máx. 0,000) | 100 | 100 |
| Home · rama final | 3 | 94 | 2,48 s | 167 ms | 0,002 (máx. 0,003) | 100 | 100 |

Notas:
- «Antes» del artículo es el commit `f039df7` (Google Fonts). «Después» incluye las fuentes autoalojadas, el subrayado de las migas (accesibilidad 96 → 100) y las meta descriptions recortadas.
- SEO de la Home 92 → 100 tras cambiar el enlace «Más información» del banner de cookies por «Más información sobre cookies» (auditoría `link-text`).
- Se guardan los informes HTML, que incluyen los datos completos. Los JSON se borran para no pesar en el repositorio.
