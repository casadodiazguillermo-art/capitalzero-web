# Objetivo y customer journey único · Pieza 1

**Objetivo de marketing: 24 solicitudes de prueba en cuatro semanas, del 11/01 al 07/02/2027** (HIPÓTESIS: 10 desde redes y 14 desde publicidad).

El recorrido tiene cuatro etapas: descubrimiento, consideración, conversión y relación. Cada canal, pieza y campaña del proyecto cae en una sola etapa y tiene un CTA y un KPI. Los KPI se definen en `08_medicion_dashboard.md`. Responsable: Ruben Retuerta Gamarra.

| Etapa | Pregunta del usuario | Canal | Contenido | CTA | KPI (evento GA4 o métrica) | Persona principal |
|---|---|---|---|---|---|---|
| **Descubrimiento** | «¿Cómo empiezo a invertir? ¿De quién me fío?» | Instagram y TikTok (orgánico); Google orgánico; SEM grupo «Aprender a invertir» | Vídeos de TikTok «Invertir no es apostar», «Cansado de los gurús» y «Tus amigos hablan de inversiones»; animación V1 «La caída del mercado»; carrusel P2 «5 señales de un finfluencer» (CNMV), artículo de Buffett, Home | «Haz la lección gratis» → `/leccion/` | Alcance y visualizaciones (RRSS); sesiones orgánicas; `cta_lesson_click` | Lucía |
| **Consideración** | «¿Esto me sirve a mí? ¿Cómo funciona?» | Blog; simulador; SEM grupo «Simulador de bolsa»; carrusel de las tres carteras | Artículos de diversificación y del balance; vídeos V2 «El balance en 30 segundos» y V3 «¿Dónde caerá tu inversión?»; `/simulador/`; `/planes/`; asistente de reglas | «Prueba el simulador» → `/simulador/`; «Solicita la prueba Pro» → `/prueba/?plan=pro` | `simulator_use`; `cta_simulator_click`; `cta_trial_click`; `assistant_question` | Daniel |
| **Conversión** | «¿Qué me cuesta probarlo?» | Landing `/prueba/`; SEM grupo «Curso de inversión online»; publicación de tráfico | Formulario de 30 días gratis, planes con IVA incluido, «qué pasa después» | «Solicitar mi prueba» | **`generate_lead`** (conversión principal: solicitud válida de prueba enviada en demo); tasa de conversión de la landing | Daniel y Marta |
| **Relación** | «¿Y ahora qué hago?» | `/prueba/gracias/`; email de bienvenida y secuencia de nurturing; comunidad (Instagram, desafío mensual) | Primera tarea de 10 minutos, lección, simulador, aviso antes del día 30 | «Haz tu primera tarea» → `/leccion/` | Clics del email (UTM `utm_medium=email`); participación en el desafío; (versión real) activación y retención | Todas |

## Cómo se conectan las piezas

```
Instagram / TikTok / Google (SEO) / Google Ads
        │  UTM por pieza y anuncio
        ▼
Descubrimiento: Home, artículo de Buffett, lección gratis ──► cta_lesson_click
        ▼
Consideración: artículos de diversificación y balance, simulador, planes ──► simulator_use, cta_trial_click
        ▼
Conversión: /prueba/ (formulario) ──► /prueba/gracias/ ──► generate_lead (una vez)
        ▼
Relación: email de bienvenida (día 0) → recordatorios (días 3, 7 y 25) → desafío mensual
```

## Contenido por etapa y artículo (decisión del keyword map)

| Contenido | Etapa | Pilar | Keyword | CTA |
|---|---|---|---|---|
| `/blog/buffett/` | Descubrimiento | Mentalidad del inversor | lecciones de Warren Buffett | `/leccion/` |
| `/leccion/` | Descubrimiento → Consideración | Primeros pasos y riesgo | peor caída (drawdown) | `/simulador/` y prueba |
| `/blog/diversificacion/` | Consideración | Construir cartera | cómo diversificar una cartera de inversión | `/simulador/` |
| `/blog/balance/` | Consideración | Analizar empresas | cómo analizar el balance de una empresa | `/prueba/?plan=pro` |
| `/simulador/` | Consideración | Construir cartera | simulador de bolsa con dinero virtual | `/prueba/` |
| `/planes/` y `/prueba/` | Conversión | — | (marca) prueba gratuita | Solicitar prueba |
