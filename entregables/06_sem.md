# Campaña de publicidad en Google Ads · Pieza 5

Responsable: Manuel Flores Clemente (Medios pagados y analítica). Campaña **planificada, no ejecutada**, como pide el enunciado: no se ha invertido dinero. Todos los costes y resultados de este documento son **ESTIMADOS** con supuestos explícitos.

## 1. Objetivo y KPI principal

- **Público**: personas de 18 a 34 años en España que ya buscan cómo empezar a invertir.
- **Objetivo**: conseguir solicitudes de prueba de 30 días en el lanzamiento (11/01–07/02/2027).
- **KPI principal**: coste por solicitud (CPL) = inversión / `generate_lead` atribuidos a `utm_medium=cpc`. Umbral máximo: **40 €**.
- **KPI de apoyo**: CTR por grupo, tasa de conversión de la landing (`generate_lead` / sesiones de pago) y porcentaje de impresiones perdidas por presupuesto.

## 2. Plataforma: Google Ads, red de Búsqueda

| Opción | Decisión | Por qué |
|---|---|---|
| Google Ads, Búsqueda | **Sí** | Capta intención declarada («simulador de bolsa», «curso de inversión online») y enlaza con el keyword map del SEO |
| Meta Ads (Instagram) | No en el lanzamiento | Sirve para alcance; el orgánico ya cubre el Descubrimiento. El remarketing exigiría píxel y consentimiento adicionales |
| Display y YouTube | No | Presupuesto pequeño; mejor concentrarlo en intención |

**Política de anuncios**: CapitalZero es formación y no ofrece productos financieros. Antes de lanzar hay que revisar la política de servicios financieros de Google Ads para España y si exige verificar al anunciante. Los anuncios no prometen rentabilidades.

## 3. Estructura y segmentación

**Campaña** `CZ_Search_ES_Lanzamiento_2027_01` · Búsqueda (sin socios de búsqueda ni Display) · España · idioma español · del 11/01 al 07/02/2027 (28 días) · 10 €/día.

| Ajuste | Valor | Motivo |
|---|---|---|
| Ubicación | España, «presencia» (personas que están en España) | Mercado: España |
| Edad | Observación 18–24 y 25–34; excluir 55+ | Público 18–27 (HIPÓTESIS); se observa antes de excluir más |
| Dispositivos | Todos; revisar el móvil a la semana | El público busca desde el móvil (HIPÓTESIS) |
| Horario | Todo el día al inicio; ajustar con datos | Sin histórico |
| Puja | Maximizar clics con CPC máximo de 1,20 € las dos primeras semanas; pasar a Maximizar conversiones cuando haya ≥15 `generate_lead` en 30 días | Sin historial de conversiones, la puja automática a conversiones no tiene datos de los que aprender |
| Conversión | `generate_lead` importado de GA4 como conversión principal | Una sola definición de conversión en todo el proyecto |

| Grupo | Intención | Landing (URL final) | Peso del presupuesto |
|---|---|---|---|
| AG1 Aprender a invertir | Informacional con potencial de prueba | `/prueba/?plan=starter` | 40 % |
| AG2 Simulador de bolsa | Comercial | `/simulador/` | 30 % |
| AG3 Curso de inversión online | Comercial y transaccional | `/planes/` | 25 % |
| AG4 Marca | Navegacional | `/` | 5 % |

## 4. Palabras clave y concordancias

Concordancias: `[exacta]` y `"frase"`. Sin concordancia amplia hasta tener conversiones. Los volúmenes y el CPC real se comprobarían en Keyword Planner antes de lanzar.

| Grupo | Keywords |
|---|---|
| AG1 | [cómo empezar a invertir] · "empezar a invertir desde cero" · "aprender a invertir" · [aprender a invertir desde cero] · "invertir para principiantes" |
| AG2 | [simulador de bolsa] · "simulador de bolsa gratis" · "simulador de inversión" · "cartera virtual bolsa" · "bolsa con dinero virtual" |
| AG3 | [curso de inversión online] · "curso de bolsa para principiantes" · "escuela de inversión" · "curso de inversión para jóvenes" · "formación en inversión online" |
| AG4 | [capitalzero] · "capital zero escuela" |

## 5. Palabras clave negativas (nivel de campaña)

| Motivo | Negativas |
|---|---|
| Asesoramiento o recomendaciones (contra el posicionamiento) | "qué acciones comprar", "mejores acciones", "recomendaciones de bolsa", "señales de trading", "asesor financiero" |
| Producto que no ofrecemos | bróker, "abrir cuenta", "cuenta de valores", depósito, hipoteca, préstamo, criptomonedas, bitcoin, forex |
| Intención de empleo o estudios reglados | trabajo, empleo, máster, grado, oposiciones |
| Promesas | "ganar dinero rápido", "dinero fácil", "hacerse rico" |
| Otros simuladores sin relación | "simulador hipoteca", "simulador préstamo", "simulador nómina", "simulador irpf" |
| Gratis sin intención de prueba (solo AG3) | pdf, descargar |

## 6. Anuncios (adaptables de búsqueda) y activos

Todos los textos se han comprobado con los límites de Google Ads (títulos ≤ 30 caracteres, descripciones ≤ 90). Cada grupo tiene un anuncio adaptable con estos títulos y descripciones.

**UTM de la URL final**: `?utm_source=google&utm_medium=cpc&utm_campaign=lanzamiento_2027_01&utm_content={adgroupid}&utm_term={keyword}`. Ejemplo AG2: `https://capital-zero.netlify.app/simulador/?utm_source=google&utm_medium=cpc&utm_campaign=lanzamiento_2027_01&utm_content=ag2_simulador&utm_term=simulador+de+bolsa`.

| Grupo | Títulos | Descripciones | URL visible |
|---|---|---|---|
| AG1 → `/prueba/?plan=starter` | Aprende a invertir desde cero · Lecciones de 10 minutos · Practica con dinero virtual · 30 días gratis · Sin vender productos · Formación, no asesoramiento · Desde 9 €/mes con IVA · Cómo empezar a invertir · Cancela en un clic · Mídete con el S&P 500 | Aprende a invertir con lecciones de 10 minutos y practica con dinero virtual. · Te enseñamos a decidir con criterio propio. Nunca te diremos qué comprar. · Prueba 30 días gratis. Te avisamos antes del primer cobro. Sin permanencia. | capital-zero.netlify.app/prueba |
| AG2 → `/simulador/` | Simulador de bolsa gratis · Cartera con dinero virtual · Compárate con el S&P 500 · Riesgo y rentabilidad juntos · Tres carteras de ejemplo · Practica sin arriesgar · Sin registro para probar · Simulador de CapitalZero | Elige una cartera de ejemplo y mira su rentabilidad junto a su peor caída. · Simulador con dinero virtual y datos simulados. Gratis y sin registro. · Después, aprende a construir tu cartera con la prueba de 30 días. | capital-zero.netlify.app/simulador |
| AG3 → `/planes/` | Curso de inversión online · Escuela de inversión online · Más de 50 cursos en Pro · Prueba 30 días gratis · Desde 9 €/mes, IVA incluido · Sin permanencia · Formación, no asesoramiento · Mentoría grupal mensual | Cursos por niveles, simulador y comparación mensual con el S&P 500. · Starter 9 €/mes, Pro 29 €/mes y Elite 99 €/mes. IVA incluido. · Escuela de formación: no vendemos productos ni damos recomendaciones. | capital-zero.netlify.app/planes |

Título fijado en la posición 1: la keyword del grupo («Aprende a invertir desde cero», «Simulador de bolsa gratis», «Curso de inversión online»).

**Activos (extensiones) de la campaña**

| Tipo | Contenido |
|---|---|
| Enlaces de sitio | «Lección gratis» (Qué es la peor caída · 10 minutos, sin registro) → `/leccion/` · «Simulador» (Tres carteras de ejemplo · Con dinero virtual) → `/simulador/` · «Planes y precios» (Starter, Pro y Elite · IVA incluido) → `/planes/` · «Blog» (Artículos para empezar · Sin recomendaciones) → `/blog/` |
| Textos destacados | 30 días gratis · Sin permanencia · IVA incluido · Dinero virtual · Sin vender productos · Lecciones de 10 minutos |
| Fragmento estructurado | Tipo «Cursos»: Primeros pasos, Analizar empresas, Construir cartera, Mentalidad del inversor |
| Precio | Starter 9 €/mes · Pro 29 €/mes · Elite 99 €/mes → `/planes/` |

**Conexión anuncio → landing**: el mensaje del anuncio se repite en la landing. «30 días gratis» lleva a `/prueba/`, cuyo H1 es «Solicita tu prueba gratuita de 30 días»; «Simulador de bolsa» lleva a `/simulador/`, cuyo H1 es «Simulador de bolsa con dinero virtual».

## 7. Presupuesto y escenarios (ESTIMADO)

- **Presupuesto**: 10 €/día × 28 días = **280 €**. Por grupo: AG1 112 €, AG2 84 €, AG3 70 € y AG4 14 €.
- **Supuestos**: el CPC no procede de Keyword Planner; se usa un rango de 0,50 a 1,20 € como hipótesis de trabajo para términos educativos y comerciales de inversión. La tasa de conversión de la landing (2–6 %) también es un supuesto. Antes de lanzar se sustituirían por los datos de Keyword Planner y, con la campaña en marcha, por los MEDIDOS.

| Escenario | CPC | Clics = 280 € / CPC | Conversión de la landing | Solicitudes | CPL |
|---|---|---|---|---|---|
| Pesimista | 1,20 € | 233 | 2 % | 4,7 | 60,0 € |
| Base | 0,80 € | 350 | 4 % | 14 | 20,0 € |
| Optimista | 0,50 € | 560 | 6 % | 33,6 | 8,3 € |

Lectura: con el escenario pesimista se superaría el umbral de 40 € por solicitud y habría que actuar (ver §8). Con el base, la campaña aporta unas 14 solicitudes, más que la meta orgánica de redes (10).

## 8. Criterios de optimización (revisión semanal, cada lunes)

| Señal | Regla | Acción |
|---|---|---|
| Términos de búsqueda irrelevantes | Cualquier término con intención de asesoramiento, producto o empleo | Añadir como negativa |
| CTR bajo | CTR < 2 % con ≥ 300 impresiones en una keyword | Revisar el anuncio; si sigue igual, pausar la keyword |
| Sin conversiones | ≥ 100 clics en un grupo y 0 `generate_lead` | Revisar la landing del grupo (mensaje y formulario) antes de subir la puja |
| CPL alto | CPL > 40 € al cabo de 2 semanas | Mover presupuesto al grupo con menor CPL; reducir el CPC máximo |
| Presupuesto limitado | Impresiones perdidas por presupuesto > 20 % en el grupo con mejor CPL | Pasar presupuesto desde el grupo con peor CPL |
| Volumen de conversiones | ≥ 15 conversiones en 30 días | Cambiar a Maximizar conversiones |

Si una tasa no tiene denominador (0 clics o 0 solicitudes), se muestra «sin datos», nunca 0 %.
