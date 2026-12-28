# KPI Website — Documentos para construir el sitio (v6.0, diciembre 2026)

**Cómo usarlo:** cada bloque empieza con `▶ ARCHIVO: ruta`. Cópielo, hasta el próximo marcador, en esa ruta dentro de `/Users/Aibanez/Ai-labs/kpi-web/`. Los `.mjs` van tal cual. El zip trae todo separado, más las imágenes del logo en `site/public/brand/`.

**Instrucción de arranque para Hermes (copiar y pegar):**

```
Trabaja solo dentro de la carpeta kpi-web. Lee AGENTS.md y sigue su ciclo de trabajo: ejecuta node QA/progress.mjs, toma la siguiente tarea de docs/TAREAS.md, construye, verifica con node QA/verify.mjs y actualiza docs/ESTADO.md con evidencia. No inventes datos ni publiques textos sin revisar. No toques el VPS sin entregar la auditoría de docs/DESPLIEGUE.md y recibir aprobación.
```


# ▶ ARCHIVO: AGENTS.md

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

# ▶ ARCHIVO: design/PRODUCT.md

# Brief

**Empresa:** KPI Asset Management Solutions SAS, NIT 901845571-9, Bucaramanga. Dirige: Camilo Torres (gerente).

**Oferta:** tecnología de representadas, con atención local, organizada como módulos combinables: verificación del paso interno (Pipeline Innovations, Pathfinder), limpieza configurada a la línea (RPC-Tec), verificación con datos (Sentris DeepSense) y verificación de la limpieza con datos (Sentris DeepSense).

**Promesa:** “Gestión integral y digital de la integridad de activos e infraestructura industrial” (Asset Integrity & Operational Intelligence). No se venden productos aislados: la solución cubre el ciclo de vida operativo de tuberías e instalaciones, desde el paso interno previo (Pipeline Innovations) y la limpieza configurada (RPC-Tec) hasta la verificación de la limpieza con datos (Sentris DeepSense).

**Audiencia:** ingenieros de integridad, operación, mantenimiento y compras en petróleo, gas y energía. Colombia primero; luego Venezuela y la región andina.

**Cómo comunicar (decisión de la gerencia):**
- Partir del problema del cliente (polvo negro, atascos, datos de inspección incompletos), no de las marcas.
- Oferta modular: el cliente arma su solución como piezas.
- Foco en líneas retadoras que un raspador estándar no resuelve; no en licitaciones por precio.
- Valor central: asegurar el grado de limpieza y su efecto en operación, regímenes de flujo y confiabilidad de la inspección.

**Foco comercial:** solo las representaciones vigentes (RPC-Tec, Sentris DeepSense y Pipeline Innovations). Integrity Products queda oculta hasta nueva decisión.

**CTA:** Solicitar diagnóstico técnico; chat guiado, WhatsApp, correo.

**Marca:** logo KPi en naranja #FF6600 y negro; tipografía tipo Roboto Condensed. Manual de identidad existente (equipo de Bucaramanga). Ver `design/DESIGN.md`.

**Contacto:** comercialkpi@kpi-amsolutions.com · +57 323 490 4388 (también WhatsApp) · Carrera 21 # 24-59, Bucaramanga · kpi-amsolutions.com

# ▶ ARCHIVO: design/COMMIT-SHEET.md

# Siete decisiones de arte

Propuesta. Si la plantilla de `auteur` usa otros encabezados, trasladar estas decisiones sin cambiar el sentido.

1. **Concepto:** “la línea vista por dentro”. El corte de un ducto une las páginas: diagnosticar, limpiar, verificar, proteger, seguir.
2. **Tipografía:** Roboto Condensed para títulos y leyendas (como la leyenda del logo), Roboto para texto y Roboto Mono para cifras, diámetros y fuentes; alojadas localmente. Confirmar con el manual de marca.
3. **Color:** los del logo: naranja #FF6600 y negro. Negro en cabeceras y secciones de impacto, blanco cálido para lectura, naranja solo para acción y para la herramienta en los esquemas. Sin degradados decorativos.
4. **Composición:** rejilla de 12 columnas, bloques asimétricos texto/esquema, fichas y tablas técnicas visibles. El selector “Arme su solución” usa piezas que encajan (la idea de piezas de Lego de la gerencia).
5. **Imagen:** fotografía y video autorizados de las representadas; esquemas SVG propios. Nunca imágenes generadas que parezcan proyectos reales.
6. **Movimiento:** explica una acción física (avanzar, limpiar, medir, encajar un módulo). Nada ornamental.
7. **Pieza memorable:** en el inicio, la herramienta recorre el ducto, deja la pared limpia y se iluminan los pasos; al final, los módulos se ensamblan.

**Evitar:** “líderes”, “los mejores”, “garantizado”, contadores sin fuente, vidrio esmerilado, iconos genéricos, carruseles automáticos, naranja como color de texto sobre fondo claro.

# ▶ ARCHIVO: design/DESIGN.md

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

# ▶ ARCHIVO: design/REFERENCES.md

# Referencias (opcional)

No se ha hecho un reconocimiento visual de sitios. Si se hace, anotar por sitio: URL, qué patrón se toma y por qué. Buscar: ficha técnica clara, navegación por problema, casos con condición y resultado. No copiar textos, imágenes ni identidad.

# ▶ ARCHIVO: docs/CONTENIDO.md

# Mapa y copy

Menú: Soluciones · Tecnologías · Capacidades · Experiencia · Nosotros · Recursos · Contacto · **Solicitar diagnóstico**. Noticias, HSEQ y Trabaje con nosotros van en el pie.

## Inicio `/`
1. Antetítulo “KPI Asset Management Solutions · Colombia”. H1 “Gestión integral y digital de la integridad de activos e infraestructura industrial”. Sobre el H1: “Asset Integrity & Operational Intelligence”. Texto: **En revisión:** “Soluciones especializadas para verificar, limpiar y monitorear ductos y para proteger activos contra la corrosión bajo aislamiento, con tecnología internacional y atención local.” Botones “Solicitar diagnóstico técnico” y “Ver soluciones”.
2. “Representamos tecnología de Suiza, Italia y Reino Unido.” Tres firmas.
3. “¿Qué problema necesita resolver?” Cinco tarjetas (tabla siguiente).
3b. “Arme su solución”: piezas modulares (sección Módulos). El visitante marca las que le interesan y el formulario las recibe.
4. **En revisión:** “Cómo trabajamos”: Diagnosticar, Limpiar, Verificar, Proteger, Dar seguimiento.
5. Tres tecnologías: país, una frase, enlace.
6. “Experiencia de nuestras representadas”: tres casos rotulados.
7. “Cuéntenos la condición de su activo.” Botón. (Añadir plazo solo cuando KPI lo defina.)

## Soluciones `/soluciones/<slug>/`
Bloques: H1, problema, riesgos, cómo lo abordamos, tecnología, datos que necesitamos, preguntas frecuentes, formulario con `interest` preseleccionado.
Cómo lo abordamos. **En revisión:** 1) recibimos datos; 2) definimos objetivo y criterio de aceptación; 3) proponemos tecnología con el fabricante; 4) planificamos la intervención; 5) documentamos resultados. En CUI el paso 4 es selección y suministro.

| slug · interest | H1 | Tarjeta | Problema | Datos |
|---|---|---|---|---|
| geometria-ducto · geometria | Verificación del paso interno antes de limpiar o inspeccionar | No sé si una herramienta puede pasar por mi línea | Si no se conoce la geometría interna, pasar una herramienta rígida puede terminar en un atascamiento. | Diámetro, espesor, longitud, curvas, historial, daños, fluido impulsor |
| polvo-negro · polvo_negro | Remoción de polvo negro en gasoductos | Polvo negro en gasoductos | El polvo negro satura filtros, afecta el desempeño y compromete una inspección en línea. Puede ser pirofórico y magnético: obstruye filtros, obliga a paradas y exige manejo seguro de los residuos. | Diámetro, longitud, curvas, presión, caudal, pasadas |
| parafina-incrustaciones-arena · depositos | Remoción de parafina, incrustaciones y arena | Parafina, incrustaciones o arena | Los depósitos reducen el área de flujo y un raspador convencional puede no retirarlos. | Fluido, depósito, diámetro, temperatura, recibo |
| preparacion-ili · ili | Alistamiento de ductos para inspección en línea | Mi línea debe estar lista para ILI | Una línea mal preparada puede producir datos incompletos, sensores dañados y campañas repetidas. | Fecha prevista, limpiezas, geometría, incidentes |
| monitoreo-limpieza · monitoreo | Verificación de la limpieza con datos | No sé si la limpieza funciona | El volumen recuperado no basta para saber si una línea está limpia. | Frecuencia, tipo de pig, tratamiento, objetivo |
| corrosion-bajo-aislamiento · cui (visible: false, no es foco comercial) | Mitigación de corrosión bajo aislamiento | Riesgo de corrosión bajo aislamiento | La humedad atrapada bajo el aislamiento corroe sin verse. | Activo, temperatura, aislamiento, ambiente |

## Tecnologías `/tecnologias/<slug>/`
- **rpc-tec** (Suiza): tecnología Reinhart desde 1952; costa afuera desde 1996; herramientas a medida de 2″ a 96″ en acero, concreto, HDPE y otros; polvo negro, parafina, incrustaciones, arena.
- **deepsense** (Sentris, Italia; empresa conjunta de Eniverse y DG Impianti): sensores sobre el pig: presión, temperatura, rotación, aceleración, ΔP; 200 Hz; ATEX Zona 2; 60 °C, 130 bar. Según Sentris, hasta 46 % menos pasadas y 66 % menos frecuencia de raspado. No reemplaza ILI. No anunciar productos en desarrollo.
- **integrity-products** (Canadá; visible: false, no es foco comercial): puertos de inspección; mitigación de CUI (tapones de drenaje, separadores, envolturas); sellos y juntas; sistemas de aislamiento; accesorios. Premios de innovación AMPP 2023 y 2025.
- **pipeline-innovations** (Reino Unido): Pathfinder, pig de espuma que mide el diámetro interno con bajo riesgo de atascarse. Para líneas nunca raspadas, posibles daños externos, depósitos desconocidos o riesgo de atasco. Orienta qué pigs usar. No reemplaza ILI; precisión de localización a confirmar. Video `hnOdY3WFYUw` (`autorizado: true`, carga al hacer clic), también en geometria-ducto.

No publicar contactos de los fabricantes.

## Módulos (selector “Arme su solución”)
Cada módulo es un archivo en `content/modulos/` con `visible`. Los marcados “validar” quedan en `false` hasta tener ficha o carta escrita del fabricante.

| Módulo | Firma | Estado |
|---|---|---|
| Verificación del paso interno | Pipeline Innovations | publicar |
| Ubicación de distorsiones de diámetro, soldaduras y cambios de rugosidad | Pipeline Innovations | validar |
| Seguimiento del movimiento de la tubería y de deformaciones tras eventos geotécnicos (módulo inercial) | Pipeline Innovations | validar |
| Limpieza configurada a la línea (raspado y cepillado según su paso interno) | RPC-Tec | publicar |
| Dureza de la herramienta ajustada para optimizar la rugosidad en gasoductos | RPC-Tec | validar |
| Retiro de agua acumulada en líneas | RPC-Tec | validar |
| Herramienta de limpieza con sensor integrado | RPC-Tec + Sentris | validar |
| Verificación de la limpieza con datos | Sentris | publicar |
| Protección contra corrosión bajo aislamiento | Integrity Products | ocultar (visible: false) |

**Hilo de venta** (de la reunión con la gerencia): se mide el paso interno de la línea, con ese resultado se configura la herramienta de limpieza y se verifica con datos que la línea quedó limpia, lo que mejora la operación y la calidad de la inspección. Esta secuencia une Pipeline Innovations, RPC-Tec y Sentris, y debe validarse con los fabricantes antes de presentarla como oferta conjunta.

**Líneas retadoras:** “Para líneas que un raspador estándar no resuelve: herramientas configuradas a cada condición.” No se compite por precio ni se habla de licitaciones.

**No publicar (viene de la reunión):** nombres de operadores o proyectos mencionados, porcentajes de propiedad de empresas, costos de campañas ajenas, competidores por nombre, planes de ILI o líneas no raspables, y cualquier cifra o capacidad sin ficha del fabricante.

## Experiencia `/experiencia/` — rotular “Caso de RPC-Tec”
| Activo | Lugar, año | Reto | Resultado informado |
|---|---|---|---|
| 3 gasoductos 10″ × 25 km | Francia, 2024–2026 | Polvo negro, curvas 1.5D, previo a ILI | 4 pasadas por línea; problema resuelto |
| Gasoducto 14″ × 50 km | Francia, 2025 | Polvo negro, previo a ILI | 1 pasada |
| Gasoducto 6″ × 9 km | Francia, 2021 | Polvo negro en filtros en invierno | 5 pasadas |
| Gasoducto 24″ × 120 km | Francia, 2026 | Polvo negro y aceite de compresor, previo a ILI | 4 pasadas |
| Gasoducto de exportación 18″ | Mar del Norte, 2024 | Polvo negro antes de retiro | 2 pasadas |
| Gasoducto 16″ × 70 km | Canadá, 2016 | Polvo negro en filtros | 5 pasadas |
| Ensayo de arena 16″ | Operador australiano, 2024 | Arrastre de arena (8 t en 13 tes) | Arena transportada |

Operadores sin nombre salvo que el fabricante lo publique abiertamente. No usar el caso de crudo con parafina ni sus cifras (marcado como propietario) sin autorización escrita de RPC-Tec.

## Nosotros
**Quiénes somos:** **En revisión:** “KPI Asset Management Solutions SAS conecta a los operadores de la región con tecnología especializada para la integridad de sus activos. Definimos con usted el problema, seleccionamos la solución con el fabricante y acompañamos su aplicación.”

**Pestaña Misión:** “Contribuir a extender la vida útil de los activos de nuestros clientes, reducir sus riesgos y aumentar su confiabilidad, con soluciones especializadas, tecnología de las empresas internacionales que representamos y acompañamiento técnico cercano y riguroso.”

**Pestaña Visión:** “En 2030, ser una empresa reconocida por sus clientes de Colombia y Venezuela por la excelencia en el servicio y en las soluciones para la integridad de sus activos.”

**Valores:** **En revisión:** rigor técnico, transparencia, seguridad y cumplimiento.

**Capacidades:** matriz problema × tecnología × qué hace KPI × respaldo. Qué hace KPI **En revisión:** diagnóstico y selección, suministro, acompañamiento en campo, alistamiento de herramientas autorizado, apoyo en obras. No usar experiencia de terceros como propia.

**Estilo de comunicación:** hablar del problema y del resultado para el cliente (menos paradas, datos completos, línea operando), con tono técnico.

**Borradores** (`estado: borrador`, fuera de producción): valores, equipo, capacidades, HSEQ, recursos, noticias, trabaje con nosotros.

## Formulario
`full_name`* (3–120), `email`*, `modulos` (varias del selector), `company`* (2–160), `job_title`, `phone`, `country` (CO, EC, PE, BO, VE, OTRO), `interest` (polvo_negro, depositos, ili, monitoreo, cui, geometria, otro), `timeframe` (inmediato, 3_meses, 6_12_meses, explorando), `message`* (10–3000), `consent_data`* y `consent_marketing` sin marcar, `website` (honeypot vacío).
Éxito: “Recibimos su solicitud. Referencia {ref}. Le contactaremos.” Error: conservar lo escrito y mostrar el correo.

## Chat guiado (sin IA)
Se presenta como asistente automático. Pide: problema, país, condición, plazo, nombre/empresa/correo, autorización. Nada personal se envía antes de la autorización. Cierra con referencia y opción de WhatsApp.

## Recorrido del visitante
Las cinco etapas del punto 4 del inicio siguen el orden de `docs/RECORRIDO.md`. Lo marcado **En revisión:** se publica tal cual, con esa etiqueta, y figura en `docs/PENDIENTES.md`.

# ▶ ARCHIVO: docs/RECORRIDO.md

# Recorrido del visitante y del equipo

El sitio es el inicio de la conversación comercial. Cada etapa tiene una página o un punto de entrada visible, y cada acción deja un registro.

## Visitante
| # | Etapa | Lo que ve | Punto de entrada | Lo que se registra (solo con aceptación del aviso) |
|---|---|---|---|---|
| 1 | Reconoce su problema | Cinco problemas en sus palabras | Tarjetas del inicio | Páginas vistas, eventos `cta_click` |
| 2 | Entiende la solución | Página por problema: riesgo, abordaje, datos necesarios | `/soluciones/<slug>/` | Página vista |
| 3 | Verifica el respaldo | Fabricante con país y enlace oficial; casos rotulados; límites de cada tecnología | `/tecnologias/`, `/experiencia/` | Página vista |
| 4 | Arma su solución | Selector de módulos: marca los que le interesan | “Arme su solución” | Módulos marcados (`modules[]`) |
| 5 | Solicita diagnóstico | Formulario, chat guiado, WhatsApp o correo | `/contacto/`, botón del encabezado | Oportunidad (`source` = form o chat) |

## Equipo de KPI
| # | Etapa | Qué pasa | Dónde | Plazo |
|---|---|---|---|---|
| 5b | Registro | Se crea la oportunidad, la referencia `KPI-000000`, el aviso al equipo, el acuse al cliente y la puntuación | Panel `/admin` | Automático |
| 6 | Diagnóstico | Llamada o visita; datos de la línea | Panel, etapa `contactado` → `calificado` | `{{PLAZO_RESPUESTA}}` |
| 7 | Propuesta | Alcance, fabricante y plazo; etapa `propuesta` | Panel | Pendiente de KPI |
| 8 | Ejecución y seguimiento | Campaña con el fabricante; informe de resultados; próxima campaña | Panel, notas | Pendiente de KPI |

Los correos y WhatsApp directos se cargan a mano con “Nuevo contacto” en la versión 1.

## Reglas
- Ninguna etapa del visitante depende de JavaScript para entender el contenido.
- Un contacto que escribe por dos vías queda en una sola ficha (correo único).
- Lo que el visitante no autorizó no se registra.

# ▶ ARCHIVO: docs/TECNICA.md

# Arquitectura

`Internet → proxy TLS → web (nginx, site/dist) → /api y /admin → api → PostgreSQL` y SMTP externo.

Astro (estable vigente) + `@astrojs/sitemap`; Node 24 LTS + Fastify, `zod`, `pg`, `argon2`, `nodemailer`, `@fastify/{rate-limit,cookie,formbody,view}`, `eta` con autoescape; PostgreSQL 17; `vitest`, Playwright con `@axe-core/playwright`, fuentes `@fontsource/roboto-condensed`, `@fontsource/roboto` y `@fontsource/roboto-mono`. Los scripts de `QA/` requieren Node 20 o más. `package.json` raíz: `"workspaces":["site","api"]`. Fijar versiones en el lockfile.

Cada solución, tecnología y módulo en `content/` lleva `visible: true|false`; solo `true` entra al menú, mapa del sitio y build. Datos de empresa en `content/empresa.json` (correo, teléfono, `whatsapp: "573234904388"`, sede).

## Base de datos `db/migrations/001_init.sql`
```sql
CREATE TABLE contacts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  email text NOT NULL, full_name text NOT NULL, company text NOT NULL,
  job_title text, phone text, country text NOT NULL DEFAULT 'CO',
  created_at timestamptz NOT NULL DEFAULT now(), updated_at timestamptz NOT NULL DEFAULT now());
CREATE UNIQUE INDEX contacts_email_uq ON contacts (lower(email));
CREATE TABLE opportunities (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  ref_num bigint GENERATED ALWAYS AS IDENTITY UNIQUE,
  contact_id uuid NOT NULL REFERENCES contacts ON DELETE CASCADE,
  interest text NOT NULL CHECK (interest IN ('polvo_negro','depositos','ili','monitoreo','cui','geometria','otro')),
  timeframe text CHECK (timeframe IN ('inmediato','3_meses','6_12_meses','explorando')),
  source text NOT NULL CHECK (source IN ('form','chat','manual')),
  stage text NOT NULL DEFAULT 'nuevo' CHECK (stage IN ('nuevo','contactado','calificado','propuesta','ganado','perdido','descartado')),
  score int NOT NULL DEFAULT 0, modules text[] NOT NULL DEFAULT '{}', message text NOT NULL, landing_path text, utm jsonb NOT NULL DEFAULT '{}',
  created_at timestamptz NOT NULL DEFAULT now(), updated_at timestamptz NOT NULL DEFAULT now());
CREATE TABLE interactions (id bigserial PRIMARY KEY,
  opportunity_id uuid NOT NULL REFERENCES opportunities ON DELETE CASCADE,
  kind text NOT NULL, body text NOT NULL, created_at timestamptz NOT NULL DEFAULT now());
CREATE TABLE consents (id bigserial PRIMARY KEY,
  contact_id uuid NOT NULL REFERENCES contacts ON DELETE CASCADE,
  data boolean NOT NULL, marketing boolean NOT NULL, policy_version text NOT NULL,
  ip inet, user_agent text, created_at timestamptz NOT NULL DEFAULT now());
CREATE TABLE events (id bigserial PRIMARY KEY, anon_id uuid NOT NULL,
  contact_id uuid REFERENCES contacts ON DELETE CASCADE,
  name text NOT NULL, path text NOT NULL, created_at timestamptz NOT NULL DEFAULT now());
CREATE INDEX events_anon_idx ON events (anon_id);
CREATE TABLE outbox (id bigserial PRIMARY KEY, kind text NOT NULL, payload jsonb NOT NULL,
  attempts int NOT NULL DEFAULT 0, next_try_at timestamptz NOT NULL DEFAULT now(),
  done_at timestamptz, last_error text);
CREATE TABLE users (id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  email text UNIQUE NOT NULL, password_hash text NOT NULL);
CREATE TABLE sessions (token_hash text PRIMARY KEY,
  user_id uuid NOT NULL REFERENCES users ON DELETE CASCADE, expires_at timestamptz NOT NULL);
```

## API
| Ruta | Contrato |
|---|---|
| `GET /api/health` | 200 `{ok:true}` solo si la base responde |
| `POST /api/leads` | campos del formulario (incluye `modules[]`) + `source`, `anon_id?`, `landing_path`, `utm`, `transcript?` → 201 `{ref:"KPI-000123"}`, 422 `{errors}`, 429 |
| `POST /api/events` | `{anon_id,name,path}` → 204; name: page_view, cta_click, video_play, chat_open |
| `/admin/*` | HTML; sin sesión 302 a `/admin/login` |

Validar en servidor; contacto único por `lower(email)`, sin sobrescribir con vacíos; nueva oportunidad por envío; transacción; consultas parametrizadas; honeypot lleno: 201 sin guardar; 5 envíos por IP cada 10 min. Al enviar, ligar los eventos de `anon_id` al contacto. La API aplica migraciones al arrancar (`schema_migrations`) y procesa `outbox` cada 30 s con espera creciente (aviso al equipo y acuse).

## CRM
Puntaje: inmediato 40, 3 meses 25, 6–12 meses 10; teléfono 10; correo no gratuito 20; interés distinto de otro 15; mensaje >200 caracteres 10; 60 o más, prioritario. Panel: filtros por etapa, interés y país; historial y páginas vistas; etapa; notas; alta manual (correos y WhatsApp directos se cargan a mano); CSV; eliminar contacto. Fase 2: `CrmAdapter{upsertContact,createDeal}` sobre `outbox` (en v1 `NoopAdapter`) para Zoho, HubSpot o Salesforce.

## Seguridad y datos
Cookies HttpOnly, Secure, SameSite=Strict; verificar `Origin`; límite de intentos; argon2; CSV con `'` ante `= + - @`; no registrar cuerpos en logs. Ley 1581 de 2012: autorización expresa con prueba; política con responsable, finalidades, derechos, canal, vigencia y terceros; consultas 10 días hábiles, reclamos 15, con prórrogas de ley. Analítica solo tras aceptar; sin aceptación no hay `anon_id`. La política la redacta un abogado.

## SEO
Título y descripción únicos, canónica, Open Graph, sitemap, robots sin `/admin`, JSON-LD `Organization`. Términos: limpieza de ductos Colombia, polvo negro, pigging, desparafinado, preparación ILI, corrosión bajo aislamiento. Lighthouse móvil ≥90; LCP <2,5 s.

# ▶ ARCHIVO: docs/DESPLIEGUE.md

# VPS Hostinger

## 1. Auditoría (solo lectura, entregar y esperar aprobación)
```bash
cat /etc/os-release; uname -m; nproc; free -h; df -h /
docker version; docker compose version
docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Ports}}'
docker network ls; sudo ss -tlnp; sudo ufw status verbose
systemctl is-active nginx caddy apache2
```
Sugerido: 1 GB RAM y 10 GB libres. Las imágenes se construyen en el VPS (el Mac es ARM y el VPS puede no serlo). Si el VPS aloja agentes o automatizaciones, el sitio va en su propia red y ellos no acceden a su base.

## 2. `compose.yml`
```yaml
name: kpi
services:
  db:
    image: postgres:17-alpine
    restart: unless-stopped
    environment: { POSTGRES_DB: kpi, POSTGRES_USER: kpi, POSTGRES_PASSWORD: "${DB_PASSWORD}" }
    volumes: ["dbdata:/var/lib/postgresql/data"]
    healthcheck: { test: ["CMD-SHELL","pg_isready -U kpi -d kpi"], interval: 10s, retries: 10 }
  api:
    build: { context: ., dockerfile: api/Dockerfile }
    restart: unless-stopped
    env_file: .env
    depends_on: { db: { condition: service_healthy } }
  web:
    build: { context: ., dockerfile: site/Dockerfile, args: { PUBLIC_SITE_URL: "${PUBLIC_SITE_URL}" } }
    restart: unless-stopped
    depends_on: [api]
    ports: ["127.0.0.1:${WEB_PORT:-8085}:80"]
volumes: { dbdata: {} }
```

## 3. Dockerfiles
```dockerfile
# site/Dockerfile
FROM node:24-alpine AS build
WORKDIR /src
COPY package*.json ./
COPY site/package.json site/
COPY api/package.json api/
RUN npm ci
COPY site site
COPY content content
ARG PUBLIC_SITE_URL
ENV PUBLIC_SITE_URL=$PUBLIC_SITE_URL
RUN npm run build -w site
FROM nginx:stable-alpine
COPY deploy/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /src/site/dist /usr/share/nginx/html
```
```dockerfile
# api/Dockerfile
FROM node:24-alpine AS build
WORKDIR /src
COPY package*.json ./
COPY site/package.json site/
COPY api/package.json api/
RUN npm ci
COPY api api
RUN npm run build -w api
FROM node:24-alpine
WORKDIR /app
ENV NODE_ENV=production
COPY package*.json ./
COPY site/package.json site/
COPY api/package.json api/
RUN npm ci --omit=dev -w api
COPY --from=build /src/api/dist api/dist
COPY api/src/views api/views
COPY db/migrations db/migrations
USER node
CMD ["node","api/dist/server.js"]
```

## 4. `deploy/nginx.conf`
```nginx
server {
  listen 80;
  server_tokens off;
  root /usr/share/nginx/html;
  set_real_ip_from 172.16.0.0/12;
  real_ip_header X-Forwarded-For;
  client_max_body_size 64k;
  gzip on;
  gzip_types text/css application/javascript application/json image/svg+xml;
  add_header X-Content-Type-Options nosniff always;
  add_header Referrer-Policy strict-origin-when-cross-origin always;
  add_header Strict-Transport-Security "max-age=31536000" always;
  add_header Content-Security-Policy "default-src 'self'; img-src 'self' data: https://i.ytimg.com; frame-src https://www.youtube-nocookie.com; base-uri 'self'; form-action 'self'; frame-ancestors 'none'" always;
  location ~ ^/(api|admin)(/|$) {
    proxy_pass http://api:3000;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $remote_addr;
    proxy_set_header X-Forwarded-Proto https;
  }
  location /_astro/ { expires 1y; }
  location / { try_files $uri $uri/ =404; }
  error_page 404 /404.html;
}
```
Astro: `build.inlineStylesheets:'never'`, `vite.build.assetsInlineLimit:0`, sin atributos `style`. API en `0.0.0.0:3000` con `trustProxy`.

## 5. `.env.example`
```
PUBLIC_SITE_URL=https://kpi-amsolutions.com
WEB_PORT=8085
DB_PASSWORD=
DATABASE_URL=postgres://kpi:CAMBIAR@db:5432/kpi
SESSION_SECRET=
SMTP_HOST=
SMTP_PORT=465
SMTP_USER=
SMTP_PASS=
MAIL_FROM=
MAIL_TEAM=comercialkpi@kpi-amsolutions.com
POLICY_VERSION=2026-01
PROXY_NETWORK=
```
La clave de `DATABASE_URL` debe ser la misma de `DB_PASSWORD` (generar con `openssl rand -hex 32`).

## 6. Publicación
| Proxy hallado | Acción |
|---|---|
| Traefik | `compose.traefik.yml`: unir `web` a la red externa y añadir etiquetas con los nombres reales |
| nginx/Apache en el host | virtual host a `127.0.0.1:8085` con `X-Forwarded-For`; certbot |
| 80 y 443 libres | `compose.caddy.yml`: `caddy:2`, volumen `/data`, `reverse_proxy web:80` |

DNS: A de `@` y `www` a la IP del VPS; `www` redirige a la raíz. El correo ya usa el dominio: anotar MX, SPF y DKIM y no alterarlos; verificar DMARC.

```bash
sudo mkdir -p /opt/kpi && sudo chown $USER /opt/kpi
git clone {{REPO}} /opt/kpi && cd /opt/kpi
cp .env.example .env && chmod 600 .env
docker compose up -d --build   # añadir -f del proxy
curl -fsS http://127.0.0.1:8085/api/health
docker compose exec api node api/dist/cli/create-user.js {{CORREO_ADMIN}}
```
Respaldo diario (`deploy/backup.sh`, cron): `docker compose exec -T db pg_dump -U kpi -Fc kpi > /var/backups/kpi/$(date +%F).dump`; 14 días y copia cifrada externa. Revertir: `git checkout <tag> && docker compose up -d --build`. Migraciones solo aditivas. Monitorear `/api/health`.

# ▶ ARCHIVO: docs/REQUISITOS.md

# Requisitos (qué hay que construir)

Cada fila es verificable. `node QA/progress.mjs` cruza esta lista con `docs/ESTADO.md`. No se borran filas; si algo cambia, se avisa a KPI. Prioridad P1 = indispensable para producción; P2 = deseable en la primera entrega.

| ID | Requisito | Cómo se verifica | Tarea | Prior. |
|---|---|---|---|---|
| R-001 | Inicio con los bloques 1 a 7 y 3b, en el orden y con el copy de docs/CONTENIDO.md | Prueba Playwright: cada `[data-block]` existe en orden | 5 | P1 |
| R-002 | Cinco páginas de solución con la plantilla (H1, problema, riesgos, abordaje, tecnología, datos, preguntas, formulario) | verify.mjs: H1 y formulario en cada una | 6 | P1 |
| R-003 | Tres páginas de tecnología con país, descripción y enlace oficial; las ocultas con visible false no salen | verify.mjs + revisión | 6 | P1 |
| R-004 | Selector “Arme su solución” solo con módulos visible true; envía `modules[]` | Prueba de envío y revisión en el panel | 6 | P1 |
| R-005 | Experiencia con los 7 casos, rotulados “Caso de <firma>”, sin operador nombrado ni caso propietario | Revisión contra docs/CONTENIDO.md | 7 | P1 |
| R-006 | Misión y Visión en pestañas, con el texto literal de CONTENIDO.md | Prueba de contenido | 7 | P1 |
| R-007 | Páginas con estado borrador no existen en `site/dist` | verify.mjs | 7 | P1 |
| R-008 | Correo, teléfono, WhatsApp y sede correctos en pie, contacto y JSON-LD, tomados de content/empresa.json | verify.mjs + llamada y correo de prueba | 4 | P1 |
| R-009 | Cero frases prohibidas (líderes, los mejores, garantizado, 100 %, cero riesgo, exclusividad) | verify.mjs | 17 | P1 |
| R-010 | Cero marcadores `{{` en `site/dist` | verify.mjs | 17 | P1 |
| R-011 | Toda cifra lleva su fuente visible | Revisión manual | 17 | P1 |
| R-012 | Ningún dato de las notas de reunión sin ficha del fabricante; ningún módulo en validar publicado | Revisión manual y `visible` | 17 | P1 |
| R-013 | Video Pathfinder con fachada: no carga YouTube hasta el clic | Prueba de red en Playwright | 14 | P2 |
| R-020 | Tokens de design/DESIGN.md como variables CSS; sin colores sueltos fuera de tokens.css | verify.mjs (aviso) | 4 | P1 |
| R-021 | Logo oficial de site/public/brand: claro sobre negro, oscuro sobre claro; favicon del icono K | verify.mjs + captura | 4b | P1 |
| R-022 | Fuentes Roboto alojadas localmente; ninguna petición a Google Fonts u otro externo | verify.mjs | 4 | P1 |
| R-023 | Sin desborde horizontal a 390, 768, 1440, 1920 y 3840 px | QA/browser.mjs | 15 | P1 |
| R-024 | Todo se usa con teclado; foco visible; sin dependencia del cursor | axe + prueba manual | 15 | P1 |
| R-025 | Animaciones de DESIGN.md, con `prefers-reduced-motion` y pausa en movimiento mayor a 5 s | QA/browser.mjs con movimiento reducido | 14 | P2 |
| R-026 | Contenido principal legible sin JavaScript | Playwright con JS desactivado | 14 | P1 |
| R-027 | Contraste mínimo 4.5:1 | axe sin errores serios | 15 | P1 |
| R-028 | slopscan.mjs sin hallazgos críticos; salida en QA/slopscan.txt | Skill auteur | 17 | P1 |
| R-029 | Capturas 390, 768, 1440, 1920, 3840 en QA/shots | QA/browser.mjs | 17 | P1 |
| R-030 | Formulario valida en navegador y servidor; error por campo; conserva lo escrito | vitest + Playwright | 9 | P1 |
| R-031 | Honeypot y límite de 5 envíos por IP cada 10 min | vitest | 8 | P1 |
| R-032 | Chat guiado crea oportunidad `chat`; nada personal antes de la autorización | Playwright + red | 12 | P1 |
| R-033 | Botón de WhatsApp con el número de content/empresa.json | Revisión | 4 | P1 |
| R-034 | Aviso de consentimiento; sin aceptar no hay `anon_id` ni llamadas a /api/events | Playwright + red | 13 | P1 |
| R-035 | Al enviar, los eventos del `anon_id` quedan ligados al contacto | vitest | 8 | P2 |
| R-036 | Éxito muestra referencia KPI-000000 | Playwright | 9 | P1 |
| R-040 | Esquema 001_init aplicado con migraciones automáticas y `schema_migrations` | Arranque limpio | 8 | P1 |
| R-041 | Un contacto por correo (sin duplicar ni borrar con vacíos) y una oportunidad por envío | vitest | 8 | P1 |
| R-042 | Puntaje y marca de prioritario según docs/TECNICA.md | vitest | 8 | P2 |
| R-043 | Panel: ingreso, lista con filtros, detalle con historial y páginas vistas, etapa, notas, alta manual, CSV, eliminar | Prueba de flujo completo | 11 | P1 |
| R-044 | Outbox: aviso al equipo y acuse; con SMTP caído guarda y reintenta | vitest + prueba con SMTP apagado | 10 | P1 |
| R-045 | Interfaz CrmAdapter con NoopAdapter | Revisión de código | 10 | P2 |
| R-050 | Cabeceras y CSP sin violaciones; sin scripts ni estilos en línea | verify.mjs + QA/browser.mjs | 16 | P1 |
| R-051 | Cookies HttpOnly, Secure, SameSite=Strict; verificación de Origin; límite de ingreso; argon2 | vitest | 11 | P1 |
| R-052 | Política de datos y términos publicados con texto del abogado | Revisión legal | 13 | P1 |
| R-053 | Sin secretos en el repositorio; .env en .gitignore | git grep + revisión | 2 | P1 |
| R-054 | CSV exportado protegido contra fórmulas | vitest | 11 | P2 |
| R-060 | Lighthouse móvil 90 o más en las cuatro categorías | Lighthouse en inicio y una solución | 17 | P1 |
| R-061 | LCP menor de 2,5 s y CLS menor de 0,1 | Lighthouse | 17 | P1 |
| R-062 | Título y descripción únicos, canónica y Open Graph en cada página | verify.mjs | 13 | P1 |
| R-063 | Sitemap sin /admin ni borradores; robots con Disallow /admin | verify.mjs | 13 | P1 |
| R-064 | JSON-LD Organization con datos de empresa | verify.mjs | 13 | P2 |
| R-065 | JavaScript del inicio 150 KB o menos (gzip); inicio sin video menor de 1,5 MB | verify.mjs | 14 | P2 |
| R-070 | Auditoría del VPS entregada y aprobada antes de tocar el servidor | Informe en docs/ | 1 | P1 |
| R-071 | `docker compose up -d --build` limpio en el VPS y `/api/health` responde | curl | 16 | P1 |
| R-072 | HTTPS, redirección www, y registros MX, SPF y DKIM intactos | Revisión DNS | 18 | P1 |
| R-073 | Respaldo diario y restauración probada en base temporal | Prueba documentada | 16 | P1 |
| R-074 | Reversión a una etiqueta git probada | Prueba documentada | 16 | P2 |
| R-075 | Monitoreo externo de /api/health con alerta | Alerta de prueba | 18 | P2 |
| R-076 | README con comandos de arranque, prueba, publicación y copia | Revisión | 16 | P2 |
| R-014 | El inicio muestra las cinco etapas del visitante de RECORRIDO.md en orden, y cada solución enlaza al formulario | Revisión de la página y prueba de enlaces | 5 | P1 |
| R-015 | Todo texto que empieza con “En revisión:” se publica con la etiqueta en negrilla y figura en PENDIENTES.md | Revisión manual y búsqueda de la etiqueta | 5 | P1 |

# ▶ ARCHIVO: docs/ESTADO.md

# Estado de avance

Una fila por requisito de `docs/REQUISITOS.md`. Estados: `pendiente`, `en_curso`, `hecho`, `bloqueado`.

**Reglas**
1. Actualizar la fila al terminar cada tarea, en el mismo commit.
2. `hecho` exige evidencia: ruta de un archivo en `QA/evidencia/`, salida de un comando o nombre de una prueba que pasa.
3. `bloqueado` exige el motivo.
4. Al iniciar y al terminar cada sesión, ejecutar `node QA/progress.mjs` y pegar el resultado en `QA/avance.txt`.

| ID | Estado | Evidencia o motivo |
|---|---|---|
| R-001 | pendiente |  |
| R-002 | pendiente |  |
| R-003 | pendiente |  |
| R-004 | pendiente |  |
| R-005 | pendiente |  |
| R-006 | pendiente |  |
| R-007 | pendiente |  |
| R-008 | pendiente |  |
| R-009 | pendiente |  |
| R-010 | pendiente |  |
| R-011 | pendiente |  |
| R-012 | pendiente |  |
| R-013 | pendiente |  |
| R-020 | pendiente |  |
| R-021 | pendiente |  |
| R-022 | pendiente |  |
| R-023 | pendiente |  |
| R-024 | pendiente |  |
| R-025 | pendiente |  |
| R-026 | pendiente |  |
| R-027 | pendiente |  |
| R-028 | pendiente |  |
| R-029 | pendiente |  |
| R-030 | pendiente |  |
| R-031 | pendiente |  |
| R-032 | pendiente |  |
| R-033 | pendiente |  |
| R-034 | pendiente |  |
| R-035 | pendiente |  |
| R-036 | pendiente |  |
| R-040 | pendiente |  |
| R-041 | pendiente |  |
| R-042 | pendiente |  |
| R-043 | pendiente |  |
| R-044 | pendiente |  |
| R-045 | pendiente |  |
| R-050 | pendiente |  |
| R-051 | pendiente |  |
| R-052 | bloqueado | Falta el texto del abogado (docs/PENDIENTES.md) |
| R-053 | pendiente |  |
| R-054 | pendiente |  |
| R-060 | pendiente |  |
| R-061 | pendiente |  |
| R-062 | pendiente |  |
| R-063 | pendiente |  |
| R-064 | pendiente |  |
| R-065 | pendiente |  |
| R-070 | pendiente |  |
| R-071 | pendiente |  |
| R-072 | pendiente |  |
| R-073 | pendiente |  |
| R-074 | pendiente |  |
| R-075 | pendiente |  |
| R-076 | pendiente |  |
| R-014 | pendiente | |
| R-015 | pendiente | |

# ▶ ARCHIVO: docs/CALIDAD.md

# Criterios de calidad

## Una tarea está terminada cuando
1. Cumple los criterios de sus requisitos (`docs/REQUISITOS.md`).
2. `npm run build` y las pruebas pasan.
3. `node QA/verify.mjs` termina sin ERROR.
4. `docs/ESTADO.md` está actualizado con evidencia.
5. Hay un commit con el número de tarea.

## Umbrales
| Medida | Umbral | Cómo |
|---|---|---|
| Lighthouse móvil (rendimiento, accesibilidad, buenas prácticas, SEO) | 90 o más | Lighthouse |
| LCP / CLS | menor de 2,5 s / menor de 0,1 | Lighthouse |
| Contraste de texto | 4.5:1 o más | axe |
| Errores serios o críticos de axe | 0 | `QA/browser.mjs` |
| Desborde horizontal a 390, 768, 1440, 1920, 3840 px | 0 | `QA/browser.mjs` |
| Errores de consola y violaciones de CSP | 0 | `QA/browser.mjs` |
| Marcadores `{{`, frases prohibidas, estilos o scripts en línea | 0 | `QA/verify.mjs` |
| JavaScript del inicio | 150 KB o menos (gzip) | `QA/verify.mjs` |
| Páginas con título y descripción únicos | 100 % | `QA/verify.mjs` |
| Hallazgos críticos de `slopscan` | 0 | skill `auteur` |
| Pruebas del servicio de solicitudes (válido, inválido, duplicado, spam, límite) | todas pasan | `vitest` |

## Gravedad de un defecto
- **Bloqueante:** impide enviar una solicitud, expone datos, rompe el sitio o publica algo que no debe. Se corrige antes de seguir.
- **Mayor:** falla un requisito P1 sin impedir el uso. Se corrige antes de producción.
- **Menor:** estética o requisito P2. Se anota en `docs/ESTADO.md`.

## Contenido
Texto literal de `docs/CONTENIDO.md`. Toda cifra con fuente. Casos con el nombre de la representada. Nada de las notas de reunión sin ficha del fabricante. Lo dudoso se pregunta; no se inventa.

## Producción: solo cuando
`node QA/progress.mjs --strict` dice “LISTO PARA PRODUCCIÓN: SÍ”, `QA/CHECKLIST.md` está completa y KPI aprobó por escrito.

# ▶ ARCHIVO: docs/TAREAS.md

# Tareas en orden. (S) Senior, (J) Junior
Requisitos de cada tarea: filtrar la columna “Tarea” de `docs/REQUISITOS.md`. Marca de avance en `docs/ESTADO.md`.

| # | Quién | Entrega | Aceptación |
|---|---|---|---|
| 1 | S | Auditoría VPS | Informe en `docs/`, sin cambios en el servidor |
| 2 | S | Repositorio, esqueleto, `.gitignore`, `QA/` | `npm ci`, `npm run build`, `node QA/progress.mjs` funcionan |
| 3 | S | 2 bocetos del inicio | KPI elige uno |
| 4 | J | `tokens.css`, fuentes, layout, datos de empresa, WhatsApp | 390 px sin desborde; R-008, R-020, R-022, R-033 |
| 4b | S | Logo y favicon de `brand/` aplicados | R-021 |
| 5 | J | Inicio y recorrido | R-001, R-014, R-015 |
| 6 | J | 5 soluciones, 3 tecnologías, selector de módulos | R-002 a R-004 |
| 7 | J | Experiencia, Nosotros, institucionales | R-005 a R-007 |
| 8 | S | Base, migraciones, `/api/leads` | R-031, R-035, R-040 a R-042 |
| 9 | J | Formulario | R-030, R-036 |
| 10 | S | Correo y outbox | R-044, R-045 |
| 11 | S | Panel | R-043, R-051, R-054 |
| 12 | J | Chat | R-032 |
| 13 | J | Consentimiento, eventos, legales, 404, SEO | R-034, R-052, R-062 a R-064 |
| 14 | S | Animaciones y video | R-013, R-025, R-026, R-065 |
| 15 | J | Celular a TV, teclado y contraste | R-023, R-024, R-027 |
| 16 | S | Docker, nginx, respaldo, reversión, README | R-050, R-071, R-073, R-074, R-076 |
| 17 | S | QA final | R-009 a R-012, R-028, R-029, R-060, R-061 |
| 18 | S | Producción, DNS, monitoreo | R-072, R-075; aprobación de KPI |

El Junior no refactoriza fuera de su tarea; tras dos fallos escala al Senior con el error completo.

# ▶ ARCHIVO: docs/PENDIENTES.md

- **Resuelto:** las tres representaciones principales son RPC-Tec, Sentris DeepSense y Pipeline Innovations. Integrity Products queda con `visible: false`, junto con su solución y su módulo.
- Logo en vector (SVG o AI) y manual de identidad: confirmar tipografías y usos. El PNG recibido ya se aplicó (naranja #FF6600, negro).
- Fichas técnicas de Pipeline Innovations (capacidades de Pathfinder y módulo inercial), de RPC-Tec (rugosidad, retiro de agua) y confirmación de la herramienta con sensor Sentris.
- Plazo de respuesta al cliente y persona responsable.
- Servicios propios de KPI; revisar con el contador si vender productos exige actividad de comercio en el CIIU (solo hay 0910, 3312, 4290).
- Equipo, HSEQ; aprobar misión propuesta y valores.
- Fotos y logos de las representadas.
- SMTP, repositorio git, correo administrador.
- Política de datos (abogado).
- RPC-Tec: autorizar el caso marcado como propietario; corregir “18″ × 50 km (43,5 millas)” (50 km son unas 31 millas).
- Validar los textos marcados **En revisión:** de CONTENIDO.md: hero, cómo trabajamos, valores, qué hace KPI, quiénes somos, pasos de abordaje.

# ▶ ARCHIVO: QA/CHECKLIST.md

# Revisión manual antes de producción

Complementa `docs/CALIDAD.md`; lo automático lo cubren `verify.mjs` y `browser.mjs`.

- Formulario y chat llegan al panel; aviso y acuse recibidos en un correo real.
- Teléfono, correo y WhatsApp probados desde un celular.
- Revisado en celular, tableta, computador y un televisor con su control remoto.
- Logo, colores y fuentes iguales a `design/DESIGN.md`.
- Ninguna cifra sin fuente; casos rotulados con su representada; sin menciones de exclusividad ni ILI como servicio.
- Ningún nombre de operador, cifra o capacidad de las notas de reunión sin ficha del fabricante.
- Política de datos publicada; respaldo restaurado; reversión probada.
- Captura final de cada requisito P1 en `QA/evidencia/`.

# ▶ ARCHIVO: QA/progress.mjs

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

# ▶ ARCHIVO: QA/verify.mjs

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

# ▶ ARCHIVO: QA/browser.mjs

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

# ▶ ARCHIVO: content/empresa.json

{"razon_social":"KPI Asset Management Solutions SAS","nit":"901845571-9","correo":"comercialkpi@kpi-amsolutions.com","telefono":"+57 323 490 4388","whatsapp":"573234904388","sede":"Carrera 21 # 24-59, Bucaramanga, Santander, Colombia","dominio":"kpi-amsolutions.com"}
