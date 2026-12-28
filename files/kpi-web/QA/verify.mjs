// Uso: node QA/verify.mjs   (después de `npm run build`). Escribe QA/verify.txt. Sale con 1 si hay ERROR.
import { readdirSync, readFileSync, existsSync, statSync, writeFileSync } from 'node:fs';
import { join, relative } from 'node:path';
import { gzipSync } from 'node:zlib';
const root = new URL('..', import.meta.url).pathname;
const dist = join(root, 'site/dist');
const out = []; let errors = 0, warns = 0;
const E = (id, m) => { errors++; out.push(`ERROR [${id}] ${m}`); };
const W = (id, m) => { warns++; out.push(`AVISO [${id}] ${m}`); };
const OK = (id, m) => out.push(`OK    [${id}] ${m}`);
const finish = () => { out.push(`\nRESUMEN: ${errors} errores, ${warns} avisos`); writeFileSync(join(root, 'QA/verify.txt'), out.join('\n') + '\n'); console.log(out.join('\n')); process.exit(errors ? 1 : 0); };
const walk = (d, fn) => { for (const n of readdirSync(d)) { const p = join(d, n); statSync(p).isDirectory() ? walk(p, fn) : fn(p); } };
if (!existsSync(dist)) { E('R-071', 'no existe site/dist; ejecutar npm run build'); finish(); }
const files = []; walk(dist, (p) => files.push(p));
const htmls = files.filter((p) => p.endsWith('.html'));
const FORBIDDEN = /l[ií]deres|los mejores|garantizad|100\s?%|cero riesgo|exclusiv/i;
const ALLOWED = { script: [], link: [], img: ['i.ytimg.com'], iframe: ['www.youtube-nocookie.com'] };
const titles = new Map(); let ph = 0, forb = 0, inl = 0, ext = 0, meta = 0;
for (const p of htmls) {
  const rel = '/' + relative(dist, p); const t = readFileSync(p, 'utf8');
  if (t.includes('{{')) { ph++; E('R-010', `${rel}: contiene {{`); }
  const m = t.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, '').match(FORBIDDEN);
  if (m) { forb++; E('R-009', `${rel}: frase prohibida “${m[0]}”`); }
  if (/\sstyle\s*=\s*["']/i.test(t)) { inl++; E('R-050', `${rel}: atributo style en línea`); }
  if (/<script(?![^>]*\bsrc=)(?![^>]*application\/ld\+json)[^>]*>/i.test(t)) { inl++; E('R-050', `${rel}: script en línea`); }
  if (/\son[a-z]+\s*=\s*["']/i.test(t)) { inl++; E('R-050', `${rel}: manejador on* en línea`); }
  for (const [tag, attr] of [['script', 'src'], ['link', 'href'], ['img', 'src'], ['iframe', 'src']]) {
    for (const mm of t.matchAll(new RegExp(`<${tag}\\b[^>]*\\b${attr}=["'](?:https?:)?//([^"'/]+)[^>]*>`, 'gi'))) {
      if (tag === 'link' && !/rel=["'](?:stylesheet|preload|modulepreload|icon|apple-touch-icon)/i.test(mm[0])) continue;
      if (!ALLOWED[tag].includes(mm[1])) { ext++; E(/googleapis|gstatic/.test(mm[1]) ? 'R-022' : 'R-050', `${rel}: <${tag}> externo a ${mm[1]}`); }
    }
  }
  if (rel.startsWith('/404')) continue;
  if (!/<html[^>]*\blang="es/i.test(t)) { meta++; E('R-062', `${rel}: falta lang="es"`); }
  const h1 = (t.match(/<h1[\s>]/gi) || []).length; if (h1 !== 1) { meta++; E('R-002', `${rel}: ${h1} etiquetas h1 (debe ser 1)`); }
  const ti = (t.match(/<title>([^<]*)<\/title>/i) || [])[1];
  if (!ti) { meta++; E('R-062', `${rel}: sin title`); } else { if (titles.has(ti)) { meta++; E('R-062', `${rel}: title repetido con ${titles.get(ti)}`); } titles.set(ti, rel); }
  if (!/<meta[^>]+name=["']description["'][^>]+content=["'][^"']{30,}/i.test(t)) { meta++; E('R-062', `${rel}: descripción ausente o corta`); }
  if (!/<link[^>]+rel=["']canonical["']/i.test(t)) { meta++; E('R-062', `${rel}: sin canónica`); }
  for (const im of t.matchAll(/<img\b[^>]*>/gi)) if (!/\salt=/.test(im[0])) { meta++; E('R-024', `${rel}: imagen sin alt`); }
}
if (!ph) OK('R-010', 'sin marcadores {{'); if (!forb) OK('R-009', 'sin frases prohibidas'); if (!inl) OK('R-050', 'sin scripts ni estilos en línea'); if (!ext) OK('R-022', 'sin recursos externos no permitidos'); if (!meta) OK('R-062', 'metadatos completos y únicos');
// contacto y marca
const emp = existsSync(join(root, 'content/empresa.json')) ? JSON.parse(readFileSync(join(root, 'content/empresa.json'), 'utf8')) : null;
const home = join(dist, 'index.html'), cont = join(dist, 'contacto/index.html');
if (existsSync(home) && !/brand\/logo/.test(readFileSync(home, 'utf8'))) E('R-021', 'el inicio no usa el logo de brand/'); else if (existsSync(home)) OK('R-021', 'logo presente en el inicio');
if (emp && existsSync(cont)) { const c = readFileSync(cont, 'utf8'); const miss = [emp.correo, String(emp.whatsapp)].filter((v) => v && !c.includes(v)); miss.length ? E('R-008', `contacto sin: ${miss.join(', ')}`) : OK('R-008', 'datos de contacto en /contacto/'); } else W('R-008', 'falta content/empresa.json o /contacto/');
// sitemap y robots
const sm = files.filter((p) => /sitemap.*\.xml$/.test(p));
if (!sm.length) E('R-063', 'no hay sitemap'); else if (sm.some((p) => readFileSync(p, 'utf8').includes('/admin'))) E('R-063', 'el sitemap incluye /admin'); else OK('R-063', 'sitemap sin /admin');
const rb = join(dist, 'robots.txt'); if (!existsSync(rb) || !/Disallow:\s*\/admin/.test(readFileSync(rb, 'utf8'))) E('R-063', 'robots.txt sin Disallow: /admin'); else OK('R-063', 'robots.txt correcto');
// borradores
const pd = join(root, 'content/paginas');
if (existsSync(pd)) for (const f of readdirSync(pd).filter((x) => x.endsWith('.md'))) {
  const t = readFileSync(join(pd, f), 'utf8'); const ruta = (t.match(/^ruta:\s*(\S+)/m) || [])[1]; const estado = (t.match(/^estado:\s*(\S+)/m) || [])[1];
  if (ruta && estado === 'borrador' && existsSync(join(dist, ruta, 'index.html'))) E('R-007', `borrador publicado: ${ruta}`);
}
// colores sueltos
const hexes = []; const sd = join(root, 'site/src');
if (existsSync(sd)) walk(sd, (p) => { if (/\.(css|astro|ts|js)$/.test(p) && !p.endsWith('tokens.css')) { const m = readFileSync(p, 'utf8').match(/#[0-9a-fA-F]{6}\b/g); if (m) hexes.push(`${relative(root, p)} (${m.length})`); } });
hexes.length ? W('R-020', `colores fuera de tokens.css: ${hexes.slice(0, 8).join('; ')}`) : OK('R-020', 'sin colores sueltos');
// fuentes y peso
if (!files.some((p) => p.endsWith('.woff2'))) W('R-022', 'no hay fuentes .woff2 alojadas'); else OK('R-022', 'fuentes locales presentes');
let js = 0; for (const p of files.filter((p) => p.endsWith('.js'))) js += gzipSync(readFileSync(p)).length;
js > 150 * 1024 ? E('R-065', `JS total ${(js / 1024).toFixed(0)} KB gzip (máx. 150)`) : OK('R-065', `JS total ${(js / 1024).toFixed(0)} KB gzip`);
// evidencia de QA
const shots = join(root, 'QA/shots'); const sh = existsSync(shots) ? readdirSync(shots).join(' ') : '';
const miss = ['390', '768', '1440', '1920', '3840'].filter((w) => !sh.includes(w)); miss.length ? W('R-029', `faltan capturas de ${miss.join(', ')} px`) : OK('R-029', 'capturas completas');
existsSync(join(root, 'QA/slopscan.txt')) ? OK('R-028', 'slopscan.txt presente') : W('R-028', 'falta QA/slopscan.txt');
finish();
