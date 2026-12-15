# Conversión · Piezas 2 y 6

Responsables: Manuel Flores Clemente (medición) y Guillermo Casado Diaz (landing).

## 1. Conversión prioritaria

**Solicitud válida de prueba de 30 días enviada en la demo** = evento GA4 `generate_lead`, registrado **una sola vez** al llegar a `/prueba/gracias/` después de enviar un formulario válido.

- Por qué esta conversión y no la compra: la web es un prototipo sin pasarela de pago. La solicitud de prueba es la conducta valiosa más cercana al ingreso y la misma que buscan el SEM y las redes.
- Microconversiones (apoyo, no se suman a la principal): `cta_trial_click`, `simulator_use`, `cta_lesson_click`, `cta_simulator_click` y `assistant_question`.

## 2. Landing y formulario: `/prueba/`

| Elemento | Decisión |
|---|---|
| H1 | «Solicita tu prueba gratuita de 30 días» (coincide con el anuncio y la story P6) |
| Propuesta de intercambio de valor | 30 días de acceso gratis (lecciones de 10 minutos, simulador con dinero virtual) a cambio de nombre y email. Aviso antes del primer cobro, sin permanencia y cancelación en un clic |
| Campos | Nombre · Email · Plan (Starter, Pro o Elite, preseleccionado desde el CTA de origen) · «¿Desde dónde empiezas?» (opcional) · casilla de privacidad. Pocos campos: solo lo necesario para activar una prueba |
| Accesibilidad | Etiquetas visibles, resumen de errores con foco y enlaces a cada campo, `aria-invalid`, mensajes concretos («Escribe un email válido, por ejemplo nombre@dominio.es») |
| Honestidad de la demo | Antes del botón: «Esto es un prototipo académico… no se crea ninguna cuenta, no se pide ningún medio de pago, no se guarda tu nombre ni tu email y no se envía ninguna comunicación» |
| Reducción de fricción | «Qué pasa después» bajo el formulario; precios con IVA incluido; enlace a la lección gratis para quien aún no está listo |

**Privacidad**: el nombre y el email **no se guardan ni se envían** a GA4. El evento lleva solo `plan`, `cta_location`, `nivel`, `form_id=prueba_30_dias` y `lead_source=demo_web`. La E2E comprueba que ningún hit contiene nombre ni email.

## 3. Flujo completo: de la captación a la conversión

```mermaid
flowchart TD
  A[Instagram / TikTok<br>utm_medium=social] --> D
  B[Google orgánico<br>keyword map] --> D
  C[Google Ads<br>utm_medium=cpc] --> E
  D[Contenido: Home, blog, lección, simulador] -->|cta_trial_click<br>plan + cta_location| E
  E["/prueba/ · formulario"] -->|errores: generate_lead = 0| E
  E -->|envío válido: testigo cz_lead_pendiente en sessionStorage| F["/prueba/gracias/"]
  F -->|consume el testigo y envía generate_lead una vez| G[(GA4: evento clave)]
  F --> H[Email de bienvenida, día 0]
  H --> I[Día 3: primera cartera en el simulador]
  I --> J[Día 7: tutoría o artículo según el plan]
  J --> K[Día 25: aviso de fin de prueba y precio]
  K -->|sigue| L[Cliente de pago · versión real]
  K -->|cancela| M[Newsletter del blog con su consentimiento]
```

El 15/12/2026 repetimos el recorrido en la web publicada, con un enlace UTM y datos ficticios: GA4 registró 1 `generate_lead` en tiempo real (`08_medicion_dashboard.md` §4). El proceso visto desde la persona, en cinco pasos, está en `03_web_ux.md` §5.

Casos comprobados con la prueba automática del 02/12/2026 (MEDIDO, prueba técnica):

| Caso | Resultado esperado | Resultado |
|---|---|---|
| 1. Clic en un CTA sin enviar el formulario | `generate_lead` = 0; `cta_trial_click` = 1 con `plan=pro`, `cta_location=articulo_balance` | OK |
| 2. Formulario vacío | Resumen de errores con foco; `generate_lead` = 0 | OK |
| 2b. Email inválido | Mensaje concreto; `generate_lead` = 0 | OK |
| 3. Envío válido | `generate_lead` = 1 con `plan`, `cta_location`, `form_id` y `nivel` | OK |
| Recargar la confirmación | No duplica `generate_lead` | OK |
| Atribución | El primer hit lleva la UTM de la sesión | OK |

## 4. Mensajes de seguimiento (nurturing)

La pieza de seguimiento principal está publicada en `/prueba/gracias/` (en la demo se muestra pero no se envía):

> **Asunto**: Tu prueba de 30 días empieza aquí (y tu primera tarea dura 10 minutos)
> Hola: Gracias por solicitar la prueba del plan {plan}. Tienes 30 días para aprender y practicar sin arriesgar ni un euro. **Tu primera tarea (10 minutos)**: haz la lección «La peor caída». Después, elige una cartera de ejemplo en el simulador y compárala con el S&P 500. Antes del día 30 te escribiremos para recordarte que la prueba termina y cuánto se cobraría si sigues. Si no quieres seguir, cancelas en un clic. Recuerda: CapitalZero es formación. Nunca te diremos qué comprar o vender.

Secuencia completa (versión real; herramienta propuesta: Brevo, plan gratuito, con doble opt-in):

| Día | Asunto | Objetivo | CTA | Métrica |
|---|---|---|---|---|
| 0 | Tu prueba de 30 días empieza aquí | Activación | Lección «La peor caída» | Clics (UTM `utm_medium=email&utm_content=d0`) |
| 3 | Tu primera cartera, en 5 minutos | Usar el simulador | `/simulador/` | `simulator_use` con `utm_medium=email` |
| 7 | Starter/Pro: lee un balance · Elite: reserva tu tutoría | Valor por plan | Artículo del balance o reserva | Clics |
| 25 | Tu prueba termina el día 30: esto es lo que se cobraría | Transparencia y conversión a pago | Seguir o cancelar | Conversión a pago y cancelaciones (versión real) |
| 31 (si cancela) | ¿Seguimos en contacto? | Relación | Suscribirse a la newsletter | Altas |

Ningún email recomienda productos ni promete rentabilidades.
