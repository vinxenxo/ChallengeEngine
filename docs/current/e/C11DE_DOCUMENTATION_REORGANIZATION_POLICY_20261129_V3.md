# C11-D / C11-E — política de reorganización documental V3

**Fecha:** 2026-11-29. **Estado:** política operativa de navegación y archivo; no concede autoridad de producto ni de release.

## Corrección forense de V1 y V2

El Plan V1 informó una referencia (`V228`) porque su escáner detenía la lectura del archivo después de la primera coincidencia (`break`). El recibo JSON podía contener más referencias, pero V1 no las contabilizaba. Por tanto, el resultado de V1 no era un inventario completo de referencias.

El Plan V2 eliminó V228 de la allowlist y enumeró correctamente todas las coincidencias restantes. Encontró cuatro referencias adicionales en el mismo recibo histórico de instalación QImage Recovery V6. No son cuatro archivos recibo nuevos ni cambios del checkout: son cuatro nombres de documentos que ya estaban mencionados en ese único recibo.

V1 y V2 solo ejecutaron `Plan`; ninguno movió documentos. No ejecutar `Apply` de V1 ni V2.

## Alcance V3

- 182 movimientos byte-preserving: 109 documentos antiguos de `docs/current/e/`, 62 prompts C11-E de raíz y 11 master prompts C11-E.
- 5 documentos retenidos en su ruta original por referencias del mismo recibo histórico: V228, Roadmap V133, First Prompt V123, Master Handover V33 y Next Window Start Prompt V233.
- Las cinco referencias se verifican por ruta, línea, literal, existencia y hash del recibo en el checkout vivo.
- El escaneo entrante enumera todas las coincidencias en todos los archivos de texto admitidos; no se detiene en la primera coincidencia de un archivo. Cualquier referencia a los 182 candidatos bloquea Plan/Apply.
- Los cinco documentos retenidos no forman parte de la allowlist. Aun así, se escanean sus contenidos para detectar referencias a cualquiera de los 182 documentos restantes.

## Referencias conservadas

Recibo: `artifacts/tests/c11e/e6_l4_attempt5_qimage_recovery_v6_package_closure_v1_install/QIMGCLSV1INST_20261124T182421Z_F713FD5E/C11E_E6_L4_ATTEMPT5_QIMAGE_RECOVERY_V6_PACKAGE_CLOSURE_V1_INSTALL_RECEIPT.json`

- Línea 21: `C11E_CURRENT_AUTHORITY_20261124_V228.md` → `docs/current/e/C11E_CURRENT_AUTHORITY_20261124_V228.md`.
- Línea 46: `C11E_E6_SMOKE18_EXECUTION_ROADMAP_20261124_V133.md` → `docs/current/e/C11E_E6_SMOKE18_EXECUTION_ROADMAP_20261124_V133.md`.
- Línea 61: `C11E_FIRST_PROMPT_20261124_V123.md` → `docs/master-prompts/C11E_FIRST_PROMPT_20261124_V123.md`.
- Línea 66: `C11E_MASTER_HANDOVER_20261124_V33.md` → `docs/master-prompts/C11E_MASTER_HANDOVER_20261124_V33.md`.
- Línea 71: `C11E_NEXT_WINDOW_START_PROMPT_20261124_V233.md` → `docs/master-prompts/C11E_NEXT_WINDOW_START_PROMPT_20261124_V233.md`.

El recibo no se edita, mueve ni reemplaza. Los cinco documentos citados permanecen en sus rutas originales para conservar la resolución histórica de sus nombres.

## Límites inmutables

1. No borrar archivos ni reescribir contenido histórico. Los movimientos cambian únicamente la ruta; bytes y SHA-256 permanecen idénticos.
2. No tocar el universo C11-C congelado, su manifest, `AGENTS.md`, `.continue/` ni D4.8 V2.
3. No mover `docs/current/d/`, `docs/history/c11d/`, evidencia, receipts, manifests, código, tests, definiciones ni medios.
4. No inferir supersesión por número o fecha. Cada fila está cerrada por hashes del origen y sucesor.
5. Cada destino debe estar ausente. No se sobrescribe ningún archivo.
6. Se exige Windows PowerShell 5.1 y su parser AST nativo antes de cualquier acción.
7. `Plan` es read-only. `Apply` requiere el SHA-256 exacto del manifiesto V3 como aprobación explícita.
8. La transacción comprueba cada postimage y hace rollback inverso si falla.
