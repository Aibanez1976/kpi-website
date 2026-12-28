// Uso: node QA/progress.mjs [--strict]
// Lee docs/REQUISITOS.md y docs/ESTADO.md y dice qué porcentaje está hecho y qué falta.
import { readFileSync } from 'node:fs';
const root = new URL('..', import.meta.url).pathname;
const read = (p) => readFileSync(root + p, 'utf8');
const rows = (txt) => txt.split('\n').filter((l) => /^\|\s*R-\d+/.test(l)).map((l) => l.split('|').map((s) => s.trim()).slice(1, -1));
const GROUPS = [[1,19,'Contenido'],[20,29,'Diseño'],[30,39,'Funcional'],[40,49,'CRM'],[50,59,'Seguridad'],[60,69,'Rendimiento y SEO'],[70,79,'Despliegue']];
const groupOf = (id) => { const n = parseInt(id.slice(2), 10); return (GROUPS.find(([a, b]) => n >= a && n <= b) || [0, 0, 'Otros'])[2]; };
const reqs = rows(read('docs/REQUISITOS.md')).map((c) => ({ id: c[0], txt: c[1], tarea: c[3], pri: c[4] }));
const est = Object.fromEntries(rows(read('docs/ESTADO.md')).map((c) => [c[0], { st: (c[1] || '').toLowerCase(), ev: c[2] || '' }]));
const issues = [];
const VALID = ['pendiente', 'en_curso', 'hecho', 'bloqueado'];
for (const r of reqs) {
  const e = est[r.id];
  if (!e) { issues.push(`${r.id} no está en ESTADO.md`); continue; }
  if (!VALID.includes(e.st)) issues.push(`${r.id}: estado inválido “${e.st}”`);
  if (e.st === 'hecho' && e.ev.length < 5) issues.push(`${r.id}: marcado hecho sin evidencia`);
  if (e.st === 'bloqueado' && e.ev.length < 5) issues.push(`${r.id}: bloqueado sin motivo`);
}
for (const id of Object.keys(est)) if (!reqs.find((r) => r.id === id)) issues.push(`${id} está en ESTADO.md pero no en REQUISITOS.md`);
const st = (r) => (est[r.id] ? est[r.id].st : 'pendiente');
const done = (list) => list.filter((r) => st(r) === 'hecho').length;
const pct = (a, b) => (b ? Math.round((100 * a) / b) : 100);
const bar = (p) => '█'.repeat(Math.round(p / 5)).padEnd(20, '░');
const P1 = reqs.filter((r) => r.pri === 'P1');
console.log(`AVANCE GLOBAL   ${bar(pct(done(reqs), reqs.length))} ${pct(done(reqs), reqs.length)} % (${done(reqs)}/${reqs.length})`);
console.log(`PRIORIDAD P1    ${bar(pct(done(P1), P1.length))} ${pct(done(P1), P1.length)} % (${done(P1)}/${P1.length})\n`);
for (const [, , g] of GROUPS) {
  const l = reqs.filter((r) => groupOf(r.id) === g);
  if (l.length) console.log(`${g.padEnd(20)} ${bar(pct(done(l), l.length))} ${done(l)}/${l.length}`);
}
const pend = reqs.filter((r) => st(r) !== 'hecho').sort((a, b) => a.pri.localeCompare(b.pri) || parseInt(a.tarea) - parseInt(b.tarea));
console.log(`\nFALTA (${pend.length}), primero P1:`);
for (const r of pend.slice(0, 15)) console.log(`  [${r.pri}] ${r.id} (tarea ${r.tarea}, ${st(r)}) ${r.txt}`);
if (pend.length > 15) console.log(`  … y ${pend.length - 15} más; ver docs/ESTADO.md`);
const blocked = reqs.filter((r) => st(r) === 'bloqueado');
if (blocked.length) { console.log('\nBLOQUEADOS:'); for (const r of blocked) console.log(`  ${r.id}: ${est[r.id].ev}`); }
if (issues.length) { console.log('\nINCONSISTENCIAS:'); for (const i of issues) console.log('  - ' + i); }
const listo = P1.every((r) => st(r) === 'hecho') && issues.length === 0;
console.log(`\nLISTO PARA PRODUCCIÓN: ${listo ? 'SÍ' : 'NO'}`);
if (process.argv.includes('--strict') && !listo) process.exit(1);
