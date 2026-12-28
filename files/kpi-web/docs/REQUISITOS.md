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
