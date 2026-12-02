/* Banner de cookies de CapitalZero. Depende de /assets/cz-analytics.js (cargado antes en <head>).
   Google Analytics solo se carga si la persona acepta. «Rechazar» no carga nada y borra cookies _ga previas. */
(function () {
  var d = document;
  function save(v) { window.czAnalytics && czAnalytics.consent(v); }
  function show() {
    if (d.getElementById("cz-cookies")) return;
    var css = d.createElement("style");
    css.textContent =
      "#cz-cookies{position:fixed;left:16px;right:16px;bottom:16px;z-index:2147483000;max-width:560px;margin:0 auto;" +
      "background:#06182a;color:#f4e3d1;border:1px solid rgba(244,227,209,.3);border-radius:14px;padding:18px 20px;" +
      "font:15px/1.5 Archivo,system-ui,sans-serif;box-shadow:0 12px 40px rgba(0,0,0,.35)}" +
      "#cz-cookies p{margin:0 0 14px}#cz-cookies a{color:#4cc7da}#cz-cookies div{display:flex;gap:10px;flex-wrap:wrap;justify-content:flex-end}" +
      "#cz-cookies button{font:inherit;font-weight:600;cursor:pointer;border-radius:999px;padding:10px 20px;min-height:44px;border:1px solid #f4e3d1}" +
      "#cz-cookies button:focus-visible{outline:3px solid #4cc7da;outline-offset:2px}" +
      "#cz-cookies .no{background:transparent;color:#f4e3d1}#cz-cookies .yes{background:#4cc7da;border-color:#4cc7da;color:#06182a}";
    var box = d.createElement("section");
    box.id = "cz-cookies";
    box.setAttribute("aria-label", "Preferencias de cookies");
    box.innerHTML =
      "<p>Si aceptas, usamos Google Analytics para contar visitas y mejorar la web. Si rechazas, no se carga. " +
      '<a href="/legal/cookies/">Más información sobre cookies</a>.</p>' +
      '<div><button type="button" class="no">Rechazar</button><button type="button" class="yes">Aceptar</button></div>';
    box.querySelector(".yes").onclick = function () { save("granted"); close(); };
    box.querySelector(".no").onclick = function () { save("denied"); close(); };
    function close() { box.remove(); css.remove(); }
    d.head.appendChild(css);
    d.body.appendChild(box);
  }
  window.czCookieSettings = show;
  d.addEventListener("click", function (e) {
    var t = e.target.closest && e.target.closest("[data-cookie-settings]");
    if (t) { e.preventDefault(); show(); var b = d.querySelector("#cz-cookies .no"); b && b.focus(); }
  });
  var stored = window.czAnalytics ? czAnalytics.state() : null;
  if (!stored) { if (d.body) show(); else d.addEventListener("DOMContentLoaded", show); }
})();
