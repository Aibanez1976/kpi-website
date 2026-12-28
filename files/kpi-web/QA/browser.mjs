// Uso: BASE=http://127.0.0.1:8085 node QA/browser.mjs
// Requiere: npm i -D playwright @axe-core/playwright && npx playwright install chromium
// Toma capturas, detecta desborde horizontal, errores de consola, violaciones de CSP y problemas de accesibilidad.
import { chromium } from 'playwright';
import { mkdirSync, writeFileSync } from 'node:fs';
const root = new URL('..', import.meta.url).pathname;
const BASE = process.env.BASE || 'http://127.0.0.1:8085';
const SIZES = [[390, 844], [768, 1024], [1440, 900], [1920, 1080], [3840, 2160]];
let axeBuilder = null; try { axeBuilder = (await import('@axe-core/playwright')).default; } catch {}
const sm = await (await fetch(`${BASE}/sitemap-0.xml`)).text();
const paths = [...sm.matchAll(/<loc>https?:\/\/[^/]+(\/[^<]*)<\/loc>/g)].map((m) => m[1]);
mkdirSync(root + 'QA/shots', { recursive: true });
const out = []; let bad = 0; const F = (m) => { bad++; out.push('FALLA ' + m); };
const browser = await chromium.launch();
for (const [w, h] of SIZES) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, reducedMotion: 'reduce' });
  const page = await ctx.newPage(); const logs = [];
  page.on('console', (m) => { if (['error', 'warning'].includes(m.type())) logs.push(m.text()); });
  page.on('pageerror', (e) => logs.push(String(e)));
  for (const p of paths) {
    await page.goto(BASE + p, { waitUntil: 'networkidle' });
    const over = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
    if (over) F(`${w}px ${p}: desborde horizontal [R-023]`);
    if (['/', '/contacto/', '/soluciones/polvo-negro/'].includes(p)) await page.screenshot({ path: `${root}QA/shots/${w}${p.replace(/\//g, '_') || '_'}.png`, fullPage: true });
    if (axeBuilder && w === 1440) { const r = await new axeBuilder({ page }).analyze(); for (const v of r.violations.filter((x) => ['serious', 'critical'].includes(x.impact))) F(`${p}: axe ${v.id} (${v.impact}) [R-027]`); }
  }
  for (const l of [...new Set(logs)]) F(`${w}px consola/CSP: ${l} [R-050]`);
  await ctx.close();
}
await browser.close();
out.push(`\nRESUMEN: ${bad} fallas en ${paths.length} páginas`);
writeFileSync(root + 'QA/browser.txt', out.join('\n') + '\n'); console.log(out.join('\n')); process.exit(bad ? 1 : 0);
