/* CapitalZero · simulador de cartera (datos SIMULADOS, deterministas).
   Una sola fuente de datos para: el simulador de la Home, /simulador/, la tabla textual y las imágenes estáticas
   (tools/generar_graficos.js usa CZSim.data()). Si cambias semillas o parámetros, regenera las imágenes. */
(function (root) {
  "use strict";
  function rng(seed) {
    return function () {
      seed |= 0; seed = seed + 0x6D2B79F5 | 0;
      var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  function gauss(r) { var u = r() || 1e-9, v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }
  var PRESETS = {
    prudente:    { seed: 1,  mu: 0.0035, sd: 0.018, name: "Prudente",    mix: "30/70", desc: "30 % acciones, 70 % renta fija" },
    equilibrada: { seed: 8,  mu: 0.006,  sd: 0.03,  name: "Equilibrada", mix: "60/40", desc: "60 % acciones, 40 % renta fija" },
    atrevida:    { seed: 13, mu: 0.0085, sd: 0.062, name: "Atrevida",    mix: "95/5",  desc: "95 % acciones, concentrada en tecnología" }
  };
  var rc = rng(4), common = []; for (var ci = 0; ci < 24; ci++) common.push(gauss(rc));
  function series(p) { var r = rng(p.seed), v = 100, a = [100]; for (var i = 0; i < 24; i++) { v *= 1 + p.mu + p.sd * (0.6 * common[i] + 0.4 * gauss(r)); a.push(v); } return a; }
  var IDX = (function () { var r = rng(88), v = 100, a = [100]; for (var i = 0; i < 24; i++) { v *= 1 + 0.0075 + 0.042 * (0.8 * common[i] + 0.2 * gauss(r)); a.push(v); } return a; })();
  function stats(a) {
    var rets = [], peak = a[0], mdd = 0;
    for (var i = 1; i < a.length; i++) { rets.push(a[i] / a[i - 1] - 1); peak = Math.max(peak, a[i]); mdd = Math.min(mdd, a[i] / peak - 1); }
    var m = rets.reduce(function (s, x) { return s + x; }, 0) / rets.length;
    var sd = Math.sqrt(rets.reduce(function (s, x) { return s + (x - m) * (x - m); }, 0) / (rets.length - 1));
    return { ret: (a[a.length - 1] / a[0] - 1) * 100, vol: sd * Math.sqrt(12) * 100, mdd: mdd * 100 };
  }
  function data() {
    var si = stats(IDX), out = { indice: { serie: IDX, stats: si }, carteras: {} };
    Object.keys(PRESETS).forEach(function (k) {
      var s = series(PRESETS[k]), st = stats(s);
      out.carteras[k] = { nombre: PRESETS[k].name, mezcla: PRESETS[k].mix, descripcion: PRESETS[k].desc, serie: s, stats: st, vs: st.ret - si.ret };
    });
    return out;
  }
  function fmt(n, d) { return n.toLocaleString("es-ES", { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function sign(n, d, u) { return (n >= 0 ? "+" : "−") + fmt(Math.abs(n), d) + u; }
  function verdictText(c, si) {
    return c.vs >= 0
      ? "La cartera <strong>" + c.nombre.toLowerCase() + "</strong> terminó <strong>" + fmt(c.vs, 1) + " pp por encima</strong> del S&amp;P 500 simulado, pero mira su peor caída: <strong>−" + fmt(Math.abs(c.stats.mdd), 1) + " %</strong>. ¿Habrías aguantado sin vender?"
      : "La cartera <strong>" + c.nombre.toLowerCase() + "</strong> quedó <strong>" + fmt(Math.abs(c.vs), 1) + " pp por debajo</strong> del S&amp;P 500 simulado, con una peor caída de <strong>−" + fmt(Math.abs(c.stats.mdd), 1) + " %</strong> frente al −" + fmt(Math.abs(si.mdd), 1) + " % del índice. Menos rentabilidad, menos sustos.";
  }
  /* Monta el simulador interactivo dentro de root (elementos con data-sim="...") */
  function mount(root) {
    if (!root) return;
    var D = data(), q = function (s) { return root.querySelector('[data-sim="' + s + '"]'); };
    var X0 = 44, X1 = 590, Y0 = 16, Y1 = 248, used = {};
    function draw(key, user) {
      var c = D.carteras[key], s = c.serie, all = s.concat(IDX), lo = Math.min.apply(null, all), hi = Math.max.apply(null, all);
      lo = Math.floor((lo - 3) / 10) * 10; hi = Math.ceil((hi + 3) / 10) * 10;
      var sx = function (i) { return X0 + (i / 24) * (X1 - X0); }, sy = function (v) { return Y1 - (v - lo) / (hi - lo) * (Y1 - Y0); };
      var g = "", step = (hi - lo) / 4;
      for (var k = 0; k <= 4; k++) { var v = lo + step * k, y = sy(v).toFixed(1); g += '<line class="gl" x1="' + X0 + '" x2="' + X1 + '" y1="' + y + '" y2="' + y + '"/><text class="ax" x="' + (X0 - 8) + '" y="' + (+y + 4) + '" text-anchor="end">' + Math.round(v) + "</text>"; }
      [0, 6, 12, 18, 24].forEach(function (m) { g += '<text class="ax" x="' + sx(m).toFixed(1) + '" y="270" text-anchor="middle">' + (m === 0 ? "Inicio" : "Mes " + m) + "</text>"; });
      q("grid").innerHTML = g;
      var path = function (a) { return a.map(function (v, i) { return (i ? "L" : "M") + sx(i).toFixed(1) + " " + sy(v).toFixed(1); }).join(""); };
      var dp = path(s);
      q("port").setAttribute("d", dp); q("idx").setAttribute("d", path(IDX));
      q("area").setAttribute("d", dp + "L" + X1 + " " + Y1 + "L" + X0 + " " + Y1 + "Z");
      q("dot").setAttribute("cx", sx(24)); q("dot").setAttribute("cy", sy(s[24]));
      q("ret").textContent = sign(c.stats.ret, 1, " %"); q("ret").className = c.stats.ret >= 0 ? "up" : "down";
      q("vol").textContent = fmt(c.stats.vol, 1) + " %";
      q("dd").textContent = "−" + fmt(Math.abs(c.stats.mdd), 1) + " %";
      q("vs").textContent = sign(c.vs, 1, " pp"); q("vs").className = c.vs >= 0 ? "up" : "down";
      q("verdict").innerHTML = verdictText(c, D.indice.stats);
      var desc = q("desc");
      if (desc) desc.textContent = "Evolución simulada de 24 meses de la cartera " + c.nombre.toLowerCase() + " (" + c.descripcion + ") frente a un S&P 500 simulado, en base 100. Cartera: " + sign(c.stats.ret, 1, " %") + ", peor caída −" + fmt(Math.abs(c.stats.mdd), 1) + " %. Índice: " + sign(D.indice.stats.ret, 1, " %") + ".";
      if (user && !used[key] && window.czAnalytics) { used[key] = 1; czAnalytics.track("simulator_use", { preset: key, page_type: root.getAttribute("data-page-type") || "home" }); }
    }
    var btns = root.querySelectorAll("[data-preset]");
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        btns.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        draw(b.getAttribute("data-preset"), true);
      });
    });
    var first = root.querySelector('[data-preset][aria-pressed="true"]');
    draw(first ? first.getAttribute("data-preset") : "equilibrada", false);
    var tb = q("tabla");
    if (tb) {
      var rows = Object.keys(D.carteras).map(function (k) { var c = D.carteras[k]; return "<tr><th scope=\"row\">" + c.nombre + " <small>(" + c.mezcla + ")</small></th><td>" + sign(c.stats.ret, 1, " %") + "</td><td>" + fmt(c.stats.vol, 1) + " %</td><td>−" + fmt(Math.abs(c.stats.mdd), 1) + " %</td><td>" + sign(c.vs, 1, " pp") + "</td></tr>"; });
      rows.push("<tr><th scope=\"row\">S&amp;P 500 simulado</th><td>" + sign(D.indice.stats.ret, 1, " %") + "</td><td>" + fmt(D.indice.stats.vol, 1) + " %</td><td>−" + fmt(Math.abs(D.indice.stats.mdd), 1) + " %</td><td>—</td></tr>");
      tb.innerHTML = rows.join("");
    }
  }
  var api = { data: data, mount: mount, fmt: fmt };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.CZSim = api;
})(typeof window !== "undefined" ? window : globalThis);
