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

