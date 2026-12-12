const fs = require('fs'), path = require('path');
const here = f => path.join(__dirname, f);
const cont = fs.readFileSync(here('conteudo.js'), 'utf8');
const cod = {};
for (const f of fs.readdirSync(here('../codigos'))) if (f.endsWith('.py')) cod[f] = fs.readFileSync(here('../codigos/' + f), 'utf8').replace(/\r/g, '').trimEnd();
const { E } = new Function(cont + ';return{E}')();
const usados = new Set(E.flatMap(e => e.passos.map(p => p.c).filter(Boolean)));
console.log('códigos faltando:', [...usados].filter(c => !cod[c]), 'sobrando:', Object.keys(cod).filter(c => !usados.has(c)));
const html = fs.readFileSync(here('modelo.html'), 'utf8')
  .replace('/*CONTEUDO*/', () => cont)
  .replace('/*CODIGOS*/', () => JSON.stringify(cod).replace(/</g, '\\u003c'));
fs.writeFileSync(here('../index.html'), html);
let t = 0;
E.forEach((e, i) => { const m = e.passos.reduce((a, p) => a + (p.op ? 0 : p.m), 0); t += m; console.log(i, e.n, m); });
console.log('horas', t / 60);
