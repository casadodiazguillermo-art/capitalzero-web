# Plan de medición y dashboard · Hito E (misión 8)

Responsable: Manuel Flores Clemente (Medios pagados y analítica). Cuadro de mando: **`entregables/dashboard_capitalzero.xlsx`** (se regenera con `python3 tools/generar_dashboard.py`). Herramienta: hoja de cálculo. Looker Studio queda como mejora, porque necesita acceso a la propiedad de GA4, que tiene el equipo.

## 1. Instalación de medición

| Elemento | Decisión | Estado |
|---|---|---|
| Etiqueta | Una sola instalación: gtag.js `G-RT4VM4F7YQ`, sin GTM | **Publicado el 04/12/2026**; prueba de red: 1 `page_view` por carga con consentimiento |
| Consentimiento | Sin aceptar no se carga GA ni se crean cookies; al rechazar se borran las `_ga` | Publicado; E2E OK y comprobado en la web publicada (0 hits y 0 cookies sin aceptar o al rechazar) |
| Conversión | `generate_lead`, una vez por solicitud válida | Publicado; **marcarlo como evento clave en GA4 (equipo)** |
| Depuración | `?cz_debug=1` activa DebugView; `window.czEvents` guarda un registro local | Publicado |
| UTM | `utm_source` / `utm_medium` (`social`, `cpc`, `email`) / `utm_campaign=lanzamiento_2027_01` / `utm_content` = ID de la pieza o del grupo | Definido |
| Datos personales | Nombre y email nunca se envían; la E2E revisa todos los hits | Comprobado |

## 2. Objetivo → KPI → fórmula → fuente → frecuencia

Las metas y los umbrales son **HIPÓTESIS** del equipo para las 4 semanas del lanzamiento. Las metas son acumuladas: en las revisiones intermedias se comparan con la parte proporcional (semana 2 = 50 % de la meta).

| Objetivo | KPI | Fórmula | Fuente | Frecuencia | Responsable | Meta | Umbral de alerta |
|---|---|---|---|---|---|---|---|
| Captar solicitudes de prueba | Solicitudes | Σ `generate_lead` | GA4 · eventos clave | Semanal | Manuel Flores Clemente | 24 (10 redes + 14 SEM base) | < 10 |
| Convertir el tráfico en la landing | Conversión de la landing | `generate_lead` / sesiones en `/prueba/` | GA4 | Semanal | Guillermo Casado Diaz | 4 % | < 2 % |
| Captar con eficiencia en SEM | CPL SEM | inversión / `generate_lead` (cpc) | Google Ads + GA4 | Semanal | Manuel Flores Clemente | ≤ 20 € | > 40 € |
| Anuncios relevantes | CTR SEM | clics / impresiones | Google Ads | Semanal | Manuel Flores Clemente | ≥ 4 % | < 2 % |
| Llevar tráfico desde redes | Sesiones de redes | Σ sesiones con `utm_medium=social` | GA4 · adquisición | Semanal | Pol Sanabria Gris | 150 | < 75 |
| Generar interacción | Tasa de interacción | interacciones / alcance | Instagram y TikTok | Semanal | Pol Sanabria Gris | ≥ 4 % | < 2 % |
| Construir comunidad | Seguidores | máximo semanal | Instagram y TikTok | Semanal | Pol Sanabria Gris | 300 | < 150 |
| Que la práctica enganche | Uso del simulador por sesión | `simulator_use` / sesiones | GA4 | Semanal | Guillermo Casado Diaz | 15 % | < 5 % |
| Intención de prueba | CTA de prueba por sesión | `cta_trial_click` / sesiones | GA4 | Semanal | Guillermo Casado Diaz | 10 % | < 4 % |
| Web rápida y accesible | Rendimiento y LCP móvil | Lighthouse 12, mediana de 3 | Lighthouse / PageSpeed | Tras cada despliegue | Guillermo Casado Diaz | ≥ 90 y LCP < 2,5 s | < 65 (referencia del profesor) |

**Regla del denominador**: si un denominador es 0 o no hay filas de campaña, el KPI muestra **«sin datos»**, nunca 0 % ni un CPA.

## 3. Tres tipos de dato, siempre separados

| Tipo | Qué es | Ejemplos actuales | ¿Entra en las conclusiones de captación? |
|---|---|---|---|
| **Campaña (MEDIDO)** | Actividad real de captación con UTM de campaña | **Ninguno todavía**: no se ha lanzado la campaña | Sí |
| **Prueba técnica (MEDIDO)** | Pruebas con UTM `prueba_tecnica`, `qa` o `qa_*` y tests automáticos | E2E local del 02/12/2026 (1 `generate_lead`, 6 `simulator_use`, 1 `cta_trial_click`; hits interceptados, no llegan a GA4); prueba de red sobre la URL publicada antes del despliegue (`qa_ga4_20261202`): 3 `page_view` por carga; después del despliegue (`qa_ga4_20261204`, 7 rutas × 3 estados): 0 hits sin elegir o al rechazar, 1 `page_view` al aceptar y 1 por recarga | **No** |
| **Estimado** | Escenarios con supuestos explícitos | Escenario SEM base: 280 €, 350 clics, 14 solicitudes y CPL de 20 € | No: es una previsión |

**Dato del equipo pendiente de explicar**: el 25/11/2026 GA4 Tiempo real mostró 1 usuario y 2 `page_view` de la Home, pero el informe de los últimos 7 días mostraba 0 y el aviso «sin datos en 48 h». Hipótesis a comprobar por el equipo: el retraso de procesamiento de GA4 (hasta 24–48 h) o un filtro de tráfico interno o de desarrollador. Mientras no se reproduzca, no se usa.

## 4. Estado del dashboard a 04/12/2026

Todos los KPI de campaña muestran **«sin datos»** porque no hay actividad de campaña. La columna «Pruebas técnicas (excluidas)» muestra los eventos de la E2E para demostrar que la medición funciona, sin mezclarlos con la captación. Indicadores técnicos MEDIDOS:

| Indicador | Valor | Nota |
|---|---|---|
| Rendimiento móvil de la Home (URL publicada, 04/12/2026) | 80 | Antes: 58. En local, 94. **Por debajo de la meta (≥ 90)**: el TBT (447 ms) es lo que más resta |
| LCP móvil de la Home (URL publicada, 04/12/2026) | 2,26 s | Antes: 3,0 s. Cumple la meta (< 2,5 s) |
| Artículo de diversificación (URL publicada) | 99 y LCP 1,98 s | Cumple las dos metas |
| `page_view` por carga (URL publicada, con consentimiento) | 1 | Antes: 3 (GA4 duplicado) y sin respetar el consentimiento |
| E2E | 63/63 | Rutas, consentimiento, conversión, accesibilidad, simulador y asistente |

## 5. Decisiones según el resultado (bueno, medio y malo)

| Escenario | Señal | Decisión |
|---|---|---|
| **Bueno** | Solicitudes ≥ 24 y CPL SEM ≤ 20 € | Subir un 30 % el presupuesto del grupo SEM con menor CPL; pasar a Maximizar conversiones con ≥ 15 conversiones en 30 días; probar en Meta Ads la pieza social con más interacción |
| **Medio** | 10–23 solicitudes, o CPL de 20–40 € | Mantener el presupuesto; test A/B del H1 y del CTA de `/prueba/`; negativas desde el informe de términos; reforzar en redes el formato con mejor tasa de interacción |
| **Malo** | < 10 solicitudes, CPL > 40 € o conversión de la landing < 2 % | Pausar el grupo SEM con peor CPL y mover su presupuesto; alinear la promesa del anuncio y la landing; quitar campos del formulario; si el uso del simulador es < 5 %, llevar el tráfico a la lección gratis antes que a la prueba |
| **Sin datos** | KPI en «sin datos» | No concluir. Revisar GA4 (Tiempo real y DebugView con `?cz_debug=1`) y las UTM |

## 6. Pendiente (equipo)

1. ~~Publicar la rama y repetir la prueba de red de GA4 y Lighthouse sobre la URL publicada~~: hecho el 04/12/2026 (evidencias en `evidencias/ga4/ga4_red_publicado_20261204.*` y `evidencias/lighthouse/publicado_20261204/`). Queda bajar el TBT de la Home para llegar a ≥ 90.
2. Marcar `generate_lead` como evento clave en GA4 y, si se usa SEM, importarlo en Google Ads.
3. Hacer la prueba UTM externa (`?utm_source=prueba_externa&utm_medium=test&utm_campaign=qa_utm_AAAAMMDD&utm_content=articulo_diversificacion`) y revisar Tiempo real, DebugView y, a las 48 h, los informes procesados. Registrar el resultado como prueba técnica.
4. Decidir sobre GTM `GTM-MPFWSC4R`: si se conserva, despublicar en el contenedor la etiqueta de GA4 o volver a GTM y quitar gtag. No deben convivir.
