# Decisiones — KPI Website

Registro de decisiones del proyecto (fuente complementaria a `files/KPI-web_documentos_v6.md`).

## 2026-12-28 — Idiomas (decisión AI.banez)

- Los textos del sitio web serán en **español e inglés**.
- **Fase 1 (actual):** solo español.
- **Fase 2 (v2):** se agrega la opción de inglés para dar mayor alcance a la página.
- La versión inglesa NO es prioridad en esta corrida.

## 2026-12-28 — Concepto y estructura

- Concepto elegido como base: **"Arma su solución"** (sketch 002).
- Cada tab del menú tiene **página completa propia**: Soluciones, Tecnologías,
  Capacidades, Experiencia, Nosotros, Recursos, Contacto.
- La cuarta tecnología (**Integrity Products, Canadá**) **se incluye**, no se oculta
  (revoca el `visible:false` del doc v6).

## 2026-12-28 — Anotaciones de sketch

- Convención: texto marcado en **rojo con tachado** en el sketch = explicación interna,
  **no sale en el sitio definitivo** (ej.: "Partimos del problema del cliente, no de las marcas").
- Narrativa de posicionamiento sí va al sitio: las tecnologías representadas aportan más
  valor cuando las soluciones convencionales no son suficientes (retos operacionales,
  de integridad y de riesgo).

## 2026-12-28 — Despliegue

- Repo GitHub **privado**: `Aibanez1976/kpi-website` (cuenta aibanez.tc@gmail.com).
- Sitio estático compatible con Hostinger y GitHub Pages (fuentes autohospedadas,
  logos embebidos, animaciones con respaldo `prefers-reduced-motion`).
## 2026-12-29 — Rediseño v2 del sitio

- Hero claro (fondo paper) en todas las páginas; banda negra solo en secciones puntuales
  ("Arme su solución", CTA final, footer).
- Micro-interacciones al pasar el mouse: tarjetas, botones, chips, módulos, videos, pasos.
- Imágenes y videos oficiales de los fabricantes (thumbs de YouTube oficiales,
  infografía del módulo DeepSense, escenas de Sentris).
- Sentris DeepSense: aplicaciones del servicio (7), cómo funciona, ventajas, especificaciones,
  frase "Convierte lo invisible en información clara" (turns the unseen into clear insights).
- Pipeline Innovations: especificaciones de la ficha técnica Pathfinder (PDF oficial) y enlace
  de descarga; versión High Bypass.
- Casos: título "Casos de estudio", sin rótulos por fabricante; se añaden 3 casos de Sentris.
  Textos fieles a lo publicado por los fabricantes.
- Recursos: galería de videos oficiales con carga al hacer clic.

## 2026-12-29 — Casos de estudio ampliados (problema -> solucion -> resultado)

- Se abrieron las paginas de detalle de casos de cada fabricante (no solo los titulos): 4 casos de Pipeline Innovations (case-studies), 3 de Integrity Products (case_studies) y 3 de Sentris DeepSense, via reader r.jina.ai; los 7 casos de RPC-Tec provienen del documento v6 (no hay detalle publico adicional).
- Cada caso en experiencia/ va en 3 columnas: El problema / Lo que se hizo / Resultado, con enlace "Ver el caso publicado" cuando existe.
- La pagina separa los casos por empresa con anclas (#rpc-tec, #sentris, #pipeline, #integrity).
- Home: 3 casos destacados (RPC-Tec, Sentris, Pipeline Innovations) en una columna.
- Fichas tecnicas anadidas: RPC-Tec (2" a 96", materiales, fabricacion) e Integrity Drain Plug (PPS, 250 C, 152,4 mm x 17 mm, 0,75 mm; API 583, NORSOK M-001).
