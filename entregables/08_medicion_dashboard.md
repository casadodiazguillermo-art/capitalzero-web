# Medición y cuadro de mando · Pieza 6

Responsable: Manuel Flores Clemente (Medios pagados y analítica). Cuadro de mando: **`entregables/dashboard_capitalzero.xlsx`** (se regenera con `python3 tools/generar_dashboard.py`). Es una hoja de cálculo. Conectarla con Looker Studio sería una mejora cuando haya datos de campaña.

## 1. Instalación de medición

| Elemento | Decisión | Estado |
|---|---|---|
| Etiqueta | Una sola instalación: gtag.js `G-RT4VM4F7YQ`, sin GTM | **Publicado el 04/12/2026**; prueba de red: 1 `page_view` por carga con consentimiento |
| Consentimiento | Sin aceptar no se carga GA ni se crean cookies; al rechazar se borran las `_ga` | Publicado; E2E OK y comprobado en la web publicada (0 hits y 0 cookies sin aceptar o al rechazar) |
| Conversión | `generate_lead`, una vez por solicitud válida | Publicado y marcado como evento clave en GA4 (comprobado el 15/12/2026) |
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

## 3. Tipos de dato, siempre separados

| Tipo | Qué es | Ejemplos actuales | ¿Entra en las conclusiones de captación? |
|---|---|---|---|
| **Campaña (MEDIDO)** | Actividad real de captación con UTM de campaña | **Ninguno todavía**: no se ha lanzado la campaña | Sí |
| **Prueba técnica (MEDIDO)** | Pruebas con UTM `prueba_tecnica`, `qa` o `qa_*` y tests automáticos | E2E local del 02/12/2026 (1 `generate_lead`, 6 `simulator_use`, 1 `cta_trial_click`; hits interceptados, no llegan a GA4); prueba de red sobre la URL publicada antes del despliegue (`qa_ga4_20261202`): 3 `page_view` por carga; después del despliegue (`qa_ga4_20261204`, 7 rutas × 3 estados): 0 hits sin elegir o al rechazar, 1 `page_view` al aceptar y 1 por recarga; prueba de principio a fin del 15/12/2026 (`qa_utm_20261215`): 1 `generate_lead` en GA4 | **No** |
| **Orgánico previo (MEDIDO)** | Actividad real en redes, sin publicidad y antes del lanzamiento | TikTok, 7–13/12/2026: 1.900 visualizaciones, 79 interacciones (≈ 4,2 %) y 52 visitas al perfil (`evidencias/entrega_20261215/tiktok_estadisticas_7_13_dic.png`) | No: es una primera referencia para redes |
| **Estimado** | Escenarios con supuestos explícitos | Escenario SEM base: 280 €, 350 clics, 14 solicitudes y CPL de 20 € | No: es una previsión |

**Dato que no usamos**: el 25/11/2026, GA4 mostró 1 usuario y 2 `page_view` en tiempo real, pero 0 en el informe de 7 días. No pudimos explicar la diferencia, así que no sacamos conclusiones de él.

## 4. Estado de la medición a 15/12/2026

**Prueba de principio a fin (MEDIDO, prueba técnica).** Entramos en el artículo de diversificación con un enlace UTM, aceptamos las cookies y enviamos el formulario con datos ficticios.

| Comprobación | Resultado |
|---|---|
| Antes de aceptar las cookies | Sin cookies `_ga` ni envíos |
| Al aceptar | 1 `page_view`, con las UTM en la URL |
| Envío válido, a las 15:31 | 1 `generate_lead` en tiempo real, contado como evento clave |
| Origen de la visita | `prueba_externa / test`, el del enlace |
| Nombre y correo | No aparecen en los envíos a GA4 |

**Interpretación**: cuando haya campaña, cada solicitud llegará con su canal. **Límites**: tiempo real muestra la fuente y el medio, pero no el nombre de la campaña. Los informes procesados tardan hasta 48 horas, así que no estaban disponibles al cerrar este documento. Registro y capturas: `evidencias/ga4/qa_utm_20261215_REGISTRO.md`.

**Cuadro de mando.** Los KPI de campaña muestran **«sin datos»** porque no hay actividad de campaña. La columna «Pruebas técnicas (excluidas)» suma los eventos de nuestras pruebas, para enseñar que la medición funciona sin mezclarlos con la captación. Las estadísticas de TikTok van en un bloque aparte. Indicadores técnicos MEDIDOS:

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

## 6. Cómo seguiríamos

1. **Antes de lanzar**: comprobar en GA4, en el informe de adquisición de tráfico, que la campaña de la prueba aparece con su nombre, e importar `generate_lead` en Google Ads.
2. **Cada lunes del lanzamiento**: añadir una fila por canal en la hoja «Datos», leer la columna «Estado» y aplicar la tabla del §5.
3. **Tras cada cambio en la web**: repetir Lighthouse (mediana de tres pasadas) y la prueba de red de GA4.

**Google Tag Manager**: asunto resuelto. El contenedor antiguo duplicaba las visitas y ninguna de las 12 páginas revisadas el 15/12/2026 lo carga.
