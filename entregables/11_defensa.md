# Defensa oral · guion de 12 minutos

El enunciado pide enseñar lo que hemos construido, sin leer el documento, y avisa de que habrá preguntas y algún caso práctico. Todos debemos conocer el proyecto completo.

## 1. Guion y reparto

Cada persona habla una sola vez, unos 3 minutos seguidos, y da paso a la siguiente. Son 12 minutos en total (ESTIMADO por número de palabras), dentro del máximo de 15. El hilo es una clienta tipo, Lucía, desde su duda hasta que pide la prueba. Las diapositivas están en la [presentación (PDF)](../presentacion/presentacion_capitalzero.pdf).

| Min. | Bloque | Quién | Qué se dice | Qué se enseña |
|---|---|---|---|---|
| 0–3 | Problema, propuesta, competencia y público | **Ruben Retuerta Gamarra** | El 42 % de los jóvenes tiene un interés muy elevado por invertir y solo el 12 % se ve con conocimientos muy altos (Santander, 2/10/2026). La CNMV encontró incumplimientos en torno al 10 % de unos 100 finfluencers. CapitalZero: aprende antes de arriesgar tu primer euro. Ninguno de los dos competidores ofrece simulador en las páginas revisadas. Lucía, Daniel y Marta son hipótesis de diseño. Un solo objetivo: 24 solicitudes en cuatro semanas | Diapositivas 1 a 6 |
| 3–6 | Web, demo y SEO | **Guillermo Casado Diaz** | Partimos de un chat que tapaba la Home, sin menú móvil y con cuatro rutas en 404. Lighthouse móvil en la web publicada: de 58 a 80 y LCP de 3,0 a 2,26 s (MEDIDO, prueba técnica). La Home aún no llega a 90. Una búsqueda por página | Diapositivas 7 a 10 y **demo** en la web: portada y menú → simulador → planes → formulario de `/prueba/` |
| 6–9 | Blog, redes y vídeos | **Pol Sanabria Gris** | Cuatro pilares para el blog y las redes. Seis publicaciones, cada una con su función. Vídeos a cámara para llegar a más gente y animaciones para explicar. Una semana de datos de TikTok y qué hemos aprendido al revisar los ganchos | Diapositivas 11 a 14 y el vídeo «La caída del mercado» (15 s) |
| 9–12 | Campaña, conversión, medición y cierre | **Manuel Flores Clemente** | Google Ads Búsqueda, 4 grupos, 280 € (ESTIMADO), CPL base de 20 € y umbral de 40 €. Una sola conversión, sin datos personales, comprobada en GA4 el 15/12. El cuadro de mando dice «sin datos» porque no hay campaña. Tres decisiones según el resultado. Cierre: decidimos con evidencias, todos los canales llevan a una sola conversión y enseñamos el riesgo junto a la rentabilidad | Diapositivas 15 a 19 |

**Si falla la red**: capturas de `evidencias/e2e_local/` y `evidencias/entrega_20261215/`, vídeos guardados en el ordenador y versión local de la web (`python3 tests/servidor_local.py . 8080`).

**Si se envía el formulario en las preguntas**: usar datos ficticios y entrar con `?utm_source=defensa&utm_medium=test&utm_campaign=qa_defensa`, para que ese envío quede separado de la captación.

## 2. Banco de preguntas (cualquiera debe poder responder)

| Pregunta probable | Respuesta corta | Dónde está la evidencia |
|---|---|---|
| ¿Por qué 18–27 años? | Es una hipótesis de foco. Santander (18–30) muestra la distancia entre interés y conocimiento, y la encuesta del Banco de España (18–34) la confirma con preguntas de conocimiento. Nuestra encuesta lo validaría | Dossier §3 y §6 |
| ¿Tenéis volúmenes de búsqueda? | No. No hemos usado Keyword Planner ni Trends y no inventamos cifras. Elegimos las palabras clave por intención y por lo que trabaja la competencia. Es lo primero que comprobaríamos antes de invertir | `04_seo.md` §6 |
| ¿De dónde sale el CPC de 0,80 €? | Es un supuesto, marcado como ESTIMADO, con un escenario peor (1,20 €) y otro mejor (0,50 €) | `06_sem.md` §7 |
| ¿Cuántas conversiones habéis tenido? | Ninguna de campaña, porque no se ha lanzado. La del 15/12 es una prueba nuestra y no cuenta como captación | `08_medicion_dashboard.md` §3 y §4 |
| ¿Cómo sabéis que la medición funciona? | Entramos con un enlace UTM, enviamos el formulario y GA4 registró una solicitud con su fuente, en tiempo real | `evidencias/ga4/qa_utm_20261215_REGISTRO.md` |
| ¿Por qué no usáis Google Tag Manager? | Convivía con gtag, triplicaba las páginas vistas y creaba cookies sin permiso. Dejamos una sola instalación | Diario, fila 7 |
| ¿La web publicada es la que enseñáis? | Sí: es https://capital-zero.netlify.app/. Las medidas de rendimiento son de la web publicada el 04/12/2026 | `03_web_ux.md` §4 |
| ¿Dónde está el contacto? | En el menú de todas las páginas. Lleva al formulario de Quiénes somos, que valida los datos pero es una demostración y no los envía | `/quienes-somos/#contacto` |
| ¿Cómo se contrata? | Elegir plan, pedir la prueba, confirmación, 30 días gratis y decidir. La demo llega hasta la confirmación, sin pagos | `03_web_ux.md` §5 |
| ¿Cómo evitáis dar asesoramiento? | Con el posicionamiento, los textos legales, un asistente de reglas que rechaza «qué comprar» (19 de 19 pruebas) y palabras clave negativas en los anuncios | `tests/asistente.test.js` |
| ¿Por qué Instagram y TikTok y no LinkedIn? | Por los hábitos que suponemos en Lucía y Daniel (hipótesis). LinkedIn encajaría con Marta más adelante | `05_contenidos_y_social.md` §2 |
| Algunos vídeos hablan de ganar dinero. ¿No choca con la marca? | Sí, en cuatro. Al revisarlos vimos que el gancho promete más de lo que la marca defiende. No los usaríamos en anuncios y regrabaríamos el gancho con el riesgo al lado | `05_contenidos_y_social.md` §7 |
| ¿Cuántas visitas tienen los vídeos? | Del 7 al 13 de diciembre, la cuenta de TikTok sumó 1.900 visualizaciones, 67 me gusta, 9 comentarios y 3 compartidos, sin publicidad. El 95,5 % llegó desde «Para ti». Es una sola semana y un dato de toda la cuenta | `05_contenidos_y_social.md` §6 |
| ¿Los vídeos están hechos con IA? | Ocho sí: las animaciones, con voz sintética. En los ocho de TikTok habla una persona | `12_uso_ia.md` |
| ¿Qué app sale en los vídeos? | Un prototipo educativo aparte de la web, con 10.000 € virtuales. La web tiene su propio simulador, con datos simulados | [Galería de vídeos](../videos/) |
| ¿Qué haríais con un resultado malo? | Pausar el peor grupo, alinear anuncio y landing, simplificar el formulario y llevar el tráfico antes a la lección | Excel, hoja «Decisiones» |

## 3. Preparación

- Dos ensayos completos con cronómetro.
- Cada persona responde tres preguntas que no sean de su área y un caso de `10_caso_practico.md`.
- Abrir antes la web, el portfolio, el Excel y el vídeo «La caída del mercado», y comprobar el sonido.
