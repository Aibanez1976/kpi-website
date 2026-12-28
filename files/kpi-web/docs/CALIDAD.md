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
