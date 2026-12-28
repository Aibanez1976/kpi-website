# KPI Asset Management Solutions — Sketches Phase 0 (v6)

Identidad nueva del cliente: **KPi naranja `#FF6600` + negro**, tipografías
**Roboto Condensed** (encabezados) / **Roboto** (cuerpo) / **Roboto Mono** (datos).
Los sketch anteriores (navy + IBM Plex) fueron eliminados: no llevaban esta
estructura ni imagen corporativa.

Estos sketches son **desechables** (Phase 0): se validan con el cliente y luego
se construye el sitio definitivo. No son producción.

## Los tres conceptos

| Carpeta | Concepto | Pieza memorable |
|---|---|---|
| `001-linea-por-dentro` | Hero oscuro + esquema animado del ducto | La herramienta recorre la línea, deja la pared "limpia" (clip naranja) y los 5 pasos se encienden en secuencia; botón de pausa; `prefers-reduced-motion` respetado |
| `002-arma-su-solucion` | Editorial 7/5, action-first | La bandeja "Arme su solución" como interacción central (piezas seleccionables que el formulario recibirá); entradas al scroll con IntersectionObserver; separador de chevrons K |
| `003-ficha-tecnica` | Utilitaria, densidad de datos | La promesa como ficha técnica: cada cifra con su fuente (RPC-Tec, Sentris); tablas de soluciones y capacidades; chevron que se dibuja al entrar |

## Contenido (fuente: `files/KPI-web_documentos_v6.md`)

- H1 y párrafo "En revisión" tomados literalmente del documento.
- 5 problemas en palabras del cliente (no 6).
- 3 módulos publicados de "Arme su solución" (Pipeline Innovations / RPC-Tec / Sentris).
- Método: Diagnosticar → Limpiar → Verificar → Proteger → Dar seguimiento.
- Casos rotulados "Caso de RPC-Tec" (nunca como experiencia propia de KPI).
- Datos de contacto y NIT del pie: `comercialkpi@kpi-amsolutions.com`,
  `+57 323 490 4388`, Carrera 21 # 24-59 Bucaramanga, NIT 901845571-9.

## Requisitos técnicos que HEREDARÁ el sitio definitivo

- 100% estático: HTML/CSS/JS sin build — funciona en Hostinger y GitHub Pages.
- Responsive: breakpoints 1023px y 639px; menú hamburguesa en móvil.
- Animaciones solo cliente (CSS transitions, IntersectionObserver, rAF) —
  compatibles con hosting estático; `prefers-reduced-motion` desactiva todo.
- WCAG AA: naranja de acción sobre negro/ blanco; `--accent-ink #B24700` para
  naranja sobre fondo claro (5.3:1+); gris `#5C5C5C` sobre blanco (7:1).
- Sin estilos en línea: todo en `:root` tokens y clases.

## QA

Capturas headless (Chrome 1293×2400 y 390×2400) revisadas: logo OK,
tipografías OK, esquemas y tablas legibles, menú colapsa, tablas con
scroll-x en móvil. Pendiente de decisión del cliente: cuál de los tres
conceptos avanza (o combinación).

## Repo

Se subirá a GitHub **privado** de `aibanez.tc@gmail.com` (aun no público).
