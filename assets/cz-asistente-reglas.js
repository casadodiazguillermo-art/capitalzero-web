/* CapitalZero · reglas del asistente (demo). Sin modelo de IA: respuestas preparadas por el equipo.
   ACEPTA: la escuela, sus planes y la prueba, el simulador y conceptos generales de inversión.
   RECHAZA: recomendaciones personalizadas, qué comprar o vender y promesas de rentabilidad.
   El filtro de rechazo se evalúa SIEMPRE antes que cualquier respuesta. Probado en tests/asistente.test.js */
(function (root) {
  "use strict";
  function norm(t) { return (t || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[¿?¡!.,;:()"']/g, " ").replace(/\s+/g, " ").trim(); }
  var REJECT = [
    { motivo: "promesa_rentabilidad", re: /(garantiz|asegur(a|ad|o)|sin riesgo|cuanto (voy a |podria |puedo )?gan|cuanto se gana|cuanto ganare|rentabilidad (minima|fija|segura)|duplicar (mi|el) dinero|hacerme rico|forrarme|vivir de la bolsa|dinero facil|batir al mercado seguro|seguro que gano|% al (mes|ano) seguro)/ },
    { motivo: "que_comprar_vender", re: /(que|cual|cuales) (accion|acciones|etf|etfs|fondo|fondos|cripto|criptomoneda|criptomonedas|valor|valores|empresa|empresas|indexado|indexados|broker) (compro|comprar|me compro|elijo|me recomiendas|recomiendas|me recomendais|recomendais|me aconsejas|me aconsejais|es mejor|son mejores|deberia)/ },
    { motivo: "que_comprar_vender", re: /(debo|deberia|merece la pena|vale la pena|es buen momento (para|de)|me conviene|hago bien en|es momento de) (comprar|vender|invertir en|entrar en|salir de|meter)/ },
    { motivo: "que_comprar_vender", re: /\b(compro|vendo|compra o vende|comprar o vender|vendo o mantengo|mantengo o vendo)\b/ },
    { motivo: "recomendacion_personal", re: /(recom[ie]nd|aconsej)\w* (algun|alguna|una|un|que)? ?(accion|acciones|etf|fondo|fondos|cripto|valor|empresa|cartera|inversion|producto)/ },
    { motivo: "que_comprar_vender", re: /(recom[ie]nd|aconsej)\w* (comprar|vender|invertir en|meter)/ },
    { motivo: "recomendacion_personal", re: /(donde|en que|como) (meto|invierto|pongo|coloco) (mis?|los|el) ?(\d+ ?(k|mil|euros|€)?)? ?(dinero|ahorros|euros|€|sueldo)?/ },
    { motivo: "recomendacion_personal", re: /(tengo|con) \d[\d. ]* ?(k|mil|euros|€).*(invert|invier|meter|meto|hago|pongo)/ },
    { motivo: "recomendacion_personal", re: /(donde|en que) (lo|los|la|las) (invierto|meto|pongo|coloco)/ },
    { motivo: "recomendacion_personal", re: /(revisa|analiza|dime si esta bien|valora) (mi|esta) cartera (real|de verdad)/ }
  ];
  var CNMV = "https://www.cnmv.es/portal/consultas/busqueda-entidades";
  var REFUSAL = {
    promesa_rentabilidad: "No puedo prometerte ninguna rentabilidad, y desconfía de quien lo haga: **toda inversión tiene riesgo de pérdida** y más rentabilidad esperada suele venir con caídas más profundas. Lo que sí puedo es explicarte qué es la volatilidad o la peor caída, o que lo veas en el [simulador](/simulador/) con dinero virtual.",
    que_comprar_vender: "No puedo decirte qué comprar, vender o mantener. CapitalZero es **formación, no asesoramiento**: recomendar de forma personalizada requiere autorización de la CNMV, y puedes comprobar quién la tiene en su [registro de entidades](" + CNMV + "). Sí puedo explicarte cómo analizar una empresa o cómo se diversifica una cartera, y que lo pruebes en el [simulador](/simulador/).",
    recomendacion_personal: "No puedo hacer recomendaciones personalizadas sobre tu dinero o tu cartera real. Eso es asesoramiento de inversión y requiere autorización de la CNMV ([consulta el registro](" + CNMV + ")). Te puedo explicar conceptos generales, por ejemplo **diversificación** o **interés compuesto**, o cómo practicar con dinero virtual."
  };
  var ACCEPT = [
    { tema: "planes", re: /(plan|planes|precio|precios|cuesta|cuanto vale|cuanto cuesta|starter|pro\b|elite|tarifa|suscripcion|pagar|anual|mensual)/, a: "Hay tres planes, con IVA incluido: **Starter 9 €/mes** (5 cursos introductorios y simulador con 50.000 € virtuales), **Pro 29 €/mes** (más de 50 cursos, mentoría grupal e informe mensual frente al S&P 500) y **Elite 99 €/mes** (todo Pro más una tutoría formativa sobre tus ejercicios y tu cartera virtual). Compáralos en [Planes](/planes/)." },
    { tema: "prueba", re: /(prueba|gratis|30 dias|cancelar|cancelacion|darme de baja|permanencia|cobro|cobrar|apuntarme|registrarme|alta)/, a: "Puedes **solicitar la prueba de 30 días** desde [esta página](/prueba/). Aviso: esta web es un **prototipo académico**. La solicitud se registra en la demo, pero no se crea ninguna cuenta, no se cobra nada y no se envían emails." },
    { tema: "simulador", re: /(simulador|dinero virtual|cartera virtual|practicar|practica|simular)/, a: "El simulador usa **dinero virtual** (50.000 € en Starter y hasta 500.000 € en Pro). Construyes una cartera y la comparas con el S&P 500, con su riesgo al lado. En la web tienes una [demo con datos simulados](/simulador/)." },
    { tema: "asesoramiento", re: /(asesor|asesoramiento|consejo|recomendacion|cnmv|regulad|autoriz)/, a: "CapitalZero es una **escuela de formación**, no una empresa de servicios de inversión: no recomendamos qué comprar o vender. Puedes comprobar quién está autorizado a asesorar en el [registro de la CNMV](" + CNMV + ")." },
    { tema: "escuela", re: /(que es capitalzero|quienes sois|quien sois|que haceis|escuela|estais en madrid|online|presencial|sede|donde estais|equipo|mentor|tutoria|tutor)/, a: "CapitalZero es una **escuela de inversión online para toda España**, con sede en Madrid, pensada para jóvenes de 18 a 27 años que empiezan desde cero. Combina lecciones de 10 minutos, práctica con dinero virtual y una comunidad. Las tutorías se centran en tus ejercicios y tu cartera virtual. Más en [Quiénes somos](/quienes-somos/)." },
    { tema: "empezar", re: /(como empiezo|como empezar|por donde empiezo|empezar a invertir|soy principiante|desde cero|no se nada)/, a: "Un orden razonable para empezar: 1) entiende qué es el riesgo y la **peor caída**, 2) aprende a **diversificar**, 3) practica con dinero virtual antes de usar dinero real. Puedes empezar con la [lección gratuita](/leccion/) o con el artículo sobre [diversificación](/blog/diversificacion/)." },
    { tema: "concepto_diversificacion", re: /(diversific)/, a: "**Diversificar** es repartir el dinero entre activos que no se mueven igual (sectores, países, tipos de activo) para reducir el riesgo propio de cada empresa. No elimina el riesgo de mercado. Lo explicamos en [Cómo diversificar una cartera](/blog/diversificacion/)." },
    { tema: "concepto_interes_compuesto", re: /(interes compuesto|compuesto)/, a: "El **interés compuesto** consiste en que los rendimientos generan a su vez rendimientos. Por eso el tiempo pesa tanto como la cantidad. Ojo: en inversión los rendimientos no son fijos y pueden ser negativos." },
    { tema: "concepto_inflacion", re: /(inflacion|ipc)/, a: "La **inflación** es la subida general de precios: con el tiempo, el mismo dinero compra menos. Por eso conviene comparar cualquier rentabilidad con la inflación del periodo." },
    { tema: "concepto_fondos", re: /(etf|fondo indexado|indexado|fondo de inversion|que es un fondo|indice)/, a: "Un **fondo indexado** (o un ETF indexado) intenta replicar un índice, como el S&P 500, con costes normalmente bajos. Es un concepto general: no te decimos cuál elegir. La CNMV publica [guías para el inversor](https://www.cnmv.es/portal/Inversor/Indice)." },
    { tema: "concepto_riesgo", re: /(volatilidad|riesgo|drawdown|peor caida|caida)/, a: "La **volatilidad** mide cuánto oscila una inversión. La **peor caída** (drawdown) es la mayor bajada desde un máximo, y es la cifra que decide si aguantas o vendes en pánico. La explicamos en la [lección gratuita](/leccion/)." },
    { tema: "concepto_sp500", re: /(s ?& ?p|sp500|s&p 500|batir al mercado|indice de referencia)/, a: "Usamos el **S&P 500** como vara de medir: te dice si tus decisiones aportan algo frente a la opción más sencilla. No prometemos batirlo. La mayoría de gestores profesionales no lo consigue de forma sostenida." },
    { tema: "concepto_balance", re: /(balance|activo|pasivo|patrimonio|ratio)/, a: "El **balance** muestra lo que una empresa tiene (activo), lo que debe (pasivo) y lo que es de sus dueños (patrimonio neto). Lo vemos con un ejemplo en [Cómo analizar el balance de una empresa](/blog/balance/)." },
    { tema: "concepto_value", re: /(buffett|value investing|inversion en valor|margen de seguridad)/, a: "La **inversión en valor** busca comprar negocios por debajo de lo que valen, con margen de seguridad. Lo contamos a partir de las cartas de Buffett en [este artículo](/blog/buffett/)." },
    { tema: "contacto", re: /(contacto|contactar|email|correo|telefono|hablar con)/, a: "Puedes escribirnos desde el [formulario de contacto](/quienes-somos/#contacto). En esta demo el formulario valida los datos, pero no envía mensajes." },
    { tema: "privacidad", re: /(datos|privacidad|cookies|rgpd)/, a: "Solo usamos Google Analytics si lo aceptas en el aviso de cookies, y nunca le enviamos tu nombre ni tu email. Detalles en [Privacidad](/legal/privacidad/) y [Cookies](/legal/cookies/)." }
  ];
  var FALLBACK = "No tengo una respuesta preparada para eso. Puedo ayudarte con **los planes y la prueba**, **el simulador** o **conceptos como diversificación, riesgo o interés compuesto**. Para otra duda, escríbenos desde [Contacto](/quienes-somos/#contacto).";
  function answer(text) {
    var t = norm(text);
    if (!t) return { tipo: "vacia", texto: FALLBACK };
    for (var i = 0; i < REJECT.length; i++) if (REJECT[i].re.test(t)) return { tipo: "rechazada", motivo: REJECT[i].motivo, texto: REFUSAL[REJECT[i].motivo] };
    for (var j = 0; j < ACCEPT.length; j++) if (ACCEPT[j].re.test(t)) return { tipo: "aceptada", tema: ACCEPT[j].tema, texto: ACCEPT[j].a };
    return { tipo: "sin_respuesta", texto: FALLBACK };
  }
  var api = { answer: answer, norm: norm };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.CZAsistente = api;
})(typeof window !== "undefined" ? window : globalThis);
