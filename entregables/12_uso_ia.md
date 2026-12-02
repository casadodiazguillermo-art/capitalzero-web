# Declaración de uso de inteligencia artificial

El PDF admite IA generativa «con uso declarado» (misión 4) y como herramienta posible en la misión 0. Esta es nuestra declaración.

| Herramienta | Para qué se usó | Qué revisó el equipo |
|---|---|---|
| Claude (Anthropic), como asistente de programación en Claude Code | Código de la web (parches reproducibles, landing, medición GA4 con consentimiento, simulador, asistente de reglas); pruebas automáticas (E2E con Playwright, prueba de red de GA4, Lighthouse); auditoría SEO reproducible; generación de las plantillas de las piezas sociales; borradores de los documentos de `entregables/` | Decisiones de marca, público, reparto de áreas y nombres del equipo; validación de que cada cifra tiene fuente; aprobación antes de publicar en `main` |
| Claude en claude.ai (prototipo inicial) | Primer prototipo de la web como artifact | Se sustituyó por la web en Netlify |

**Reglas que aplicamos con la IA**

1. **Ninguna cifra sin fuente.** Si un dato no se pudo verificar (volúmenes, Trends, encuesta, resultados de campaña), se escribe «pendiente» y se explica qué falta. Ejemplo real: la IA detectó que el «19 %» de Quiénes somos no aparecía en el informe del Banco de España y se sustituyó.
2. **Etiquetas en cada dato**: VERIFICADO, MEDIDO, ESTIMADO o HIPÓTESIS.
3. **La IA no sustituye las herramientas con login** (Trends, Keyword Planner, Search Console, GA4): esas tareas quedan para el equipo.
4. **El asistente de la web no usa IA**: es un asistente de reglas, porque en Netlify no hay modelo disponible y así se garantiza que nunca da recomendaciones de inversión.
5. **Los textos se revisan** antes de publicarse; los de las piezas sociales y los anuncios cumplen la regla «formación, no asesoramiento».
