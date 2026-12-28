# KPI AMS - Website

Cliente: KPI ASSET MANAGEMENT SOLUTIONS SAS (NIT 901845571-9) · comercialkpi@kpi-amsolutions.com
Sitio corporativo de la firma y portafolio de empresas representadas (Integrity Products, Sentris Tech / DeepSense, RPC-Tec Technology).

## Reglas de trabajo
- La verdad del cliente vive en `design/PRODUCT.md` (secciones del documento que entregue AI.banez). No inventar datos: lo que no este en el documento se marca `[POR CONFIRMAR]`.
- FASE 1 = 3 mockups descartables en `sketches/` (skill `sketch`), tres direcciones de diseno distintas de verdad (no tres colores). No se construye nada en `site/` hasta que AI.banez apruebe una direccion.
- FASE 2 = con la direccion aprobada: llenar `design/COMMIT-SHEET.md` (plantilla de la skill `auteur`), construir en `site/` con la skill `auteur` registro `build`, y al cerrar llenar `design/DESIGN.md`.
- Antes de tocar CSS: leer `design/COMMIT-SHEET.md` y `design/DESIGN.md` si existe. Una edicion que ignore DESIGN.md es regresion.
- Entregas: `node <skill auteur>/scripts/slopscan.mjs site` en exit 0, y capturas 390/768/1440 en `QA/shots/` revisadas.
- Todo el trabajo queda dentro de esta carpeta. Assets oficiales (logo, fotos) en `assets/`.
- Nada sale como entregable final sin: QA (Spock) + alineacion (Donna) + aprobacion de AI.banez.
