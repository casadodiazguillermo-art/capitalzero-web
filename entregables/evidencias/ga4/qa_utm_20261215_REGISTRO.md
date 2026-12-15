# Prueba UTM externa y generate_lead · 15/12/2026 (MEDIDO, prueba técnica)

Se excluye de los resultados de captación (`utm_campaign=qa_utm_20261215`).

- **Propiedad GA4:** CapitalZero, ID de medición `G-RT4VM4F7YQ`.
- **Hora de la conversión:** 15:31:31 (hora peninsular; 14:31:31 UTC).
- **Enlace de entrada:** https://capital-zero.netlify.app/blog/diversificacion/?utm_source=prueba_externa&utm_medium=test&utm_campaign=qa_utm_20261215&utm_content=articulo_diversificacion
- **Recorrido:** artículo de diversificación → aceptar cookies → «Solicitar prueba» del menú → formulario (plan Starter, datos ficticios) → `/prueba/gracias/`.

| Comprobación | Resultado | Evidencia |
|---|---|---|
| Antes de aceptar las cookies | Sin cookies `_ga` ni eventos propios registrados | Lectura en el navegador |
| Al aceptar | 1 `page_view` enviado, con los UTM en la URL | Lectura en el navegador |
| Envío válido del formulario | 1 `generate_lead` (plan=starter, form_id=prueba_30_dias, cta_location=nav_blog_diversificacion, lead_source=demo_web) | Lectura en el navegador; `qa_utm_20261215_04_confirmacion_formulario.jpg` |
| Datos personales | Ni el nombre ni el correo aparecen en las URL de los envíos a GA4 | Lectura en el navegador |
| GA4 Tiempo real, eventos | `generate_lead` = 1, contado como evento clave | `qa_utm_20261215_01_tiempo_real_generate_lead.jpg` |
| GA4 Tiempo real, atribución | 1 sesión con fuente/medio `prueba_externa / test` | `qa_utm_20261215_02_tiempo_real_fuente_utm.jpg` |
| Evento clave | `generate_lead` ya estaba marcado; no se ha cambiado nada | `qa_utm_20261215_03_evento_clave_generate_lead.jpg` |

## Límites

- Tiempo real mostraba 2 usuarios. Uno es esta prueba; el otro es una visita unos minutos anterior, con fuente `(not set)`, ajena a la prueba.
- La captura 03 dice «No se han detectado datos de flujo»: esa tabla aún no había procesado el evento.
- El nombre de la campaña (`qa_utm_20261215`) no se ha visto en Tiempo real, que muestra fuente y medio.
- No se ha revisado DebugView.
- **Pendiente:** comprobar la campaña y la conversión en los informes procesados (Adquisición de tráfico), que pueden tardar hasta 48 h: 17/12/2026 a las 15:31.
