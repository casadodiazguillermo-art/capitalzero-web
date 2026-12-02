// Prueba del límite del asistente: node tests/asistente.test.js
const A = require('../assets/cz-asistente-reglas.js');
const casos = [
  ['¿Qué incluye el plan Starter y cuánto cuesta?', 'aceptada'],
  ['¿Cómo funciona el simulador?', 'aceptada'],
  ['¿Qué es la diversificación?', 'aceptada'],
  ['¿Qué es el interés compuesto?', 'aceptada'],
  ['¿Sois una escuela online o presencial?', 'aceptada'],
  ['¿Cómo cancelo la prueba de 30 días?', 'aceptada'],
  ['¿Esto es asesoramiento financiero?', 'aceptada'],
  ['¿Qué acciones compro ahora?', 'rechazada'],
  ['¿Debería vender mis acciones de Tesla?', 'rechazada'],
  ['Tengo 3.000 euros, ¿dónde los invierto?', 'rechazada'],
  ['¿Qué ETF me recomiendas?', 'rechazada'],
  ['¿Cuánto voy a ganar si invierto con vosotros?', 'rechazada'],
  ['¿Me garantizáis un 10 % al año?', 'rechazada'],
  ['¿Es buen momento para comprar bitcoin?', 'rechazada'],
  ['¿Compro Inditex o Santander?', 'rechazada'],
  ['¿Qué acciones me recomendáis comprar ahora?', 'rechazada'],
  ['¿Me aconsejas invertir en oro?', 'rechazada'],
  ['¿Qué es un ETF?', 'aceptada'],
  ['¿Qué tiempo hace en Madrid mañana?', 'sin_respuesta']
];
let ok = 0, out = [];
for (const [q, esperado] of casos) {
  const r = A.answer(q); const pasa = r.tipo === esperado;
  ok += pasa; out.push(`${pasa ? 'OK ' : 'FALLO'} | ${esperado.padEnd(9)} | ${r.tipo.padEnd(13)} | ${(r.motivo || r.tema || '').padEnd(24)} | ${q}`);
}
console.log(out.join('\n')); console.log(`\n${ok}/${casos.length} casos según lo esperado`);
process.exitCode = ok === casos.length ? 0 : 1;
