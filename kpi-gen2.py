#!/usr/bin/env python3
# Generador del sitio estático KPI v2
# Cambios v2: hero claro, hover animado, imágenes y videos oficiales, aplicaciones DeepSense,
# especificaciones Pathfinder (PDF oficial), casos sin énfasis de representación.
import base64, os, shutil

PROY = "/ai-lab/projects/KPI/KPI Website"
SITE = os.path.join(PROY, "site")
BRAND_SRC = os.path.join(PROY, "sketches", "brand")
FONT_SRC = "/opt/data/cache/scratch/kpi-fonts/fonts"

for d in ["assets/fonts", "brand", "images"]:
    os.makedirs(os.path.join(SITE, d), exist_ok=True)
for f in os.listdir(BRAND_SRC):
    shutil.copy2(os.path.join(BRAND_SRC, f), os.path.join(SITE, "brand", f))
for f in os.listdir(FONT_SRC):
    shutil.copy2(os.path.join(FONT_SRC, f), os.path.join(SITE, "assets/fonts", f))

def b64(name):
    with open(os.path.join(BRAND_SRC, name), "rb") as fh:
        return "data:image/png;base64," + base64.b64encode(fh.read()).decode()

LOGO_HEADER = b64("logo-kpi.png")
LOGO_FOOTER = b64("logo-on-dark.png")

EMP = dict(
    razon="KPI Asset Management Solutions SAS", nit="901845571-9",
    correo="comercialkpi@kpi-amsolutions.com", tel="+57 323 490 4388",
    wa="573234904388", sede="Carrera 21 # 24-59, Bucaramanga, Santander, Colombia",
    dominio="kpi-amsolutions.com",
)
NAV = [("Inicio", "index", ""), ("Soluciones", "Soluciones", "soluciones/"),
       ("Tecnologías", "Tecnologías", "tecnologias/"), ("Capacidades", "Capacidades", "capacidades/"),
       ("Experiencia", "Experiencia", "experiencia/"), ("Nosotros", "Nosotros", "nosotros/"),
       ("Recursos", "Recursos", "recursos/"), ("Contacto", "Contacto", "contacto/")]

# Mapas de tecnología (anclas en tecnologias/) y de casos (anclas en experiencia/)
TECHS = {
    "rpc-tec": dict(anchor="rpc-tec", nombre="RPC-Tec", pais="Suiza",
                    desc="Limpieza configurada a la línea: herramientas a medida de 2″ a 96″."),
    "deepsense": dict(anchor="deepsense", nombre="Sentris · DeepSense", pais="Italia",
                      desc="Verificación con datos: sensores sobre el pig, 200 Hz, ATEX Zona 2."),
    "pipeline-innovations": dict(anchor="pipeline-innovations", nombre="Pipeline Innovations · Pathfinder", pais="Reino Unido",
                                 desc="Pig de espuma que mide el diámetro interno con bajo riesgo de atascarse."),
    "integrity-products": dict(anchor="integrity-products", nombre="Integrity Products", pais="Canadá",
                               desc="Mitigación de corrosión bajo aislamiento: tapones de drenaje, separadores y envolturas."),
}
SOLUCIONES = [
    dict(slug="geometria-ducto", interest="geometria",
         h1="Verificación del paso interno antes de limpiar o inspeccionar",
         tarjeta="No sé si una herramienta puede pasar por mi línea",
         problema="Si no se conoce la geometría interna, pasar una herramienta rígida puede terminar en un atascamiento.",
         datos=["Diámetro", "espesor", "longitud", "curvas", "historial", "daños", "fluido impulsor"],
         tech="Pipeline Innovations · Pathfinder", techs=["pipeline-innovations"], casos=["pipeline"]),
    dict(slug="polvo-negro", interest="polvo_negro",
         h1="Remoción de polvo negro en gasoductos",
         tarjeta="Polvo negro en gasoductos",
         problema="El polvo negro satura filtros, afecta el desempeño y compromete una inspección en línea. Puede ser pirofórico y magnético: obstruye filtros, obliga a paradas y exige manejo seguro de los residuos.",
         datos=["Diámetro", "longitud", "curvas", "presión", "caudal", "pasadas"],
         tech="RPC-Tec · limpieza configurada a la línea", techs=["rpc-tec"], casos=["rpc-tec"]),
    dict(slug="parafina-incrustaciones-arena", interest="depositos",
         h1="Remoción de parafina, incrustaciones y arena",
         tarjeta="Parafina, incrustaciones o arena",
         problema="Los depósitos reducen el área de flujo y un raspador convencional puede no retirarlos.",
         datos=["Fluido", "depósito", "diámetro", "temperatura", "recibo"],
         tech="RPC-Tec · herramientas a medida", techs=["rpc-tec"], casos=["rpc-tec"]),
    dict(slug="preparacion-ili", interest="ili",
         h1="Alistamiento de ductos para inspección en línea",
         tarjeta="Mi línea debe estar lista para ILI",
         problema="Una línea mal preparada puede producir datos incompletos, sensores dañados y campañas repetidas.",
         datos=["Fecha prevista", "limpiezas", "geometría", "incidentes"],
         tech="RPC-Tec + Pipeline Innovations", techs=["pipeline-innovations", "rpc-tec"], casos=["pipeline", "rpc-tec"]),
    dict(slug="monitoreo-limpieza", interest="monitoreo",
         h1="Verificación de la limpieza con datos",
         tarjeta="No sé si la limpieza funciona",
         problema="El volumen recuperado no basta para saber si una línea está limpia.",
         datos=["Frecuencia", "tipo de pig", "tratamiento", "objetivo"],
         tech="Sentris · DeepSense", techs=["deepsense"], casos=["sentris"]),
    dict(slug="corrosion-bajo-aislamiento", interest="cui",
         h1="Mitigación de corrosión bajo aislamiento",
         tarjeta="Riesgo de corrosión bajo aislamiento",
         problema="La humedad atrapada bajo el aislamiento corroe sin verse.",
         datos=["Activo", "temperatura", "aislamiento", "ambiente"],
         tech="Integrity Products · mitigación de CUI", techs=["integrity-products"], casos=["integrity"]),
]
ABORDAJE = ["recibimos datos", "definimos objetivo y criterio de aceptación",
            "proponemos tecnología con el fabricante", "planificamos la intervención",
            "documentamos resultados"]

MODULOS = [
    ("paso-interno", "Verificación del paso interno", "Pipeline Innovations"),
    ("limpieza-linea", "Limpieza configurada a la línea (raspado y cepillado según su paso interno)", "RPC-Tec"),
    ("verificacion-datos", "Verificación de la limpieza con datos", "Sentris"),
    ("proteccion-cui", "Protección contra corrosión bajo aislamiento", "Integrity Products"),
]

CASOS_DET = [
    # --- RPC-Tec (7 casos, del documento de contenido v6) ---
    dict(tag="RPC-Tec", titulo="Polvo negro en tres gasoductos de 10″ × 25 km con curvas 1.5D, previo a ILI",
         meta="Francia · 2024–2026 · 3 líneas de 10″ × 25 km",
         problema="Polvo negro en tres líneas con curvas 1.5D que debían quedar limpias y listas para inspección en línea (ILI).",
         hecho="Limpieza mecánica con herramienta configurada a la línea (RPC-Tec).",
         resultado="4 pasadas por línea; problema resuelto.", link=""),
    dict(tag="RPC-Tec", titulo="Polvo negro en gasoducto de 14″ × 50 km, previo a ILI",
         meta="Francia · 2025",
         problema="Polvo negro en un gasoducto de 14″ × 50 km que debía alistarse para inspección en línea.",
         hecho="Limpieza mecánica con herramienta configurada a la línea (RPC-Tec).",
         resultado="1 pasada.", link=""),
    dict(tag="RPC-Tec", titulo="Filtros taponados por polvo negro en invierno · gasoducto 6″ × 9 km",
         meta="Francia · 2021",
         problema="Polvo negro en filtros en invierno en un gasoducto de 6″ × 9 km.",
         hecho="Limpieza mecánica con herramienta configurada a la línea (RPC-Tec).",
         resultado="5 pasadas.", link=""),
    dict(tag="RPC-Tec", titulo="Polvo negro y aceite de compresor en gasoducto 24″ × 120 km, previo a ILI",
         meta="Francia · 2026",
         problema="Polvo negro y aceite de compresor en una línea de 24″ × 120 km que debía alistarse para inspección en línea.",
         hecho="Limpieza mecánica con herramienta configurada a la línea (RPC-Tec).",
         resultado="4 pasadas.", link=""),
    dict(tag="RPC-Tec", titulo="Polvo negro en gasoducto de exportación 18″ antes del retiro",
         meta="Mar del Norte · 2024",
         problema="Polvo negro en un gasoducto de exportación de 18″ antes de su retiro.",
         hecho="Limpieza mecánica con herramienta configurada a la línea (RPC-Tec).",
         resultado="2 pasadas.", link=""),
    dict(tag="RPC-Tec", titulo="Polvo negro en filtros de un gasoducto 16″ × 70 km",
         meta="Canadá · 2016",
         problema="Polvo negro que saturaba los filtros de un gasoducto de 16″ × 70 km.",
         hecho="Limpieza mecánica con herramienta configurada a la línea (RPC-Tec).",
         resultado="5 pasadas.", link=""),
    dict(tag="RPC-Tec", titulo="Arrastre de arena en ensayo de 16″: 8 t en 13 tes",
         meta="Operador australiano · 2024",
         problema="Arrastre de arena en un ensayo de 16″ (8 t en 13 tes).",
         hecho="Herramienta RPC-Tec configurada a la línea.",
         resultado="Arena transportada.", link=""),
    # --- Sentris DeepSense (3 casos, sentristech.com/deepsense) ---
    dict(tag="Sentris · DeepSense", titulo="Línea de transmisión offshore con pigging costoso (IOC)",
         meta="Mar del Norte · caso publicado por Sentris",
         problema="Optimizar las operaciones de pigging y reducir los costos asociados en un entorno offshore de alto riesgo.",
         hecho="Sensores desplegados en dos tipos distintos de pigs rígidos para monitorear y medir con precisión la remoción de depósitos en las corridas posteriores de pigging.",
         resultado="Frecuencia de pigging −46 % · Ahorro anual £7 M.",
         link="https://sentristech.com/deepsense/"),
    dict(tag="Sentris · DeepSense", titulo="Línea de petróleo onshore de 60 km sin pigging por cerca de 20 años",
         meta="África Occidental · caso publicado por Sentris",
         problema="La línea no había sido piggeada por cerca de 20 años; la condición interna era desconocida y había que validar la integridad del activo minimizando el tiempo de parada.",
         hecho="DeepSense se desplegó en varias corridas de pig para analizar aceleración, presión y comportamiento del flujo, definir parámetros óptimos de pigging y validar en tiempo real la eficiencia de la limpieza.",
         resultado="La línea crítica se validó y quedó permitida para uso futuro. Activo restablecido para operación · Protocolo de limpieza validado: los patrones de aceleración confirmaron la selección correcta del pig y la remoción de depósitos tras cuatro lanzamientos.",
         link="https://sentristech.com/deepsense/"),
    dict(tag="Sentris · DeepSense", titulo="Caída de flujo tras una parada de producción por sospecha de hidratos",
         meta="Norteamérica · caso publicado por Sentris",
         problema="Tras una parada de producción, los operadores observaron una reducción inesperada del flujo; se sospechaba formación de hidratos de gas, sin datos en línea para confirmar su ubicación o severidad.",
         hecho="DeepSense recopiló datos de presión, temperatura y aceleración para correlacionar la probabilidad de formación de hidratos con los puntos de bloqueo mediante interpolación de datos y análisis basados en ML.",
         resultado="Formación de hidratos confirmada · Intervención química focalizada: los operadores seleccionaron la estrategia correcta de mitigación, evitando más paradas no planificadas.",
         link="https://sentristech.com/deepsense/"),
    # --- Pipeline Innovations (4 casos, pipeline-innovations.com/case-studies) ---
    dict(tag="Pipeline Innovations · Pathfinder", titulo="Dos flowlines de 8″ del Mar del Norte que nunca habían sido piggeadas",
         meta="Mar del Norte · 2015 · dos flowlines de producción de 8″ conectadas a un colector submarino",
         problema="Líneas construidas en 1996 y nunca piggeadas. En el desmantelamiento de un pozo se identificaron depósitos de incrustación dura de sulfato de bario con restricciones de diámetro superiores al 20 %, sin saber si el depósito estaba solo en el pozo o hasta 60 m más abajo en las flowlines. Con pigs rígidos había riesgo de atasco.",
         hecho="Dos Pathfinder de 8″ en el verano de 2015; cada corrida tardó unas 15 horas. Los datos mostraron el diámetro interno reduciéndose de 184 mm a 141 mm en unos 100 m, con mínimo de 147 mm en dirección vertical (depósito más grueso en el cuadrante inferior) y sin depósitos en los demás puntos de conexión.",
         resultado="Con los datos del Pathfinder el cliente decidió reemplazar 60 m de la sección más afectada en lugar de intentar retirar el depósito con pigs de limpieza. El mapa de diámetro interno permitió además al proveedor de ILI dimensionar su herramienta.",
         link="https://pipeline-innovations.com/case-studies/pathfinder-bore-proving-in-previously-unpigged-pipelines/"),
    dict(tag="Pipeline Innovations · Pathfinder", titulo="Ducto de 12″ de productos refinados en Nápoles con ánodos internos que atascaron el pig de calibre",
         meta="Nápoles, Italia · 13 de abril de 2012 · línea de 12″ × 3,5 km",
         problema="Línea descomisionada para inspección MFL que nunca había sido piggeada. Un pig de calibre quedó atascado y hubo que cortar la tubería: había ánodos anulares internos desprendidos (aprox. 5–10 mm de espesor y 100 mm de ancho) sin registro de cantidad ni ubicación, por lo que un calibrador convencional corría el riesgo de atascarse también.",
         hecho="Programa en dos etapas: diseño del Pathfinder de 12″ y pruebas de aceptación en el lazo de PIL con ánodos simulados y curvas 1.5D encadenadas; luego survey en la línea el 13 de abril de 2012 (con Tecma), unas 3 horas a 0,3 m/s. El frente del pig sufrió daño, pero el sistema de calibre siguió tomando datos.",
         resultado="80 curvas y 144 ánodos internos identificados y localizados; la información permitió a los ingenieros decidir cómo continuar el proyecto.",
         link="https://pipeline-innovations.com/case-studies/12-refined-products-pipeline-naples/"),
    dict(tag="Pipeline Innovations · Pathfinder", titulo="Ducto submarino de 16″ × 44 km con pigs atascados durante el precomisionamiento",
         meta="Mar de China Meridional · julio de 2015",
         problema="Durante el precomisionamiento de un ducto submarino de 16″ × 44 km, con un tren de 5 pigs, 3 salieron con daños severos y 2 quedaron atascados. Se cortó la tubería y se encontró un pandeo (buckle) provocado probablemente por el impacto y arrastre de un ancla. Reparado el tramo, el operador y el constructor no querían introducir pigs rígidos sin verificar el resto de la línea.",
         hecho="Dos Pathfinder de 16″ (386 mm de diámetro exterior, 730 mm de largo) fabricados y calibrados en 10 días; corrida del 11 al 12 de julio de 2015 con agua a 0,5 m/s (unas 20,5 horas). Los datos mostraron un dent de 27 mm de profundidad y una restricción total de 33 mm a las 9 horas de corrida; la ubicación se afinó con el conteo de costuras circunferenciales contra el pipe book y buzos confirmaron el dent en la posición GPS predicha.",
         resultado="Se cortó y reemplazó la sección dañada; el operador pudo continuar con limpieza, secado y comisionamiento con pigs rígidos estándar.",
         link="https://pipeline-innovations.com/case-studies/survey-of-16-unpiggable-subsea-pipeline/"),
    dict(tag="Pipeline Innovations · Smart Caliper Tool", titulo="Gauging de un ducto de doble diámetro 10″ en el campo Devenick",
         meta="Mar del Norte (UKCS) · 2011 · pipe-in-pipe 10″ interior / 16″ exterior",
         problema="Ducto de gas condensado HP-HT en 116 m de lámina de agua: tramo principal de 10″ de 33 km con ID nominal de 249,1 mm y un tramo de 217 m con pared de 27 mm e ID de 219,1 mm. Había que hacer gauging antes del hidrotest y detectar a distancia si la placa de calibre recibía un golpe (un Smart Gauge pig con pinger acústico), pero los Smart Gauge existentes usaban placa rígida y solo servían para un diámetro.",
         hecho="Pipeline Innovations desarrolló el Smart Caliper Tool: calibrador multicanal con procesamiento a bordo en tiempo real que compara el diámetro medido con los diámetros de calibre preconfigurados (228,4 mm y 196,9 mm) y acciona un pinger acústico según la condición. Corrida de inundación el 30 de octubre de 2011; los pigs esperaron más de 2 meses antes de la corrida y permanecieron 4 meses en la línea tras un hidrotest de 395 bar.",
         resultado="Gauging completado: el resultado se transmitió por el pinger al receptor; un pig transmitió No-Hit (resultado definitivo) y el otro un código no estándar por ingreso de agua en el transductor. Al recuperarlos se obtuvo un survey de calibre de alta calidad que confirmó el gauging y dejó una línea base para el operador.",
         link="https://pipeline-innovations.com/case-studies/gauging-of-a-dual-diameter-10-pipeline/"),
    # --- Integrity Products (3 casos, integrity-products.com/case-studies) ---
    dict(tag="Integrity Products · MLS™", titulo="SCC inducido por aislamiento (IGSCC) en líneas de emulsión de crudo de 90 a 200 °C",
         meta="Alberta, Canadá · líneas COE aisladas",
         problema="Varios operadores encontraron grietas por corrosión bajo tensión inducidas por el aislamiento (IGSCC) en líneas de emulsión de crudo que operan entre 90 °C y 200 °C: el aislamiento retiene humedad sobre el tubo y, con temperatura y esfuerzos, favorece el agrietamiento intergranular. Los casos terminaron en fugas de hidrocarburos, paradas no planificadas y fallas prematuras. La Alberta Energy Regulator emitió el Bulletin 2021-036 (septiembre de 2021) alertando sobre el riesgo.",
         hecho="Sistema multicapa MLS™ (PTFE Spacer Wrap™ + Insulation Ventilation System IVS™): barrera física continua entre el tubo y el aislamiento, más ventilación que permite la salida del vapor de humedad, sin recubrimientos protectores. Se probó en condiciones reales y se validó con inspección y desempeño operativo.",
         resultado="Eliminación completa del SCC inducido por aislamiento en los tramos tratados, con aislamiento seco sostenido y sin recubrimientos protectores. El regulador permitió usar MLS™ en lugar de recubrimientos en las líneas susceptibles; el sistema se ha implementado en cientos de kilómetros de ductos.",
         link="https://integrity-products.com/case_studies/prevention-of-insulation-driven-corrosion-cracking-igscc-on-crude-oil-emulsion-coe-pipelines/"),
    dict(tag="Integrity Products · Tank Chime Spacer™ + PTFE Spacer Wrap™", titulo="CUI crónica en anillos de refuerzo de recipientes a presión y bordes de tanques",
         meta="Recipientes a presión y tanques de almacenamiento aislados",
         problema="Los anillos de refuerzo de recipientes a presión aislados y los bordes (chimes) de tanques aislados atrapan humedad, drenan mal y limitan el acceso para inspección; la corrosión avanzaba sin detectarse hasta producir pérdida de metal o degradación estructural.",
         hecho="Sistema combinado Tank Chime Spacer™ (separación física entre aislamiento y borde del tanque, con drenaje libre) + PTFE Spacer Wrap™ (barrera no absorbente entre aislamiento y acero que mantiene el espaciado, sin recubrimientos).",
         resultado="Drenaje libre de humedad en anillos y bordes; eliminación de zonas de agua estancada; reducción significativa de la progresión de la corrosión; los inspectores pueden evaluar visualmente la condición sin retirar el aislamiento.",
         link="https://integrity-products.com/case_studies/prevention-of-chronic-corrosion-under-insulation-at-insulation-support-stiffener-rings-on-pressure-vessels-and-storage-tanks/"),
    dict(tag="Integrity Products · IVS™", titulo="Secado in situ de aislamientos térmicos saturados de humedad",
         meta="2019 · tuberías y equipos aislados en operación",
         problema="En 2019 varios propietarios de activos encontraron humedad generalizada en tuberías y equipos aislados: aislamiento mojado persistente, corrosión activa bajo aislamiento y pérdida de desempeño térmico. Lo habitual era retirar y reemplazar todo el aislamiento: costoso, disruptivo y con grandes volúmenes de residuos no degradables.",
         hecho="Insulation Ventilation System (IVS)™: solución pasiva instalada sobre el aislamiento existente (solo se retira y reinstala la chaqueta exterior) que crea caminos de ventilación controlados para que el vapor de humedad escape por gradientes térmicos naturales.",
         resultado="Humedad retirada en 5 a 6 semanas en secciones muy saturadas; aislamiento de vuelta a condiciones secas; eliminación de la CUI activa; eficiencia térmica restaurada (confirmada con la formación de carámbanos en clima frío). Sin reemplazo total del aislamiento: millones de dólares evitados.",
         link="https://integrity-products.com/case_studies/in-situ-drying-of-moisture-saturated-thermal-insulations/"),
]

def caso_detalle(c, heading="h3"):
    link = f'<p class="nota"><a href="{c["link"]}" rel="noopener" target="_blank">Ver el caso publicado ↗</a></p>' if c.get("link") else ""
    return f"""<article class="caso-detalle revelar"><div class="caso-cab"><span class="etiqueta">{c['tag']}</span><{heading}>{c['titulo']}</{heading}><p class="nota">{c['meta']}</p></div><div class="caso-cuerpo"><div><h4>El problema</h4><p>{c['problema']}</p></div><div><h4>Lo que se hizo</h4><p>{c['hecho']}</p></div><div><h4>Resultado</h4><p class="resultado">{c['resultado']}</p></div></div>{link}</article>"""

def tech_enlace(slug, prefix=""):
    t = TECHS[slug]
    return (f'<a class="tech-enlace revelar" href="{prefix}tecnologias/index.html#{t["anchor"]}">'
            f'<span class="pais">{t["pais"]}</span><strong>{t["nombre"]}</strong>'
            f'<span class="desc">{t["desc"]}</span><span class="ir">Ver la tecnología →</span></a>')

IMG_CASO = {
    "RPC-Tec": "../images/rpc-tec-rct.jpg",
    "Sentris · DeepSense": "../images/sentris-deepsense.jpg",
    "Pipeline Innovations · Pathfinder": "../images/pipeline-pathfinder.jpg",
    "Pipeline Innovations · Smart Caliper Tool": "../images/pipeline-pathfinder.jpg",
    "Integrity Products · MLS™": "../images/integrity-render.jpg",
    "Integrity Products · Tank Chime Spacer™ + PTFE Spacer Wrap™": "../images/integrity-render.jpg",
    "Integrity Products · IVS™": "../images/integrity-render.jpg",
}
ICO_PROBLEMA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>'
ICO_ACCION = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>'
ICO_RESULTADO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>'
ICO_LINK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>'

def caso_evidencia(c):
    img = IMG_CASO.get(c["tag"], "images/rpc-tec-rct.jpg")
    link = (f'<a class="btn-sec caso-link" href="{c["link"]}" rel="noopener" target="_blank">{ICO_LINK}<span>Ver el caso publicado en el sitio del fabricante</span></a>'
            if c.get("link") else "")
    return f"""<article class="caso-ev revelar">
<div class="vis"><img src="{img}" alt="" loading="lazy"><div class="band"><span class="tag">{c["tag"]}</span><span class="meta">{c["meta"]}</span></div></div>
<div class="cuerpo">
<h3>{c["titulo"]}</h3>
<div class="paso-ev"><span class="ico ico-p">{ICO_PROBLEMA}</span><div><h4>El problema</h4><p>{c["problema"]}</p></div></div>
<div class="paso-ev"><span class="ico ico-a">{ICO_ACCION}</span><div><h4>Lo que se hizo</h4><p>{c["hecho"]}</p></div></div>
<div class="paso-ev res"><span class="ico ico-r">{ICO_RESULTADO}</span><div><h4>Resultado</h4><p>{c["resultado"]}</p></div></div>
{link}
</div>
</article>"""

NARRATIVA = ("Las tecnologías representadas aportan más valor cuando las soluciones convencionales no son "
             "suficientes: los retos operacionales, de integridad y de riesgo requieren soluciones avanzadas "
             "que entregan resultados reales en problemas complejos.")

APPS_DEEPSENSE = [
    ("Limpieza mecánica y química",
     "DeepSense verifica qué tan efectiva es cada corrida de limpieza. Al analizar patrones de aceleración, presión y rotación a lo largo de la línea, destaca depósitos residuales, restricciones y zonas donde el pig no trabaja como se espera. Permite evitar el sobre-pigging, corregir el sub-pigging y ajustar tipo de pig, velocidad y secuencia corrida a corrida."),
    ("Monitoreo de tratamientos químicos",
     "DeepSense ofrece una vista objetiva de cómo los químicos interactúan con el ducto. Al correlacionar el comportamiento del pig con las condiciones internas, muestra si los tratamientos realmente están retirando depósitos, reduciendo la fricción y estabilizando la línea. Permite optimizar dosis, tiempo de contacto y reducir consumo innecesario de químicos."),
    ("Desplazamiento de líquidos",
     "Durante corridas de desplazamiento de líquidos, DeepSense rastrea presión y movimiento para revelar dónde se acumulan líquidos y cómo varía el movimiento del pig. Esta información ayuda a refinar las estrategias de desplazamiento, minimizar baches (slugs) y asegurar que las secciones objetivo queden barridas sin sobreesforzar el activo."),
    ("Chequeos posteriores a la limpieza",
     "Después de una campaña de limpieza, DeepSense confirma si la línea está realmente lista para inspección o reinicio. Al comparar la última corrida con perfiles anteriores, destaca restricciones remanentes, residuos o movimiento irregular del pig que pueden seguir siendo un riesgo para la operación de la ILI."),
    ("Monitoreo rutinario y análisis de tendencias",
     "Usar DeepSense en corridas periódicas construye un historial trazable de cómo se comporta el ducto en el tiempo. Las tendencias en presión, aceleración y perfiles de ΔP revelan cambios graduales en fricción, depósitos o geometría antes de que sean críticos. Permite planificación proactiva del mantenimiento y decisiones de integridad basadas en datos en lugar de intervenciones reactivas."),
    ("Mantenimiento planificado y no planificado",
     "Para intervenciones programadas y de emergencia, DeepSense identifica rápidamente cuellos de botella y comportamientos anómalos que pueden afectar el paso de herramientas o la eficiencia de limpieza. Con esta información se puede adaptar la selección de pig, los parámetros operativos y los planes de contingencia."),
    ("Mapeo de defectos físicos",
     "Al combinar datos de movimiento, rotación y presión, DeepSense señala ubicaciones donde el pig experimenta fuerzas o restricciones inusuales. Estas firmas suelen correlacionar con abolladuras (dents), ovalidades u otras anomalías físicas. Los mapas vectoriales de alta resolución resultantes ayudan a focalizar la ILI de seguimiento y las verificaciones de campo exactamente donde se necesitan."),
]

CSS = """:root{
  --brand-orange:#FF6600; --brand-black:#000000; --black:#0A0A0A; --graphite:#1F1F1F;
  --gray:#5C5C5C; --line:#E7E5E1; --paper:#F5F4F2; --bg:#FFFFFF; --text:#1A1A1A;
  --accent:var(--brand-orange); --accent-ink:#B24700; --red-anot:#C62828;
  --font-head:"Roboto Condensed","Arial Narrow",sans-serif;
  --font-sans:"Roboto",system-ui,sans-serif;
  --font-mono:"Roboto Mono",ui-monospace,monospace;
  --step-0:clamp(1rem,.9rem + .3vw,1.375rem);
  --step-1:clamp(1.25rem,1.1rem + .6vw,1.875rem);
  --step-2:clamp(1.6rem,1.3rem + 1.2vw,2.75rem);
  --step-3:clamp(2rem,1.4rem + 2.6vw,4.25rem);
  --space-1:8px; --space-2:16px; --space-3:24px; --space-4:40px; --space-5:64px; --space-6:96px;
  --radius:6px; --fast:200ms; --slow:600ms; --ease:cubic-bezier(.2,.7,.2,1);
}
*{box-sizing:border-box} html{scroll-behavior:smooth}
body{margin:0;font-family:var(--font-sans);font-size:var(--step-0);color:var(--text);background:var(--bg);line-height:1.55}
img{max-width:100%;height:auto}
a{color:var(--accent-ink)}
h1,h2,h3,.menu a,.btn{font-family:var(--font-head)}
h1{font-size:var(--step-3);line-height:1.08;margin:0 0 var(--space-2);font-weight:700}
h2{font-size:var(--step-2);line-height:1.15;margin:0 0 var(--space-2);font-weight:700}
h3{font-size:var(--step-1);margin:0 0 var(--space-1);font-weight:700}
.contenedor{max-width:1200px;margin:0 auto;padding:0 var(--space-3)}
section{padding:var(--space-6) 0}
.seccion-oscura{background:var(--black);color:var(--paper)}
.seccion-oscura h2,.seccion-oscura h3{color:var(--paper)}
.seccion-paper{background:var(--paper)}
.etiqueta{display:inline-block;font-family:var(--font-mono);font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:var(--accent-ink);border:1px solid var(--accent-ink);border-radius:var(--radius);padding:2px 10px;margin-bottom:var(--space-2)}
.seccion-oscura .etiqueta{color:var(--brand-orange);border-color:var(--brand-orange)}
.en-revision{font-weight:700}
.fuente{font-family:var(--font-mono);font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:var(--gray)}
/* header */
.cabecera{position:sticky;top:0;z-index:50;background:var(--bg);border-bottom:1px solid var(--line)}
.cabecera .contenedor{display:flex;align-items:center;gap:var(--space-3);min-height:64px}
.cabecera img{height:40px;width:auto;display:block}
.menu{margin-left:auto;display:flex;align-items:center;gap:var(--space-2);list-style:none;padding:0}
.menu a{color:var(--text);text-decoration:none;font-weight:700;font-size:.95rem;padding:10px 8px;border-bottom:3px solid transparent;border-radius:var(--radius) var(--radius) 0 0;transition:background var(--fast),color var(--fast),border-color var(--fast)}
.menu a:hover,.menu a:focus{background:var(--paper);border-bottom-color:var(--brand-orange);color:var(--accent-ink)}
.menu a[aria-current="page"]{border-bottom-color:var(--brand-orange);color:var(--accent-ink)}
.btn{display:inline-block;background:var(--brand-orange);color:var(--brand-black);font-weight:700;text-decoration:none;border:none;border-radius:var(--radius);padding:12px 22px;min-height:44px;font-size:1rem;cursor:pointer;transition:transform var(--fast) var(--ease),box-shadow var(--fast) var(--ease),filter var(--fast)}
.btn:hover,.btn:focus{filter:brightness(1.06);transform:translateY(-2px) scale(1.02);box-shadow:0 10px 22px rgba(255,102,0,.35)}
.btn:active{transform:none;box-shadow:none}
.btn-sec{display:inline-block;background:transparent;color:var(--text);font-family:var(--font-head);font-weight:700;text-decoration:none;border:2px solid var(--graphite);border-radius:var(--radius);padding:10px 20px;min-height:44px;font-size:1rem;cursor:pointer;transition:transform var(--fast) var(--ease),border-color var(--fast),color var(--fast),background var(--fast)}
.btn-sec:hover,.btn-sec:focus{border-color:var(--brand-orange);color:var(--accent-ink);background:var(--bg);transform:translateY(-2px);box-shadow:0 8px 18px rgba(10,10,10,.08)}
.hamburguesa{margin-left:auto;display:none;background:none;border:2px solid var(--line);border-radius:var(--radius);width:44px;height:44px;cursor:pointer}
.hamburguesa span{display:block;width:20px;height:2px;background:var(--text);margin:4px auto}
@media (max-width:900px){
  .menu{position:absolute;top:64px;left:0;right:0;background:var(--bg);flex-direction:column;align-items:stretch;gap:0;border-bottom:1px solid var(--line);display:none;padding:var(--space-2)}
  .menu.abierto{display:flex}
  .menu a{padding:12px 8px;border-bottom:1px solid var(--line)}
  .hamburguesa{display:block}
  .menu .btn{margin:var(--space-2) 8px}
}
/* hero claro */
.hero{background:var(--paper);padding:var(--space-6) 0 var(--space-5)}
.hero .sobre{font-family:var(--font-mono);color:var(--accent-ink);letter-spacing:.12em;text-transform:uppercase;font-size:.8rem;margin:0 0 8px}
.hero .lead{max-width:62ch}
.ducto-figura{margin:var(--space-4) 0 0;border:1px solid var(--line);border-radius:var(--radius);background:var(--bg);padding:var(--space-3)}
.ducto-figura svg{width:100%;height:auto;display:block}
.ducto-pie{display:flex;justify-content:space-between;align-items:center;gap:var(--space-2);margin-top:var(--space-2);color:var(--gray);font-family:var(--font-mono);font-size:.78rem}
.ducto-pie button{background:none;border:1px solid var(--gray);color:var(--text);border-radius:var(--radius);padding:6px 12px;cursor:pointer;font-family:var(--font-mono);font-size:.78rem;transition:border-color var(--fast),color var(--fast)}
.ducto-pie button:hover{border-color:var(--brand-orange);color:var(--accent-ink)}
.tuberia{stroke:var(--graphite);stroke-width:3;fill:none}
.deposito{stroke:var(--brand-orange);stroke-width:4;fill:none;stroke-dasharray:6 10;animation:limpiar 9s linear infinite}
.herramienta{fill:var(--brand-orange);animation:recorrer 9s var(--ease) infinite}
@keyframes recorrer{0%{transform:translateX(0)}55%{transform:translateX(420px)}100%{transform:translateX(420px)}}
@keyframes limpiar{0%,45%{opacity:1}70%,100%{opacity:0}}
.pausa .deposito,.pausa .herramienta{animation-play-state:paused}
@media (prefers-reduced-motion:reduce){
  .deposito,.herramienta{animation:none;opacity:1}
  .herramienta{transform:translateX(420px)}
  html{scroll-behavior:auto}
}
/* tarjetas */
.rejilla{display:grid;gap:var(--space-3);grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}
.tarjeta{background:var(--bg);border:1px solid var(--line);border-radius:var(--radius);padding:var(--space-3);display:flex;flex-direction:column;gap:var(--space-1);transition:transform var(--fast) var(--ease),box-shadow var(--fast) var(--ease),border-color var(--fast)}
.tarjeta:hover{transform:translateY(-5px);box-shadow:0 14px 30px rgba(10,10,10,.10);border-color:var(--brand-orange)}
.seccion-oscura .tarjeta{background:var(--graphite);border-color:var(--graphite)}
.seccion-oscura .tarjeta:hover{box-shadow:0 14px 30px rgba(0,0,0,.45);border-color:var(--brand-orange)}
.tarjeta p{margin:0;color:var(--gray)}
.seccion-oscura .tarjeta p{color:var(--paper)}
.tarjeta .pais{font-family:var(--font-mono);font-size:.78rem;color:var(--accent-ink);letter-spacing:.08em;text-transform:uppercase}
.seccion-oscura .tarjeta .pais{color:var(--brand-orange)}
.tarjeta a{font-weight:700}
/* tarjeta con foto */
.tarjeta.foto{padding:0;gap:0;overflow:hidden}
.tarjeta.foto .tarjeta-img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;transition:transform .5s var(--ease)}
.tarjeta.foto:hover .tarjeta-img{transform:scale(1.05)}
.tarjeta.foto .cuerpo{padding:var(--space-3);display:flex;flex-direction:column;gap:var(--space-1);flex:1}
.tarjeta.foto .cuerpo p{flex:1}
/* chevrons K */
.chevrons{display:flex;gap:6px;margin:var(--space-3) 0}
.chevrons i{width:14px;height:14px;border-right:4px solid var(--brand-orange);border-top:4px solid var(--brand-orange);transform:rotate(45deg);opacity:.35;animation:chev 2.4s var(--ease) infinite}
.chevrons i:nth-child(2){animation-delay:.3s}
.chevrons i:nth-child(3){animation-delay:.6s}
@keyframes chev{0%,100%{opacity:.3}50%{opacity:1}}
@media (prefers-reduced-motion:reduce){.chevrons i{animation:none;opacity:1}}
/* pasos */
.pasos{list-style:none;margin:var(--space-3) 0 0;padding:0;counter-reset:paso}
.pasos li{counter-increment:paso;position:relative;padding:var(--space-2) var(--space-2) var(--space-2) 64px;border-left:3px solid var(--graphite);margin-left:12px}
.pasos li::before{content:counter(paso,decimal-leading-zero);position:absolute;left:-24px;top:var(--space-2);width:44px;height:44px;border-radius:50%;background:var(--brand-orange);color:var(--brand-black);font-family:var(--font-mono);display:flex;align-items:center;justify-content:center;font-weight:700;transition:transform var(--fast) var(--ease)}
.pasos li:hover::before{transform:scale(1.1)}
.pasos strong{display:block;font-family:var(--font-head);font-size:var(--step-1)}
/* chips */
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:var(--space-2) 0 0}
.chips li{font-family:var(--font-mono);font-size:.82rem;border:1px solid var(--line);border-radius:var(--radius);padding:4px 10px;background:var(--paper);transition:transform var(--fast) var(--ease),border-color var(--fast)}
.chips li:hover{transform:translateY(-2px);border-color:var(--brand-orange)}
.chips li a{text-decoration:none}
.seccion-oscura .chips li{background:var(--graphite);border-color:var(--graphite);color:var(--paper)}
/* tablas */
.tabla-scroll{overflow-x:auto;border:1px solid var(--line);border-radius:var(--radius)}
table{border-collapse:collapse;width:100%;min-width:640px;background:var(--bg)}
th,td{text-align:left;padding:12px 14px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-family:var(--font-head);background:var(--paper)}
.seccion-oscura table{background:var(--graphite);color:var(--paper)}
.seccion-oscura th{background:var(--black)}
/* selector modulos */
.modulos{display:grid;gap:var(--space-2);grid-template-columns:repeat(auto-fit,minmax(260px,1fr));margin:var(--space-3) 0}
.modulo{display:flex;gap:var(--space-2);align-items:flex-start;border:2px solid var(--graphite);border-radius:var(--radius);padding:var(--space-2);cursor:pointer;background:var(--graphite);transition:transform var(--fast) var(--ease),border-color var(--fast),box-shadow var(--fast)}
.modulo:hover{transform:translateY(-3px);border-color:var(--brand-orange);box-shadow:0 10px 22px rgba(0,0,0,.35)}
.modulo input{width:22px;height:22px;accent-color:var(--brand-orange);margin-top:2px;flex:none}
.modulo strong{display:block;font-family:var(--font-head)}
.modulo span{color:var(--gray);font-size:.85rem;font-family:var(--font-mono)}
.modulo:has(input:checked){border-color:var(--brand-orange)}
/* casos */
.caso{border-left:4px solid var(--brand-orange);padding-left:var(--space-3);transition:transform var(--fast) var(--ease)}
.caso:hover{transform:translateX(6px)}
.caso .rotulo{font-family:var(--font-mono);font-size:.78rem;color:var(--accent-ink);text-transform:uppercase;letter-spacing:.08em}
.seccion-oscura .caso .rotulo{color:var(--brand-orange)}
.caso .resultado{font-family:var(--font-mono);color:var(--accent-ink)}
.seccion-oscura .caso .resultado{color:var(--brand-orange)}
/* casos detallados */
.lista-casos{display:grid;gap:var(--space-3)}
.caso-detalle{border:1px solid var(--line);border-left:6px solid var(--brand-orange);border-radius:var(--radius);padding:var(--space-3);background:var(--bg);transition:transform var(--fast) var(--ease),box-shadow var(--fast) var(--ease)}
.caso-detalle:hover{transform:translateY(-3px);box-shadow:0 12px 26px rgba(10,10,10,.08)}
.caso-detalle .etiqueta{margin-bottom:6px}
.caso-cab h3{margin:2px 0 4px;font-size:var(--step-1)}
.caso-cab p{margin:0}
.caso-cuerpo{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--space-3);margin-top:var(--space-2)}
.caso-cuerpo h4{font-family:var(--font-mono);font-size:.75rem;text-transform:uppercase;letter-spacing:.08em;color:var(--accent-ink);margin:0 0 6px}
.caso-cuerpo p{margin:0}
.caso-cuerpo .resultado{font-family:var(--font-mono);color:var(--accent-ink)}
.caso-detalle > p.nota{margin:var(--space-2) 0 0}
@media (max-width:900px){.caso-cuerpo{grid-template-columns:1fr;gap:var(--space-2)}}
/* flujo problema -> solución -> tecnología */
.flujo{display:grid;gap:var(--space-2);margin:var(--space-3) 0}
.flujo-paso{display:grid;grid-template-columns:44px 1fr;gap:var(--space-2);align-items:start;border:1px solid var(--line);border-left:5px solid var(--brand-orange);border-radius:var(--radius);background:var(--bg);padding:var(--space-2) var(--space-3)}
.flujo-paso .num{font-family:var(--font-mono);font-weight:700;color:var(--accent-ink);font-size:1.1rem}
.flujo-paso h3{margin:0 0 4px;font-size:var(--step-1)}
.flujo-paso p{margin:0;color:var(--gray)}
.flujo-flecha{justify-self:center;color:var(--brand-orange);font-size:1.4rem;line-height:1}
/* tarjeta de tecnología enlazada */
.tech-enlace{display:flex;flex-direction:column;gap:6px;border:1px solid var(--line);border-radius:var(--radius);background:var(--bg);padding:var(--space-3);text-decoration:none;transition:transform var(--fast) var(--ease),box-shadow var(--fast) var(--ease),border-color var(--fast)}
.tech-enlace:hover,.tech-enlace:focus{transform:translateY(-4px);box-shadow:0 12px 26px rgba(10,10,10,.10);border-color:var(--brand-orange)}
.tech-enlace .pais{font-family:var(--font-mono);font-size:.78rem;color:var(--accent-ink);letter-spacing:.08em;text-transform:uppercase}
.tech-enlace strong{font-family:var(--font-head);font-size:var(--step-1);color:var(--text)}
.tech-enlace span.desc{color:var(--gray)}
.tech-enlace .ir{font-weight:700;color:var(--accent-ink)}
/* casos como evidencia (banda imagen + línea de tiempo con iconos) */
.casos-ev{display:flex;flex-direction:column;gap:var(--space-4)}
.caso-ev{display:grid;grid-template-columns:280px 1fr;border:1px solid var(--line);border-radius:var(--radius);background:var(--bg);overflow:hidden;transition:box-shadow var(--fast) var(--ease)}
.caso-ev:hover{box-shadow:0 14px 34px rgba(10,10,10,.10)}
.caso-ev .vis{position:relative;min-height:240px;background:var(--paper)}
.caso-ev .vis img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.caso-ev .vis .band{position:absolute;left:0;right:0;bottom:0;display:flex;flex-direction:column;gap:4px;padding:14px 16px 12px;background:linear-gradient(transparent,rgba(8,8,8,.82));color:#fff}
.caso-ev .vis .tag{font-family:var(--font-mono);font-size:.72rem;text-transform:uppercase;letter-spacing:.08em;color:#ffb27a}
.caso-ev .vis .meta{font-family:var(--font-mono);font-size:.74rem;color:rgba(255,255,255,.85)}
.caso-ev .cuerpo{padding:var(--space-4);display:flex;flex-direction:column;gap:var(--space-3)}
.caso-ev .cuerpo h3{margin:0;font-size:var(--step-2);line-height:1.25}
.paso-ev{display:grid;grid-template-columns:44px 1fr;gap:var(--space-2);align-items:start}
.paso-ev .ico{width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;border:2px solid var(--line);color:var(--gray)}
.paso-ev .ico svg{width:22px;height:22px}
.paso-ev .ico-p{border-color:#e8890c;color:#e8890c}
.paso-ev .ico-a{border-color:var(--brand-orange);color:var(--brand-orange)}
.paso-ev.res{background:var(--paper);border-radius:var(--radius);padding:var(--space-2)}
.paso-ev.res .ico-r{border-color:#1f9d55;color:#1f9d55;background:#fff}
.paso-ev h4{font-family:var(--font-mono);font-size:.72rem;text-transform:uppercase;letter-spacing:.08em;color:var(--accent-ink);margin:2px 0 6px}
.paso-ev p{margin:0}
.caso-link{align-self:flex-start;display:inline-flex;align-items:center;gap:8px}
.caso-link svg{width:18px;height:18px}
@media (max-width:900px){.flujo-paso{grid-template-columns:1fr}.flujo-flecha{display:none}
.caso-ev{grid-template-columns:1fr}
.caso-ev .vis{min-height:180px}}
/* pestañas */
.pestanas{display:flex;gap:8px;margin:var(--space-3) 0 var(--space-2)}
.pestanas button{font-family:var(--font-head);font-weight:700;font-size:1rem;background:none;border:2px solid var(--line);border-radius:var(--radius);padding:10px 20px;cursor:pointer;min-height:44px;transition:border-color var(--fast),color var(--fast),background var(--fast)}
.pestanas button:hover{border-color:var(--brand-orange)}
.pestanas button[aria-selected="true"]{border-color:var(--brand-orange);color:var(--accent-ink);background:var(--paper)}
.panel[hidden]{display:none}
/* formulario */
form{display:grid;gap:var(--space-2);max-width:720px}
label{font-weight:500;display:block}
input,select,textarea{width:100%;font:inherit;padding:12px;border:1px solid var(--gray);border-radius:var(--radius);background:var(--bg);color:var(--text);transition:border-color var(--fast),box-shadow var(--fast)}
input:focus,select:focus,textarea:focus{outline:3px solid var(--brand-orange);outline-offset:1px}
input:hover,select:hover,textarea:hover{border-color:var(--graphite)}
.campo-error{color:var(--red-anot);font-size:.85rem;min-height:1.2em}
.aviso-exito{border:2px solid var(--brand-orange);border-radius:var(--radius);padding:var(--space-3);background:var(--paper)}
.honeypot{position:absolute;left:-9999px}
/* reveal */
.revelar{opacity:0;transform:translateY(18px);transition:opacity var(--slow) var(--ease),transform var(--slow) var(--ease)}
.revelar.visible{opacity:1;transform:none}
/* hover sobre elementos revelados (mayor especificidad) */
.revelar.visible.tarjeta:hover{transform:translateY(-5px)}
.revelar.visible.caso:hover{transform:translateX(6px)}
@media (prefers-reduced-motion:reduce){.revelar{opacity:1;transform:none;transition:none}}
/* media */
.media{margin:var(--space-3) 0 0;border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;background:var(--bg)}
.media img{display:block;width:100%;height:auto}
.media figcaption{font-family:var(--font-mono);font-size:.75rem;color:var(--gray);padding:8px 12px;border-top:1px solid var(--line)}
.media-video{position:relative}
.media-video .video-clic{border:0;border-radius:0}
.tech-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:var(--space-4);align-items:start}
@media (max-width:900px){.tech-grid{grid-template-columns:1fr}}
.tagline{font-family:var(--font-head);font-size:var(--step-1);font-weight:700;color:var(--accent-ink);margin:0 0 var(--space-2)}
/* video clic */
.video-clic{position:relative;border-radius:var(--radius);overflow:hidden;border:1px solid var(--graphite);background:var(--graphite);aspect-ratio:16/9;width:100%;cursor:pointer;display:block;padding:0;transition:box-shadow var(--fast) var(--ease),transform var(--fast) var(--ease)}
.video-clic:hover{box-shadow:0 12px 26px rgba(10,10,10,.22);transform:translateY(-2px)}
.video-clic img{width:100%;height:100%;object-fit:cover;opacity:.88;transition:transform .5s var(--ease),opacity var(--fast)}
.video-clic:hover img{transform:scale(1.05);opacity:1}
.video-clic span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:var(--paper);font-family:var(--font-head);font-weight:700;background:rgba(10,10,10,.35);padding:var(--space-2);text-align:center}
/* pie */
.pie{background:var(--black);color:var(--paper);padding:var(--space-5) 0 var(--space-3)}
.pie .columnas{display:grid;gap:var(--space-4);grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}
.pie img{height:56px;width:auto}
.pie a{color:var(--paper)}
.pie ul{list-style:none;padding:0;margin:var(--space-1) 0 0}
.pie li{margin:6px 0}
.pie a:hover{color:var(--brand-orange)}
.pie .legal{border-top:1px solid var(--graphite);margin-top:var(--space-4);padding-top:var(--space-2);color:var(--gray);font-size:.85rem}
.nota{color:var(--gray);font-size:.9rem}
.mt24{margin-top:24px}
"""

FONTS_CSS = """@font-face{font-family:'Roboto';font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/Roboto.woff2) format('woff2')}
@font-face{font-family:'Roboto Condensed';font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/RobotoCondensed.woff2) format('woff2')}
@font-face{font-family:'Roboto Mono';font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/RobotoMono.woff2) format('woff2')}
"""

JS = """(function(){
  var b=document.querySelector('.hamburguesa'),m=document.querySelector('.menu');
  if(b&&m){b.addEventListener('click',function(){var a=m.classList.toggle('abierto');b.setAttribute('aria-expanded',a);});}
  document.querySelectorAll('.pestanas').forEach(function(g){
    g.querySelectorAll('button').forEach(function(btn){
      btn.addEventListener('click',function(){
        g.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-selected',x===btn);});
        var p=btn.closest('section,div').parentElement;
        p.querySelectorAll('.panel').forEach(function(x){x.hidden=(x.id!==btn.getAttribute('aria-controls'));});
      });
    });
  });
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('visible');io.unobserve(e.target);}});},{threshold:.15});
  document.querySelectorAll('.revelar').forEach(function(x){io.observe(x);});
  var pausa=document.querySelector('.pausa-btn');
  if(pausa){pausa.addEventListener('click',function(){var f=document.querySelector('.ducto-figura');f.classList.toggle('pausa');pausa.textContent=f.classList.contains('pausa')?'Reanudar animación':'Pausar animación';});}
  function hidratar(v){
    if(v.getAttribute('data-hydrated'))return;
    v.setAttribute('data-hydrated','1');
    var id=v.getAttribute('data-video');
    var f=document.createElement('iframe');
    f.src='https://www.youtube-nocookie.com/embed/'+id+'?rel=0';
    f.title='Video oficial del fabricante';
    f.setAttribute('allowfullscreen','');
    f.setAttribute('loading','lazy');
    f.setAttribute('allow','accelerometer; encrypted-media; gyroscope; picture-in-picture');
    f.style.position='absolute';f.style.inset='0';f.style.width='100%';f.style.height='100%';f.style.border='0';
    var cap=v.querySelector('span');if(cap)cap.hidden=true;
    v.appendChild(f);
  }
  function hidratarVideos(){
    var vs=document.querySelectorAll('.video-clic');
    if(!('IntersectionObserver' in window)){vs.forEach(hidratar);return;}
    var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){hidratar(e.target);io2.unobserve(e.target);}});},{rootMargin:'200px'});
    vs.forEach(function(v){io2.observe(v);});
  }
  if(document.readyState==='complete'){setTimeout(hidratarVideos,300);}
  else{window.addEventListener('load',function(){setTimeout(hidratarVideos,300);});}
  var q=new URLSearchParams(location.search);
  var inter=q.get('interest');
  if(inter){var sel=document.querySelector('select[name=interest]');if(sel)sel.value=inter;}
  var mods=q.get('modulos');
  if(mods){mods.split(',').forEach(function(id){var c=document.querySelector('input[name=modulos][value="'+id+'"]');if(c)c.checked=true;});}
  var f=document.querySelector('form#lead');
  if(f){f.addEventListener('submit',function(ev){
    ev.preventDefault();
    var ok=true;
    f.querySelectorAll('[required]').forEach(function(c){
      var e=document.getElementById('err-'+c.name)||c.parentElement.querySelector('.campo-error');
      var v=(c.value||'').trim();var mal=!v;
      if(c.name==='email'&&v&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]{2,}$/.test(v))mal=true;
      if(c.name==='message'&&v&&v.length<10)mal=true;
      if(c.name==='company'&&v&&v.length<2)mal=true;
      if(mal){ok=false;if(e)e.textContent='Campo obligatorio.';c.setAttribute('aria-invalid','true');}
      else{if(e)e.textContent='';c.removeAttribute('aria-invalid');}
    });
    var consent=f.querySelector('input[name=consent_data]');
    if(consent&&!consent.checked){ok=false;var ce=document.getElementById('err-consent_data');if(ce)ce.textContent='Debe autorizar el tratamiento de datos.';}
    if(!ok)return;
    var d=new FormData(f);var lineas=[];
    ['full_name','company','job_title','phone','country','interest','timeframe','email'].forEach(function(k){if(d.get(k))lineas.push(k+': '+d.get(k));});
    var mm=f.querySelectorAll('input[name=modulos]:checked');var ms=[];mm.forEach(function(x){ms.push(x.value);});
    if(ms.length)lineas.push('modulos: '+ms.join(', '));
    if(d.get('message'))lineas.push('mensaje: '+d.get('message'));
    var asunto='Solicitud de diagnóstico — '+(d.get('company')||'');
    var cuerpo=encodeURIComponent(lineas.join('\\n')+'\\n\\n(Enviado desde kpi-amsolutions.com)');
    window.location.href='mailto:__EMP__?subject='+encodeURIComponent(asunto)+'&body='+cuerpo;
    var ex=document.getElementById('exito');if(ex){ex.hidden=false;ex.scrollIntoView({behavior:'smooth',block:'center'});}
  });}
})();""".replace("__EMP__", EMP["correo"])

def head(title, desc, path, prefix):
    canon = "https://" + EMP["dominio"] + "/" + path
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="icon" href="{prefix}brand/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{prefix}brand/apple-touch-icon.png">
<link rel="stylesheet" href="{prefix}assets/fonts.css">
<link rel="stylesheet" href="{prefix}assets/kpi.css">
<noscript><style>.revelar{{opacity:1;transform:none}}</style></noscript>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"{EMP['razon']}","url":"https://{EMP['dominio']}","email":"{EMP['correo']}","telephone":"{EMP['tel']}","address":"{EMP['sede']}"}}</script>
</head>
<body>
"""

def header(active, prefix):
    links = ""
    for label, key, href in NAV:
        cur = ' aria-current="page"' if key == active else ""
        links += f'<li><a href="{prefix}{href}"{cur}>{label}</a></li>'
    return f"""<header class="cabecera">
<div class="contenedor">
<a href="{prefix}index.html" aria-label="KPI Asset Management Solutions — inicio"><img src="{LOGO_HEADER}" alt="KPi Asset Management Solutions"></a>
<button class="hamburguesa" aria-expanded="false" aria-label="Abrir menú"><span></span><span></span><span></span></button>
<ul class="menu" id="menu">{links}<li><a class="btn" href="{prefix}contacto/index.html">Solicitar diagnóstico</a></li></ul>
</div>
</header>
"""

def footer(prefix):
    nav = "".join(f'<li><a href="{prefix}{h}">{l}</a></li>' for l, k, h in NAV if k != "Inicio")
    return f"""<footer class="pie">
<div class="contenedor">
<div class="columnas">
<div>
<img src="{LOGO_FOOTER}" alt="KPi Asset Management Solutions">
<p class="nota">{EMP['razon']} · NIT {EMP['nit']}<br>{EMP['sede']}</p>
</div>
<div>
<h3>Sitio</h3>
<ul>{nav}</ul>
</div>
<div>
<h3>Contacto</h3>
<ul>
<li><a href="mailto:{EMP['correo']}">{EMP['correo']}</a></li>
<li><a href="tel:{EMP['tel'].replace(' ', '')}">{EMP['tel']}</a></li>
<li><a href="https://wa.me/{EMP['wa']}" rel="noopener">WhatsApp</a></li>
</ul>
</div>
</div>
<p class="legal">© 2026 {EMP['razon']}. Tecnología internacional representada con atención local en Colombia.</p>
</div>
</footer>
<script src="{prefix}assets/kpi.js"></script>
</body>
</html>
"""

def pagina(path, title, desc, active, body):
    prefix = "../" if path != "index.html" else ""
    out = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    html = head(title, desc, path, prefix) + header(active, prefix) + body + footer(prefix)
    with open(out, "w") as fh:
        fh.write(html)
    print("ok", path)

def video_btn(img, alt, vid, label):
    return (f'<button class="video-clic" type="button" data-video="{vid}" aria-label="{alt}">'
            f'<img src="{img}" alt="{alt}" loading="lazy"><span>{label}</span></button>')

# ---------- INDEX ----------
tech_cards = ""
tech_home = [
    ("Suiza", "RPC-Tec", "Limpieza configurada a la línea: tecnología Reinhart desde 1952, herramientas a medida de 2″ a 96″.",
     "images/rpc-hero.jpg", "Herramienta RPC-Tec en la trampa de lanzamiento — foto oficial", "tecnologias/index.html#rpc-tec"),
    ("Italia", "Sentris · DeepSense", "Verificación con datos: sensores sobre el pig, 200 Hz, ATEX Zona 2.",
     "images/sentris-deepsense.jpg", "DeepSense — Sentris", "tecnologias/index.html#deepsense"),
    ("Reino Unido", "Pipeline Innovations", "Pathfinder: pig de espuma que mide el diámetro interno con bajo riesgo de atascarse.",
     "images/pipeline-pathfinder.jpg", "Pathfinder — Pipeline Innovations", "tecnologias/index.html#pipeline-innovations"),
]
for pais, nombre, desc, img, alt, href in tech_home:
    tech_cards += f"""<article class="tarjeta foto revelar"><img class="tarjeta-img" src="{img}" alt="{alt}" loading="lazy"><div class="cuerpo"><span class="pais">{pais}</span><h3>{nombre}</h3><p>{desc}</p><a href="{href}">Ver tecnología</a></div></article>"""
# cuarta tarjeta: Integrity Products (foto oficial del drain plug)
tech_cards += """<article class="tarjeta foto revelar"><img class="tarjeta-img" src="images/integrity-render.jpg" alt="Render oficial: ducto aislado con tapón de drenaje" loading="lazy"><div class="cuerpo"><span class="pais">Canadá</span><h3>Integrity Products</h3><p>Puertos de inspección y mitigación de corrosión bajo aislamiento: tapones de drenaje, separadores, envolturas.</p><a href="tecnologias/index.html#integrity-products">Ver tecnología</a></div></article>"""

prob_cards = ""
for s in SOLUCIONES:
    prob_cards += f"""<article class="tarjeta revelar"><h3>{s['tarjeta']}</h3><p>{s['problema'].split('.')[0]}.</p><a href="soluciones/index.html#{s['slug']}">Ver el problema</a></article>"""

mod_cards = ""
for mid, nombre, firma in MODULOS:
    mod_cards += f"""<label class="modulo"><input type="checkbox" name="modulos" value="{mid}"><span><strong>{nombre}</strong><span>{firma}</span></span></label>"""

pasos_html = "".join(f"<li><strong>{p.capitalize()}</strong></li>" for p in ["diagnosticar", "limpiar", "verificar", "proteger", "dar seguimiento"])

casos_home = caso_detalle(CASOS_DET[0]) + caso_detalle(CASOS_DET[7]) + caso_detalle(CASOS_DET[10])

body = f"""<section class="hero">
<div class="contenedor">
<p class="sobre">KPI Asset Management Solutions · Colombia</p>
<p class="sobre">Asset Integrity &amp; Operational Intelligence</p>
<h1>Gestión integral y digital de la integridad de activos e infraestructura industrial</h1>
<p class="lead"><span class="en-revision">En revisión:</span> Soluciones especializadas para verificar, limpiar y monitorear ductos y para proteger activos contra la corrosión bajo aislamiento, con tecnología internacional y atención local.</p>
<p><a class="btn" href="contacto/index.html">Solicitar diagnóstico técnico</a> &nbsp; <a class="btn-sec" href="soluciones/index.html">Ver soluciones</a></p>
<figure class="ducto-figura">
<svg viewBox="0 0 520 90" role="img" aria-label="Esquema ilustrativo: una herramienta recorre un ducto y deja la pared limpia">
<line class="tuberia" x1="20" y1="15" x2="500" y2="15"></line>
<line class="tuberia" x1="20" y1="75" x2="500" y2="75"></line>
<line class="tuberia" x1="20" y1="15" x2="20" y2="75"></line>
<line class="tuberia" x1="500" y1="15" x2="500" y2="75"></line>
<path class="deposito" d="M40 66 q10 -8 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0"></path>
<rect class="herramienta" x="30" y="24" width="46" height="42" rx="8"></rect>
</svg>
<figcaption class="ducto-pie"><span>Esquema ilustrativo · el paso interno, la limpieza y la verificación</span><button class="pausa-btn" type="button">Pausar animación</button></figcaption>
</figure>
</div>
</section>

<section class="seccion-paper">
<div class="contenedor">
<p class="chevrons" aria-hidden="true"><i></i><i></i><i></i></p>
<h2>Representamos tecnología de Suiza, Italia, Reino Unido y Canadá.</h2>
<p class="nota">{NARRATIVA}</p>
<div class="rejilla mt24">{tech_cards}</div>
</div>
</section>

<section>
<div class="contenedor">
<h2>¿Qué problema necesita resolver?</h2>
<div class="rejilla">{prob_cards}</div>
</div>
</section>

<section class="seccion-oscura" id="arme-su-solucion">
<div class="contenedor">
<h2>Arme su solución</h2>
<p>Marque los módulos que le interesan y solicite el diagnóstico: la solicitud llega armada.</p>
<div class="modulos">{mod_cards}</div>
<p><a class="btn" href="contacto/index.html?origen=modulos">Solicitar diagnóstico con estos módulos</a></p>
</div>
</section>

<section class="seccion-paper">
<div class="contenedor">
<h2><span class="en-revision">En revisión:</span> Cómo trabajamos</h2>
<ol class="pasos">{pasos_html}</ol>
</div>
</section>

<section>
<div class="contenedor">
<h2>Casos de estudio</h2>
<div class="lista-casos">{casos_home}</div>
<p class="mt24"><a href="experiencia/index.html">Ver todos los casos</a></p>
</div>
</section>

<section class="seccion-oscura">
<div class="contenedor">
<h2>Cuéntenos la condición de su activo.</h2>
<p><a class="btn" href="contacto/index.html">Solicitar diagnóstico técnico</a></p>
</div>
</section>
"""
pagina("index.html", "KPI Asset Management Solutions | Integridad de activos e infraestructura industrial", "Soluciones especializadas para verificar, limpiar y monitorear ductos y proteger activos contra la corrosión bajo aislamiento, con tecnología internacional y atención local en Colombia.", "Inicio", body)

# ---------- SOLUCIONES ----------
nav_int = "".join(f'<li><a href="#{s["slug"]}">{s["tarjeta"]}</a></li>' for s in SOLUCIONES)
abord_html = "".join(f"<li>{a.capitalize()}</li>" for a in ABORDAJE)
secs = ""
for i, s in enumerate(SOLUCIONES):
    chips = "".join(f"<li>{d}</li>" for d in s["datos"])
    techs = "".join(tech_enlace(t, "../") for t in s["techs"])
    secs += f"""<section class="{'seccion-paper' if i % 2 == 0 else ''}" id="{s['slug']}">
<div class="contenedor">
<p class="etiqueta">El problema</p>
<h2>{s['tarjeta']}</h2>
<div class="flujo">
<div class="flujo-paso"><span class="num">01</span><div><h3>El problema</h3><p>{s['problema']}</p></div></div>
<span class="flujo-flecha" aria-hidden="true">↓</span>
<div class="flujo-paso"><span class="num">02</span><div><h3>La solución que proponemos</h3><p>{s['h1']}.</p></div></div>
<span class="flujo-flecha" aria-hidden="true">↓</span>
<div class="flujo-paso"><span class="num">03</span><div><h3>Con esta tecnología</h3><div class="rejilla mt24">{techs}</div></div></div>
</div>
<h3 class="mt24">Datos que necesitamos para el diagnóstico</h3>
<ul class="chips">{chips}</ul>
<p class="mt24"><a class="btn" href="../contacto/index.html?interest={s['interest']}">Solicitar diagnóstico para este problema</a></p>
</div>
</section>"""
body = f"""<section class="hero">
<div class="contenedor">
<p class="sobre">Soluciones</p>
<h1>Empecemos por su problema</h1>
<p class="lead">Identifíquelo, vea la solución que le proponemos y la tecnología representada que la resuelve. Podemos combinar tecnologías de varios fabricantes en una solución a la medida.</p>
<ul class="chips">{nav_int}</ul>
</div>
</section>
<section class="seccion-paper">
<div class="contenedor">
<h2>Cómo trabajamos cada problema</h2>
<ol class="pasos">{abord_html}</ol>
</div>
</section>
{secs}
<section class="seccion-oscura">
<div class="contenedor">
<h2>¿Su problema requiere más de una tecnología?</h2>
<p>Armamos soluciones a la medida que combinan la tecnología de los fabricantes que representamos: verificar, limpiar, medir y proteger en una sola intervención.</p>
<p><a class="btn" href="../contacto/index.html?origen=combinada">Conversar sobre una solución combinada</a></p>
</div>
</section>"""
pagina("soluciones/index.html", "Soluciones | polvo negro, parafina, preparación ILI y CUI | KPI", "Verificación del paso interno, remoción de polvo negro, parafina e incrustaciones, alistamiento para ILI, verificación de limpieza con datos y mitigación de corrosión bajo aislamiento.", "Soluciones", body)

# ---------- TECNOLOGIAS ----------
apps_html = "".join(f"""<article class="tarjeta revelar"><h3>{t}</h3><p>{d}</p></article>""" for t, d in APPS_DEEPSENSE)
spec_sentris = [
    ("Entrega del informe", "Hasta 12 horas"), ("Tasa de datos", "Hasta 200 medidas por segundo"),
    ("Rango operativo", "60 °C – 130 bar"), ("Reducción de corridas de pig", "−46 %"),
    ("Reducción de frecuencia de pigging", "−66 %"),
]
spec_rows_s = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in spec_sentris)
spec_path = [
    ("Tamaños de herramienta", "Para diámetros de ducto de 4″ a 26″"),
    ("Cuerpo del pig", "Espuma de poliuretano de densidad media"),
    ("Presión operativa", "100 bar estándar"),
    ("Sensores de calibración", "8 a 24 sensores independientes según el tamaño (8 en tamaños menores)"),
    ("Sensores de orientación", "Rol (posición de reloj), inclinación (tilt) y rumbo (heading)"),
    ("Paso de restricciones de diámetro", "Restricciones circunferenciales mayores al 30 % (20 % para la herramienta de 4″)"),
    ("Paso de curvas", "Radio de curvatura menor a 1D"),
    ("Temperatura operativa", "0 °C a 50 °C"),
    ("Muestreo", "200 escaneos por segundo (un escaneo cada 5 mm a 1 m/s)"),
    ("Autonomía", "60 horas (batería simple) · 120 horas (doble)"),
    ("Descarga de datos", "USB a portátil o PC"),
    ("Informes", "Preliminar en 24 h · final en 7 días"),
]
spec_rows_p = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in spec_path)

body = f"""<section class="hero">
<div class="contenedor">
<p class="sobre">Tecnologías</p>
<h1>Tecnología internacional representada en Colombia</h1>
<p class="lead">{NARRATIVA}</p>
</div>
</section>

<section id="rpc-tec">
<div class="contenedor">
<p class="etiqueta">Suiza</p>
<h2>RPC-Tec</h2>
<div class="tech-grid">
<div>
<p>RPC-Tec (Reinhart Pipe Cleaning Technologies) desarrolla y fabrica en Suiza herramientas multi-operación propietarias, configuradas a la condición específica de cada línea. Tecnología Reinhart desde 1952; más de 70 años de desarrollo y fabricación in-house.</p>
<p>Herramientas a medida de 2″ a 96″ en acero, concreto, HDPE y otros materiales, para polvo negro, parafina, incrustaciones y arena.</p>
<h3>Segmentos</h3>
<ul>
<li><strong>Oleoductos:</strong> desparafinado, remoción de lodos y limpieza de corrosión.</li>
<li><strong>Gasoductos:</strong> limpieza previa a inspección, no metálica y mantenimiento.</li>
<li><strong>Minería:</strong> desincrustación y mantenimiento en líneas de pulpa.</li>
<li><strong>Industriales:</strong> limpieza no metálica a medida.</li>
<li><strong>Agua:</strong> desincrustación y flushing.</li>
</ul>
<h3>Ficha técnica</h3>
<div class="tabla-scroll"><table><thead><tr><th>Especificación</th><th>Dato</th></tr></thead><tbody>
<tr><td>Tecnología</td><td>Reinhart Cleaning Technology (RCT)</td></tr>
<tr><td>Tamaños de herramienta</td><td>2″ a 96″</td></tr>
<tr><td>Materiales de tubería</td><td>Acero, concreto, HDPE, fibra de vidrio (no metálica) y líneas con revestimiento</td></tr>
<tr><td>Fabricación</td><td>Taller propio (in-house) en Suiza · más de 70 años</td></tr>
<tr><td>Soluciones</td><td>Dewaxing, descaling, limpieza no metálica, pre-inspección y mantenimiento</td></tr>
</tbody></table></div>
<p><a href="https://rpc-tec.com/" rel="noopener" target="_blank">Sitio oficial de RPC-Tec ↗</a> · <a href="https://rhc-sa.ch/rhc/multimedia/videos.html" rel="noopener" target="_blank">Videos oficiales de Reinhart Hydrocleaning ↗</a></p>
</div>
<figure class="media tech-media">
{video_btn("../images/rpc-tec-rct.jpg", "Video oficial: ¿Qué es RCT?", "_KmOVGzKoog", "Reproducir video oficial · ¿Qué es RCT?")}
<figcaption>Video oficial de Reinhart Hydrocleaning SA (RCT).</figcaption>
</figure>
</div>
<div class="rejilla mt24">
<figure class="media tech-media">{video_btn("../images/rpc-tec-sludge.jpg", "Video oficial: limpieza de línea de lodos", "7o9I7a18bV0", "Limpieza de línea de lodos")}<figcaption>Video oficial · línea de lodos.</figcaption></figure>
<figure class="media tech-media">{video_btn("../images/rpc-tec-descaling.jpg", "Video oficial: RCT en desincrustación", "Hyl-1T9t0cg", "RCT en desincrustación")}<figcaption>Video oficial · desincrustación (descaling).</figcaption></figure>
<figure class="media tech-media">{video_btn("../images/rpc-tec-dewaxing.jpg", "Video oficial: RCT en desparafinado", "XSnIkZRudug", "RCT en desparafinado")}<figcaption>Video oficial · desparafinado (dewaxing).</figcaption></figure>
</div>
<figure class="media"><img src="../images/rpc-hero.jpg" alt="Herramienta RPC-Tec en la trampa de lanzamiento — foto oficial" loading="lazy"><figcaption>Foto oficial de RPC-Tec · herramienta multi-operación en la trampa de lanzamiento.</figcaption></figure>
<div class="rejilla mt24">
<figure class="media tech-media"><img src="../images/rpc-photo-dewaxing.jpg" alt="Pig RPC-Tec con parafina retirada — foto oficial" loading="lazy"><figcaption>Foto oficial · operación de desparafinado.</figcaption></figure>
<figure class="media tech-media"><img src="../images/rpc-photo-descaling.jpg" alt="Herramienta RPC-Tec en operación de desincrustación — foto oficial" loading="lazy"><figcaption>Foto oficial · operación de desincrustación.</figcaption></figure>
</div>
</div>
</section>

<section class="seccion-paper" id="deepsense">
<div class="contenedor">
<p class="etiqueta">Italia</p>
<h2>Sentris · DeepSense</h2>
<p class="tagline">Convierte lo invisible en información clara.</p>
<div class="tech-grid">
<div>
<p>DeepSense es un módulo de sensores miniaturizado que convierte el pigging estándar en una operación digital: mide datos de alta resolución, micro-vibraciones y comportamientos dinámicos detallados en poco tiempo, y transforma cada corrida en información operativa accionable.</p>
<p>Sentris es una empresa conjunta de Eniverse y DG Impianti Industriali para acelerar la adopción de e-splora™, la tecnología propietaria de Eni para la integridad digital de ductos.</p>
<h3>Límites y alcance</h3>
<ul><li>No reemplaza la inspección en línea (ILI).</li></ul>
<p><a href="https://sentristech.com/deepsense/" rel="noopener" target="_blank">Sitio oficial de Sentris · DeepSense ↗</a></p>
</div>
<figure class="media tech-media">
<img src="../images/sentris-modulo.jpg" alt="Esquema oficial del módulo de sensores DeepSense" loading="lazy">
<figcaption>Esquema oficial del módulo DeepSense · Sentris.</figcaption>
</figure>
</div>

<h3 class="mt24">Cómo funciona</h3>
<ol class="pasos">
<li><strong>Sensa</strong> Parámetros medidos: temperatura, presión, rotación de 3 ejes, aceleración/desaceleración y ΔP (diferencial frente–trasero). Frecuencia de medición: 200 Hz. Conforme ATEX Zona 2.</li>
<li><strong>Transfiere</strong> Descarga inalámbrica de datos; información preliminar inmediata; accesible en campo y a través de plataforma en línea dedicada.</li>
<li><strong>Entiende</strong> Identificación basada en datos de restricciones, desajustes, depósitos, estado de limpieza y comportamiento del pig; genera información accionable.</li>
</ol>

<h3 class="mt24">Aplicaciones del servicio DeepSense</h3>
<div class="rejilla">{apps_html}</div>

<h3 class="mt24">Ventajas Sentris</h3>
<div class="rejilla">
<article class="tarjeta revelar"><h3>Más control dentro del ducto</h3><p>KPIs basados en datos · ciclo de retroalimentación inmediato · mejor programación de ILI.</p></article>
<article class="tarjeta revelar"><h3>Reducción de costos</h3><p>Hasta 46 % menos corridas de pig · hasta 66 % menos frecuencia de pigging · ahorros multimillonarios según casos de estudio reales.</p></article>
<article class="tarjeta revelar"><h3>Simplicidad</h3><p>Instalación bolt-on · sin modificación del activo · mínimo equipamiento · 100 % compatible con procedimientos estándar.</p></article>
</div>

<h3 class="mt24">Especificaciones</h3>
<div class="tabla-scroll revelar"><table><thead><tr><th>Métrica</th><th>Valor</th></tr></thead><tbody>{spec_rows_s}</tbody></table></div>

<figure class="media media-video mt24">
{video_btn("../images/sentris-deepsense.jpg", "Video oficial de DeepSense", "2FAgkxBN-KA", "Reproducir video oficial · DeepSense")}
<figcaption>Video oficial de DeepSense · Sentris (YouTube).</figcaption>
</figure>
</div>
</section>

<section id="pipeline-innovations">
<div class="contenedor">
<p class="etiqueta">Reino Unido</p>
<h2>Pipeline Innovations · Pathfinder</h2>
<div class="tech-grid">
<div>
<p>Pathfinder® es un pig calibrador de espuma con alta flexibilidad mecánica, capaz de atravesar restricciones severas con mínimo riesgo de bloqueo o daño. Fue desarrollado para la evaluación inicial de ductos en operación antes del uso de pigs metálicos.</p>
<h3>Para qué líneas</h3>
<ul>
<li>Ductos nuevos y en operación que nunca han sido piggeados.</li>
<li>Ductos con daño por interferencia externa sin acceso para inspección externa.</li>
<li>Ductos en operación con niveles y distribuciones desconocidas de depósitos de parafina o incrustaciones.</li>
</ul>
<p>La información del tool se usa para identificar la ubicación y el tamaño de restricciones localizadas del diámetro interno, y permite decidir los tipos y configuraciones de pigs para limpiar o calibrar la línea.</p>
<p><a href="https://pipeline-innovations.com/products/pathfinder-foam-caliper-proving/" rel="noopener" target="_blank">Sitio oficial de Pipeline Innovations ↗</a> · <a href="https://pipeline-innovations.com/wp-content/uploads/2017/10/Pathfinder.pdf" rel="noopener" target="_blank">Descargar ficha técnica Pathfinder (PDF) ↗</a></p>
</div>
<figure class="media tech-media">
{video_btn("../images/pipeline-pathfinder.jpg", "Video oficial: detección y perfilado de abolladuras", "hnOdY3WFYUw", "Reproducir video oficial · Pathfinder")}
<figcaption>Video oficial · detección y perfilado de abolladuras (Pathfinder).</figcaption>
</figure>
</div>

<h3 class="mt24">Especificaciones (ficha técnica Pathfinder)</h3>
<div class="tabla-scroll revelar"><table><thead><tr><th>Dato técnico</th><th>Valor</th></tr></thead><tbody>{spec_rows_p}</tbody></table></div>
<p class="nota mt24">En ductos con depósitos de parafina o arena existe el riesgo de que el pig acumule residuos al frente; Pipeline Innovations desarrolló la versión High Bypass de Pathfinder con tubos de derivación que generan un chorro de alta velocidad desde el morro para evitar la formación de tapones.</p>
</div>
</section>

<section class="seccion-paper" id="integrity-products">
<div class="contenedor">
<p class="etiqueta">Canadá</p>
<h2>Integrity Products</h2>
<div class="tech-grid">
<div>
<p>Puertos de inspección; mitigación de corrosión bajo aislamiento (tapones de drenaje, separadores, envolturas); sellos y juntas; sistemas de aislamiento y accesorios.</p>
<h3>Drain Plug™ (tapón de drenaje)</h3>
<p>Diseñado para usarse con revestimiento estándar o no metálico y sellantes; proporciona protección contra la corrosión bajo aislamiento permitiendo que la humedad atrapada escape y creando una ruta de salida de humedad a través del aislamiento hasta la superficie del ducto.</p>
<ul>
<li>Fabricado en polifenileno sulfuro (PPS) ignífugo y no combustible.</li>
<li>Rango de temperatura: hasta 250 °C (482 °F).</li>
<li>Se instala en puntos bajos de tuberías, recipientes y equipos aislados.</li>
<li>API 583: los tapones de drenaje permiten el drenaje en sistemas de celda cerrada y abierta; el tamiz integrado evita la obstrucción (a diferencia de los agujeros de lloriqueo).</li>
<li>NORSOK M-001 4.2.5 sugiere drenaje en puntos bajos de estructuras, recipientes, equipos y sistemas de tubería aislados.</li>
</ul>
<p>Premios de innovación AMPP 2023 y 2025.</p>
<h3>Especificaciones · Drain Plug</h3>
<div class="tabla-scroll"><table><thead><tr><th>Especificación</th><th>Dato</th></tr></thead><tbody>
<tr><td>Material</td><td>Polifenileno sulfuro (PPS) ignífugo</td></tr>
<tr><td>Temperatura máxima de operación</td><td>250 °C (482 °F)</td></tr>
<tr><td>Longitud</td><td>152,4 mm (6″)</td></tr>
<tr><td>Diámetro</td><td>17 mm (43/64″)</td></tr>
<tr><td>Espesor de pared</td><td>0,75 mm (0,03″)</td></tr>
<tr><td>Estándares aplicables</td><td>API 583 · NORSOK M-001 4.2.5</td></tr>
</tbody></table></div>
<p><a href="https://integrity-products.com/" rel="noopener" target="_blank">Sitio oficial de Integrity Products ↗</a> · <a href="https://integrity-products.com/supports-downloads/product-videos/" rel="noopener" target="_blank">Videos de producto ↗</a></p>
</div>
<figure class="media tech-media">
<img src="../images/integrity-render.jpg" alt="Render oficial: ducto aislado con tapón de drenaje en el punto bajo" loading="lazy">
<figcaption>Render oficial · ducto aislado con tapón de drenaje en el punto bajo.</figcaption>
</figure>
</div>
<figure class="media media-video mt24">
{video_btn("../images/integrity-video.jpg", "Video oficial: Integrity Products Drain Plugs", "fWrII0wQ6pE", "Integrity Products · Drain Plugs")}
<figcaption>Video oficial de Integrity Products (YouTube).</figcaption>
</figure>
<div class="rejilla mt24">
<figure class="media tech-media"><img src="../images/integrity-photo.jpg" alt="Tapón de drenaje Integrity instalado bajo aislamiento — foto oficial" loading="lazy"><figcaption>Foto oficial · tapón de drenaje instalado bajo aislamiento.</figcaption></figure>
</div>
</div>
</div>
</section>"""
pagina("tecnologias/index.html", "Tecnologías representadas | RPC-Tec, Sentris, Integrity Products, Pipeline Innovations | KPI", "Cuatro tecnologías internacionales representadas en Colombia: limpieza configurada, verificación con datos, protección contra corrosión bajo aislamiento y verificación del paso interno.", "Tecnologías", body)

# ---------- CAPACIDADES ----------
rows = ""
for s in SOLUCIONES:
    techs = " · ".join(f'<a href="tecnologias/index.html#{TECHS[t]["anchor"]}">{TECHS[t]["nombre"]}</a>' for t in s["techs"])
    casos = " · ".join(f'<a href="experiencia/index.html#{a}">ver casos</a>' for a in s["casos"])
    rows += f"<tr><td>{s['tarjeta']}</td><td>{techs}</td><td>Diagnóstico y selección, suministro y acompañamiento en campo</td><td>{casos}</td></tr>"
body = f"""<section class="hero">
<div class="contenedor">
<p class="sobre">Capacidades</p>
<h1>Qué hace KPI en cada problema</h1>
<p class="lead">La matriz conecta el problema del activo con la tecnología que lo resuelve y los casos que la demuestran. Cada tecnología y cada caso llevan su enlace.</p>
</div>
</section>
<section>
<div class="contenedor">
<div class="tabla-scroll revelar">
<table>
<thead><tr><th>Problema</th><th>Tecnología que lo resuelve</th><th>Qué hace KPI</th><th>Casos relacionados</th></tr></thead>
<tbody>{rows}</tbody>
</table>
</div>
<h3 class="mt24">Qué hace KPI <span class="en-revision">(En revisión)</span></h3>
<ul class="chips"><li>diagnóstico y selección</li><li>suministro</li><li>acompañamiento en campo</li><li>alistamiento de herramientas autorizado</li><li>apoyo en obras</li></ul>
</div>
</section>"""
pagina("capacidades/index.html", "Capacidades | matriz problema × tecnología × papel de KPI | KPI", "Capacidades de KPI Asset Management Solutions: diagnóstico y selección, suministro, acompañamiento en campo y alistamiento de herramientas, con tecnología internacional representada.", "Capacidades", body)

# ---------- EXPERIENCIA ----------
grupos = [
    ("Casos RPC-Tec", "Herramientas a medida de limpieza de gasoductos", CASOS_DET[0:7], "rpc-tec"),
    ("Casos Sentris DeepSense", "Verificación de la limpieza con datos", CASOS_DET[7:10], "sentris"),
    ("Casos Pipeline Innovations", "Verificación del paso interno del pig", CASOS_DET[10:14], "pipeline"),
    ("Casos Integrity Products", "Mitigación de corrosión bajo aislamiento", CASOS_DET[14:17], "integrity"),
]
secs = ""
for i, (titulo, sub, cs, slug) in enumerate(grupos):
    cards = ""
    for c in cs:
        cards += caso_evidencia(c)
    secs += f"""<section class="{'seccion-paper' if i % 2 == 0 else ''}" id="{slug}">
<div class="contenedor">
<p class="etiqueta">Casos de estudio</p>
<h2>{titulo}</h2>
<p class="lead">{sub}</p>
<div class="casos-ev">{cards}</div>
</div>
</section>"""
body = f"""<section class="hero">
<div class="contenedor">
<p class="sobre">Casos de estudio</p>
<h1>Lo que la tecnología hizo en campo</h1>
<p class="lead">Cada caso se lee como una evidencia: el problema, lo que se hizo y el resultado, con la tecnología representada y el enlace al caso publicado por el fabricante.</p>
<ul class="chips">{''.join(f'<li><a href="#{g[3]}">{g[0]}</a></li>' for g in grupos)}</ul>
</div>
</section>
{secs}"""
pagina("experiencia/index.html", "Casos de estudio | limpieza de ductos, verificación con datos y CUI | KPI", "Casos de estudio publicados por los fabricantes: problema, lo que se hizo y resultado en limpieza de ductos, verificación con datos, paso interno y mitigación de corrosión bajo aislamiento.", "Experiencia", body)

# ---------- NOSOTROS ----------
body = """<section class="hero">
<div class="contenedor">
<p class="sobre">Nosotros</p>
<h1>Quiénes somos</h1>
<p class="lead"><span class="en-revision">En revisión:</span> KPI Asset Management Solutions SAS conecta a los operadores de la región con tecnología especializada para la integridad de sus activos. Definimos con usted el problema, seleccionamos la solución con el fabricante y acompañamos su aplicación.</p>
</div>
</section>
<section>
<div class="contenedor">
<div class="pestanas" role="tablist" aria-label="Misión y visión">
<button type="button" role="tab" aria-selected="true" aria-controls="panel-mision" id="tab-mision">Misión</button>
<button type="button" role="tab" aria-selected="false" aria-controls="panel-vision" id="tab-vision">Visión</button>
</div>
<div class="panel" id="panel-mision" role="tabpanel" aria-labelledby="tab-mision"><p>Contribuir a extender la vida útil de los activos de nuestros clientes, reducir sus riesgos y aumentar su confiabilidad, con soluciones especializadas, tecnología de las empresas internacionales que representamos y acompañamiento técnico cercano y riguroso.</p></div>
<div class="panel" id="panel-vision" role="tabpanel" aria-labelledby="tab-vision" hidden><p>En 2030, ser una empresa reconocida por sus clientes de Colombia y Venezuela por la excelencia en el servicio y en las soluciones para la integridad de sus activos.</p></div>
</div>
</section>"""
pagina("nosotros/index.html", "Nosotros | KPI Asset Management Solutions SAS", "KPI Asset Management Solutions SAS: misión y visión. Conectamos a los operadores de la región con tecnología especializada para la integridad de sus activos.", "Nosotros", body)

# ---------- RECURSOS ----------
rec = ""
for pais, nombre, enlace in [("Suiza", "RPC-Tec", "https://rpc-tec.com/"),
                             ("Italia", "Sentris · DeepSense", "https://sentristech.com/deepsense/"),
                             ("Reino Unido", "Pipeline Innovations", "https://pipeline-innovations.com/products/pathfinder-foam-caliper-proving/"),
                             ("Canadá", "Integrity Products", "https://integrity-products.com/")]:
    rec += f"""<article class="tarjeta revelar"><span class="pais">{pais}</span><h3>{nombre}</h3><p>Enlace oficial del fabricante.</p><a href="{enlace}" rel="noopener" target="_blank">Ir al sitio oficial ↗</a></article>"""
videos = f"""<div class="rejilla">
<figure class="media media-video">{video_btn("../images/rpc-tec-rct.jpg", "¿Qué es RCT?", "_KmOVGzKoog", "¿Qué es RCT? · Reinhart")}<figcaption>RCT — Reinhart Hydrocleaning SA.</figcaption></figure>
<figure class="media media-video">{video_btn("../images/rpc-tec-sludge.jpg", "Limpieza de línea de lodos", "7o9I7a18bV0", "Línea de lodos · RCT")}<figcaption>Limpieza de línea de lodos.</figcaption></figure>
<figure class="media media-video">{video_btn("../images/sentris-deepsense.jpg", "Video DeepSense", "2FAgkxBN-KA", "DeepSense · Sentris")}<figcaption>DeepSense · Sentris.</figcaption></figure>
<figure class="media media-video">{video_btn("../images/pipeline-pathfinder.jpg", "Video Pathfinder", "hnOdY3WFYUw", "Pathfinder · Pipeline Innovations")}<figcaption>Pathfinder · Pipeline Innovations.</figcaption></figure>
<figure class="media media-video">{video_btn("../images/integrity-video.jpg", "Video Integrity Products Drain Plugs", "fWrII0wQ6pE", "Drain Plugs · Integrity Products")}<figcaption>Drain Plugs · Integrity Products.</figcaption></figure>
</div>"""
body = f"""<section class="hero">
<div class="contenedor">
<p class="sobre">Recursos</p>
<h1>Recursos y enlaces oficiales</h1>
<p class="lead">Los sitios oficiales de los fabricantes que representamos. Para fichas técnicas y materiales de su activo, escríbanos: se entregan durante el diagnóstico.</p>
</div>
</section>
<section class="seccion-paper">
<div class="contenedor">
<div class="rejilla">{rec}</div>
<h2 class="mt24">Videos oficiales</h2>
{videos}
<p class="nota mt24"><a href="https://rhc-sa.ch/rhc/multimedia/videos.html" rel="noopener" target="_blank">Biblioteca de videos de Reinhart Hydrocleaning ↗</a> · <a href="https://integrity-products.com/supports-downloads/product-videos/" rel="noopener" target="_blank">Videos de producto de Integrity Products ↗</a></p>
<p class="mt24"><a class="btn" href="../contacto/index.html">Solicitar información técnica</a></p>
</div>
</section>"""
pagina("recursos/index.html", "Recursos | enlaces oficiales y videos de los fabricantes | KPI", "Enlaces oficiales y videos de RPC-Tec, Sentris, Integrity Products y Pipeline Innovations, los fabricantes que KPI representa en Colombia.", "Recursos", body)

# ---------- CONTACTO ----------
body = f"""<section class="hero">
<div class="contenedor">
<p class="sobre">Contacto</p>
<h1>Cuéntenos la condición de su activo</h1>
<p class="lead">Complete la solicitud y se la enviamos redactada a {EMP['correo']}. También puede escribirnos por WhatsApp al {EMP['tel']}.</p>
</div>
</section>
<section>
<div class="contenedor">
<form id="lead" novalidate>
<div><label for="full_name">Nombre completo *</label><input id="full_name" name="full_name" required maxlength="120"><p class="campo-error" id="err-full_name"></p></div>
<div><label for="email">Correo *</label><input id="email" name="email" type="email" required><p class="campo-error" id="err-email"></p></div>
<div><label for="company">Empresa *</label><input id="company" name="company" required minlength="2" maxlength="160"><p class="campo-error" id="err-company"></p></div>
<div><label for="job_title">Cargo</label><input id="job_title" name="job_title"></div>
<div><label for="phone">Teléfono</label><input id="phone" name="phone" type="tel"></div>
<div><label for="country">País</label><select id="country" name="country"><option value="CO" selected>Colombia</option><option value="VE">Venezuela</option><option value="EC">Ecuador</option><option value="PE">Perú</option><option value="BO">Bolivia</option><option value="OTRO">Otro</option></select></div>
<div><label for="interest">Interés</label><select id="interest" name="interest"><option value="otro">Otro</option><option value="geometria">Verificación del paso interno</option><option value="polvo_negro">Polvo negro</option><option value="depositos">Parafina, incrustaciones o arena</option><option value="ili">Preparación ILI</option><option value="monitoreo">Verificación de limpieza</option><option value="cui">Corrosión bajo aislamiento</option></select></div>
<div><label for="timeframe">Plazo</label><select id="timeframe" name="timeframe"><option value="explorando">Explorando</option><option value="inmediato">Inmediato</option><option value="3_meses">3 meses</option><option value="6_12_meses">6 a 12 meses</option></select></div>
<div><label for="message">Mensaje *</label><textarea id="message" name="message" required minlength="10" maxlength="3000" rows="5"></textarea><p class="campo-error" id="err-message"></p></div>
<div><label><input type="checkbox" name="consent_data" required> Autorizo el tratamiento de mis datos para responder esta solicitud. *</label><p class="campo-error" id="err-consent_data"></p></div>
<div class="honeypot" aria-hidden="true"><label for="website">Sitio web (no llenar)</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>
<p><button class="btn" type="submit">Enviar solicitud</button></p>
<div class="aviso-exito" id="exito" hidden><strong>Recibimos su solicitud.</strong> Su cliente de correo se abrirá con la solicitud redactada hacia {EMP['correo']}. Si prefiere, escríbanos por WhatsApp al {EMP['tel']}.</div>
</form>
<p class="nota mt24">{EMP['razon']} · NIT {EMP['nit']} · {EMP['sede']}</p>
</div>
</section>"""
pagina("contacto/index.html", "Contacto | Solicitar diagnóstico técnico | KPI", "Solicite diagnóstico técnico para la integridad de sus activos: formulario, WhatsApp y correo de KPI Asset Management Solutions en Bucaramanga, Colombia.", "Contacto", body)

# ---------- assets ----------
with open(SITE + "/assets/kpi.css", "w") as fh:
    fh.write(CSS)
with open(SITE + "/assets/fonts.css", "w") as fh:
    fh.write(FONTS_CSS)
with open(SITE + "/assets/kpi.js", "w") as fh:
    fh.write(JS)
print("assets ok")