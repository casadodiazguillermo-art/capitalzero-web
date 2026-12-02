/* CapitalZero · medición (GA4 G-RT4VM4F7YQ)
   Una sola instalación: gtag.js, sin GTM. Modo de consentimiento básico:
   - Sin elección o con «Rechazar»: no se carga Google Analytics, no se envían hits ni se crean cookies _ga.
   - Con «Aceptar»: se carga gtag.js y se envía el page_view de la página actual.
   Eventos propios (sin datos personales): cta_trial_click, simulator_use, generate_lead, assistant_question.
   QA: window.czEvents guarda localmente cada evento pedido (enviado o no). Con ?cz_debug=1 se activa debug_mode (DebugView). */
(function (w, d) {
  "use strict";
  var ID = "G-RT4VM4F7YQ", KEY = "cz_consent", loaded = false;
  w.dataLayer = w.dataLayer || [];
  function gtag() { w.dataLayer.push(arguments); }
  w.gtag = gtag;
  function read() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  var debug = /[?&]cz_debug=1\b/.test(location.search);
  try { if (debug) sessionStorage.setItem("cz_debug", "1"); else debug = sessionStorage.getItem("cz_debug") === "1"; } catch (e) {}
  gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: read() === "granted" ? "granted" : "denied" });
  function load() {
    if (loaded) return; loaded = true;
    var s = d.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
    d.head.appendChild(s);
    gtag("js", new Date());
    gtag("config", ID, debug ? { debug_mode: true } : {});
  }
  function clearCookies() {
    var h = location.hostname;
    d.cookie.split(";").forEach(function (c) {
      var n = c.split("=")[0].trim();
      if (/^_ga/.test(n)) ["", "; domain=" + h, "; domain=." + h].forEach(function (dom) { d.cookie = n + "=; Max-Age=0; path=/" + dom; });
    });
  }
  w.czEvents = [];
  w.czAnalytics = {
    state: read,
    consent: function (v) {
      try { localStorage.setItem(KEY, v); } catch (e) {}
      gtag("consent", "update", { analytics_storage: v });
      if (v === "granted") load(); else clearCookies();
    },
    track: function (name, params) {
      var ok = read() === "granted";
      w.czEvents.push({ event: name, params: params || {}, enviado: ok, t: new Date().toISOString() });
      if (ok) gtag("event", name, params || {});
    }
  };
  if (read() === "granted") load();
  /* Clics en CTA: cualquier elemento con data-track. La ubicación del CTA se guarda para la landing.
     Si el clic navega, se espera a que gtag confirme el envío (event_callback) con un máximo de 800 ms. */
  d.addEventListener("click", function (e) {
    var el = e.target.closest && e.target.closest("[data-track]");
    if (!el) return;
    var params = { plan: el.getAttribute("data-plan") || "sin_plan", cta_location: el.getAttribute("data-cta-location") || "sin_ubicacion" };
    try { sessionStorage.setItem("cz_last_cta", params.cta_location); } catch (x) {}
    var href = el.tagName === "A" && el.getAttribute("href");
    var nav = href && !el.target && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey && e.button === 0;
    if (nav && read() === "granted") {
      e.preventDefault();
      var done = false, go = function () { if (!done) { done = true; location.href = el.href; } };
      w.czEvents.push({ event: el.getAttribute("data-track"), params: params, enviado: true, t: new Date().toISOString() });
      gtag("event", el.getAttribute("data-track"), Object.assign({ event_callback: go, event_timeout: 800 }, params));
      setTimeout(go, 900);
    } else {
      w.czAnalytics.track(el.getAttribute("data-track"), params);
    }
  }, true);
})(window, document);
