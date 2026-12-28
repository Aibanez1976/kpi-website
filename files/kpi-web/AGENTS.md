# KPI Asset Management Solutions — sitio web

Sitio comercial y de captación para ingeniería (ductos e integridad de activos). Español de Colombia.

## Ciclo de trabajo (siempre)
1. `node QA/progress.mjs`: qué está hecho y qué falta.
2. Tomar la siguiente tarea de `docs/TAREAS.md` (sus requisitos están en `docs/REQUISITOS.md`).
3. Construir. Revisar `docs/CALIDAD.md`.
4. `npm run build`, pruebas y `node QA/verify.mjs`; antes de entregar, `node QA/browser.mjs`.
5. Actualizar `docs/ESTADO.md` con evidencia y hacer commit (`T07: …`).
6. Al terminar la sesión, `node QA/progress.mjs > QA/avance.txt`.

## Orden de lectura
`design/PRODUCT.md` → `design/COMMIT-SHEET.md` y `design/DESIGN.md` (antes de cualquier interfaz) → `docs/CONTENIDO.md`, `docs/RECORRIDO.md`, `docs/TECNICA.md` → `docs/DESPLIEGUE.md` al final.

## Reglas
- Texto que empieza con **En revisión:** se publica tal cual, con esa etiqueta en negrilla. No se corrige por cuenta propia; su lista está en `docs/PENDIENTES.md`.
- No inventar cifras, clientes, casos, certificaciones ni servicios. Falta un dato: dejar `{{MARCADOR}}` y anotarlo en `docs/PENDIENTES.md`.
- Casos de una representada: rotulados con su nombre, nunca como experiencia de KPI. Sin exclusividad. ILI no es servicio. Lo `visible:false` no se publica.
- Marca: logo solo de `site/public/brand/`; colores y fuentes de `design/DESIGN.md`. No redibujar el logo.
- Stack fijo. Dependencia nueva: justificar en `DECISIONS.md` y pedir aprobación.
- Sin secretos en el repositorio; sin scripts, estilos ni fuentes externos (CSP).
- Un commit por tarea. `hecho` solo con evidencia.
- VPS: auditoría primero y esperar aprobación; nunca detener ni modificar servicios existentes; nunca `docker compose down -v` ni `docker system prune`.

## Carpetas
`site/` Astro (entrega en `site/dist/`) · `api/` · `db/migrations/` · `content/` · `deploy/` · `design/` · `docs/` · `QA/`

## Skills
`auteur` (dirección de arte, `slopscan.mjs`, capturas; columna vertebral) · `impeccable` (control final) · `frontend-design` (criterio) · `sketch` (2 bocetos del inicio). No cargar `cinematic-scroll`, `scrollcraft`, `web-artifacts-builder` ni `theme-factory`. No usar taste-skill, ui-ux-pro-max, hallmark ni jakub-skills (no instaladas).
