# Contrato de estilo

## Marca (medida del logo entregado)
Naranja `#FF6600` · oklch(0.696 0.204 43). Negro `#000000`. Leyenda “Asset Management Solutions” en sans condensada, parecida a Roboto Condensed. El logo se escribe “KPi”; en texto corrido va siempre “KPI”.

## Tokens
```css
/* site/src/styles/tokens.css: único lugar con colores */
:root{
  --brand-orange:#FF6600;           /* oklch(0.696 0.204 43) */
  --brand-black:#000000;
  --black:#0A0A0A;                  /* fondo oscuro, oklch(0.145 0 90) */
  --graphite:#1F1F1F;               /* oklch(0.239 0 90) */
  --gray:#5C5C5C;                   /* texto secundario, 6.7:1 sobre blanco */
  --line:#E7E5E1;                   /* oklch(0.922 0.006 85) */
  --paper:#F5F4F2;                  /* oklch(0.967 0.003 85) */
  --bg:#FFFFFF;
  --text:#1A1A1A;
  --accent:var(--brand-orange);
  --accent-ink:#B24700;             /* naranja para texto sobre claro, 5.5:1 */
  --font-head:"Roboto Condensed","Arial Narrow",sans-serif;
  --font-sans:"Roboto",system-ui,sans-serif;
  --font-mono:"Roboto Mono",ui-monospace,monospace;
  --step-0:clamp(1rem,0.9rem + 0.3vw,1.375rem);
  --step-1:clamp(1.25rem,1.1rem + 0.6vw,1.875rem);
  --step-2:clamp(1.6rem,1.3rem + 1.2vw,2.75rem);
  --step-3:clamp(2rem,1.4rem + 2.6vw,4.25rem);
  --space-1:8px; --space-2:16px; --space-3:24px; --space-4:40px; --space-5:64px; --space-6:96px;
  --radius:6px;
  --fast:200ms; --slow:600ms; --ease:cubic-bezier(.2,.7,.2,1);
}
```

## Contraste (medido)
| Combinación | Razón | Uso |
|---|---|---|
| Naranja sobre negro | 7.15 | permitido, texto y detalles |
| Negro sobre naranja | 7.15 | texto de botones |
| Naranja `#FF6600` sobre blanco | 2.94 | **prohibido para texto**; solo formas grandes |
| `--accent-ink` sobre blanco | 5.5 | texto naranja sobre claro |
| `--gray` sobre blanco | 6.7 | texto secundario |
| `--paper` sobre `--black` | 18 | texto sobre oscuro |

## Tipografía
| Uso | Fuente | Peso |
|---|---|---|
| Títulos, menú, botones, leyendas | Roboto Condensed | 700 y 400 |
| Texto corrido | Roboto | 400, 500, 700 |
| Cifras, diámetros, fuentes | Roboto Mono | 400 |

Paquetes `@fontsource/roboto-condensed`, `@fontsource/roboto` y `@fontsource/roboto-mono`, importados localmente. Títulos en mayúscula inicial, sin todo en mayúsculas.

## Estilo de presentación
Secciones alternadas: oscuras (`--black`, texto `--paper`, acento naranja) para cabecera, hero y cierre; claras para lectura. Bloques rectos con esquinas de 6 px, como las del logo. Un motivo recurrente: la forma de la K (chevrón) como flecha de avance en esquemas y separadores, sin deformarla. Fotos o esquemas con pie que dice la fuente.

## Logo
Archivos en `site/public/brand/` (PNG; pedir el vector al equipo que hizo el manual):
- `logo-color.png`: completo, sobre claro. `logo-on-dark.png`: completo, sobre negro.
- `logo-kpi.png` y `logo-kpi-on-dark.png`: sin leyenda, para cabeceras pequeñas.
- `icon-k.png`: la K. `favicon-32.png`, `favicon-512.png`, `apple-touch-icon.png`.

Reglas: no recolorear, girar, deformar ni añadir sombras. Zona libre alrededor: la altura de la letra “A” de la leyenda. Tamaño mínimo: completo 160 px de ancho; sin leyenda 80 px; solo K 24 px. Cabecera oscura: `logo-kpi-on-dark.png` a 40–48 px de alto; cabecera clara: `logo-kpi.png`. Pie: logo completo. Nunca naranja sobre blanco como texto.

## Pantallas
| Ancho | Disposición |
|---|---|
| hasta 639 px | 1 columna, menú desplegable, botones de 44 px |
| 640–1023 | 2 columnas |
| 1024–1919 | 3 columnas, contenedor 1200 px |
| 1920 o más (TV) | contenedor hasta 1600 px, texto 20–24 px, márgenes 5 % |

Sin dependencia del cursor; foco muy visible (toque, teclado, control remoto). Imágenes AVIF/WebP con `srcset` hasta 3840 px.

## Movimiento
CSS, `IntersectionObserver`, Web Animations API y SVG; solo `transform`, `opacity` y trazo. Hero con ducto; pasos en secuencia; módulos que encajan; antes/después controlado; traza de sensores rotulada “Esquema ilustrativo”. Con `prefers-reduced-motion`, estado final. Legible sin JavaScript. Movimiento de más de 5 s con pausa.

## Componentes
Header, Footer, Hero, ProblemCard, ModulePicker, TechCard, StepList, CaseCard, StatWithSource, LeadForm, ChatWidget, WhatsAppButton, ConsentBanner, FAQ, Tabs, VideoEmbed.

## Accesibilidad
WCAG 2.2 AA, `label` en todos los campos, foco visible.
