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
