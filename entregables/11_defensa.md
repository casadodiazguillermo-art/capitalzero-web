# Defensa final · pitch de 15 minutos

Lo que pide el PDF: 15 minutos por grupo; defender las decisiones más relevantes, no explicar todo el dossier; enseñar evidencias reales (web, contenidos, optimizaciones, anuncios, dashboard y cambios); **todos los miembros deben conocer el proyecto completo**, porque se puede preguntar cualquier cosa a cualquiera. El resto de equipos también pregunta.

## 1. Guion y reparto

| Min. | Bloque | Quién | Qué se dice | Qué se enseña |
|---|---|---|---|---|
| 0:00–1:30 | Problema y marca | **Ruben Retuerta Gamarra** | El 42 % de los jóvenes tiene un interés muy elevado por invertir y solo el 12 % se ve con conocimientos muy altos (Santander, 2/10/2026). La CNMV encontró incumplimientos en ≈10 % de unos 100 finfluencers. CapitalZero: aprende antes de arriesgar tu primer euro. Formación, no asesoramiento | Home en el móvil |
| 1:30–3:00 | Cliente y competencia | Ruben | Lucía, Daniel y Marta (hipótesis de diseño). Value School y Finanzas para Todos no ofrecen simulador en lo revisado: nuestra USP es la práctica con dinero virtual frente al S&P 500 | Tabla de competencia |
| 3:00–5:30 | Web, UX y SEO | **Guillermo Casado Diaz** | De dónde partimos: asistente tapando la Home, sin menú móvil, 4 rutas en 404 y GA4 duplicado. Qué cambiamos y cómo lo medimos: Lighthouse móvil en la URL publicada 58 → 80 y LCP 3,0 → 2,26 s (MEDIDO, prueba técnica, 04/12/2026); la Home aún no llega a 90, meta ≤ 155, keyword map | **Demo 1**: Home móvil → menú → simulador → artículo de diversificación; auditoría antes/después |
| 5:30–8:00 | Contenido y redes | **Pol Sanabria Gris** | Cuatro pilares; cada artículo trabaja una etapa del journey y lleva su CTA. Instagram y TikTok; 6 publicaciones y 2 vídeos; objetivos SMART | Hoja de contactos de las piezas; calendario |
| 8:00–10:30 | SEM y conversión | **Manuel Flores Clemente** | Google Ads Búsqueda, 4 grupos, negativas contra el asesoramiento, 280 € en escenario ESTIMADO (CPL base 20 €, umbral 40 €). Conversión: `generate_lead` una sola vez y sin datos personales | **Demo 2**: CTA del artículo del balance → `/prueba/` con error → envío válido → `/prueba/gracias/` con el email de seguimiento |
| 10:30–12:30 | Medición y decisiones | Manuel | Dashboard: hoy todo «sin datos» porque no hay campaña, y lo decimos. Pruebas técnicas separadas. Tres decisiones por escenario | `dashboard_capitalzero.xlsx` |
| 12:30–14:00 | Imprevisto | Quien lo haya liderado (por decidir) | Qué cambió, qué priorizamos y qué hemos modificado | Cambio aplicado |
| 14:00–15:00 | Cierre | Ruben | Qué hemos aprendido y qué haríamos con datos reales; uso declarado de IA | Portfolio |

**Plan B de la demo**: si falla la red, usar las capturas de `evidencias/e2e_local/` y la versión local (`python3 tests/servidor_local.py . 8080`).

## 2. Banco de preguntas (cualquiera debe poder responder)

| Pregunta probable | Respuesta corta | Dónde está la evidencia |
|---|---|---|
| ¿Por qué 18–27 años? | Es una hipótesis de foco: es el tramo con más brecha entre interés y conocimiento según Santander (18–30) y la ECF (18–34). La encuesta lo validaría | Dossier §3 y §6 |
| ¿Tenéis volúmenes de búsqueda? | No. Keyword Planner y Trends requieren login; no inventamos cifras. El keyword map es un punto de partida y su validación es la primera tarea pendiente | `04_seo.md` §6 |
| ¿De dónde sale el CPC de 0,80 €? | Es un supuesto ESTIMADO, declarado como tal, con escenarios pesimista y optimista. Se sustituye por Keyword Planner | `06_sem.md` §7 |
| ¿Cuántas conversiones habéis tenido? | Ninguna de campaña: no se ha lanzado. Las de la E2E son pruebas técnicas y se excluyen. El dashboard muestra «sin datos» | `08_medicion_dashboard.md` §3 |
| ¿Por qué no GTM? | Convivía con gtag y duplicaba los `page_view` (3 por carga) y creaba cookies sin consentimiento. Elegimos una sola instalación | Diario #7 |
| ¿Cómo evitáis dar asesoramiento? | Posicionamiento, textos legales, asistente de reglas que rechaza «qué comprar» (19/19 pruebas) y negativas en SEM | `tests/asistente.test.js` |
| ¿Por qué el H1 de la Home no lleva la keyword? | Es el mensaje de marca y el elemento LCP. La keyword está en el title, la meta y la primera frase | `04_seo.md` §2 |
| ¿Qué pasa tras la solicitud? | Email de bienvenida con la primera tarea y una secuencia de días 3, 7, 25 y 31 | `07_conversion.md` §4 |
| ¿Por qué Instagram y TikTok y no LinkedIn? | Por el comportamiento de Lucía y Daniel (hipótesis); LinkedIn queda para Marta si la encuesta lo justifica | `05_contenidos_y_social.md` §2 |
| ¿Qué haríais con un resultado malo? | Pausar el peor grupo SEM, alinear anuncio y landing, simplificar el formulario y llevar tráfico a la lección | Dashboard, hoja «Decisiones» |
| ¿La web publicada es la que enseñáis? | Las mejoras están en la rama `cierre-proyecto`; se publican al fusionar en `main`. Lo indicamos en cada métrica | Matriz de requisitos |

## 3. Preparación

- Ensayo cronometrado: 2 pasadas completas con cambio de orador.
- Cada miembro lee los 12 documentos de `entregables/` y responde 3 preguntas del banco que no sean de su área.
- Abrir antes: la web, el portfolio, el dashboard y la hoja de contactos de las piezas.
