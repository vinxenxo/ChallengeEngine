# C11-D / C11-E — documentación: punto de entrada V1

**Fecha:** 2026-11-29  
**Función:** índice operativo de lectura y navegación. Este documento no modifica contratos, código, políticas ni autoridad de release.

## Regla principal

El checkout activo es la única autoridad de implementación. Los ZIP son snapshots de consulta. No extraer snapshots sobre el checkout. No ejecutar Git ni consultar HEAD, ramas o estado. No repetir pruebas con autorización one-shot consumida.

## Orden obligatorio de lectura

1. `AGENTS.md` y `.continue/rules/CONTINUE.md`.
2. Verificar sin modificar `release/C11C_FREEZE_PACKAGE_MANIFEST.json` (SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`).
3. Verificar sin modificar D4.8 R1V V2 (SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`).
4. Leer `docs/current/e/C11E_CURRENT_AUTHORITY_20261129_V241.md` y `docs/current/e/C11E_MASTER_HANDOVER_20261129_V41.md`.
5. Consultar el roadmap D→E V159, Next Gates V40, Phase Ledger V50, Smoke18 roadmap V144 y Smoke18 evidence ledger V21 como documentos de linaje. Donde indiquen que G3 estaba pendiente, prevalece la evidencia terminal posterior descrita en V241/V41.
6. Revisar `docs/current/e/C11DE_DOCUMENTATION_CATALOG_20261129_V1.md` y su JSON, generados por la herramienta de reorganización después de ejecutarse.
7. Para auditorías Smoke18, leer primero `docs/current/e/smoke18/20261128/` y `docs/current/e/smoke18/20261129/`; la evidencia original reside en `docs/evidence/smoke18/` y no se mueve.
8. Prompts canónicos: `C11E_CONTINUATION_MASTER_PROMPT_20261129_V14.md`, `C11E_NEXT_WINDOW_START_PROMPT_20261129_V246.md` y `C11E_FIRST_PROMPT_20261129_V14.md`. Reglas permanentes: `prompts/C11E_CONTINUATION_RULES_20261126_V27.md`.
9. Para contexto C11-D, utilizar `docs/current/d/C11D_REFERENCE_ENTRYPOINTS_20261129_V1.md`. No asumir que un documento D histórico ha sido sustituido solo por su fecha o versión.

## Estado vigente reconciliado al 29-11-2026

| Gate / tema | Estado que debe usarse |
|---|---|
| G0 A.3 | CLOSED PASS; no repetir sin regresión objetiva |
| G1 Loop LSEQ | PASS_TEST_ONLY + revisión operadora 6/6; no recapturar/recomponer |
| G2 Challenge | PASS_TEST_ONLY, 18/18 probes anidados; autorización one-shot consumida; no repetir |
| G3 CLI | PASS en `G3CLI_20261127T205708Z_1D456212`; receipt SHA-256 `f34b9b7fbd9fc822e686e82f0567b4a2d0e30bd1dd3ad76a8a1b55e08b488e9e`; D9=PLANNED y E1=PREPARE_ONLY por familia; sin medios |
| G3b matriz | 18 identidades candidatas reconciliadas; matriz no congelada/no aprobada |
| G4 | BLOCKED; requiere policy sucesora y manifest exactos revisados/aprobados por separado |
| G5 / Smoke18 audiovisual | NOT AUTHORIZED |
| E6 aceptados | 0/18 |
| release authority | NONE |

### Reconciliación de medios del 28/11

La auditoría inicial de Launch Gate se hizo sobre un ZIP de snapshot que no incluía todos los medios. El transcript posterior de Windows revalidó en el checkout activo seis MP4 Loop y sus manifests, 3.990 fuentes + 3.990 composiciones PNG y seis MP4 Drill más 18 WAV familiares, con concordancia de hashes/tamaños en el alcance auditado. La primera auditoría no debe seguir citándose como prueba de que los medios no existen. Su conclusión de que faltan ejecutores audiovisuales finales sigue vigente: disponibilidad de inputs no equivale a ejecutor, QA final ni aceptación E6.

El auditor de medios V1 marcó Drill como bloqueado por un desacuerdo de esquema entre claves del receipt E4C y del registro Smoke18. V2 contiene la normalización de esas claves. La ejecución READINESS V2 sobre el checkout activo sigue siendo una operación separada; no confundir el rehash Windows del transcript con aceptación E6.

## Qué se conserva y qué se archiva

- C11-C congelado, su documentación histórica, releases, manifests y prompts: intocables.
- D4.8 V2, AGENTS, CONTINUE y `.continue`: intocables.
- `docs/current/d`, `docs/history/c11d`, `docs/history/c11e` ya existente, evidencia Smoke18, definiciones, código, receipts y manifests: no se reescriben.
- Se archivan 111 documentos E de versiones anteriores y 76 prompts C11-E que no tenían referencias entrantes en el snapshot y sí tienen un sucesor/canon vigente. Se trasladan byte por byte, nunca se borran.
- Los documentos con referencias entrantes se quedan en su ruta actual para no invalidar links, manifests o recibos. Los documentos sin sucesor claro también se conservan en su ubicación.

## Artefactos generados por la reorganización

Tras ejecutar `tools/maintenance/Reorganize_C11_DE_Documentation_V1.ps1 -Mode Apply`:

- `C11DE_DOCUMENTATION_REORGANIZATION_MAP_20261129_V1.md/.json`: origen, destino, hash, bytes y sucesor de cada movimiento.
- `C11DE_DOCUMENTATION_CATALOG_20261129_V1.md/.json`: catálogo conjunto D/E y prompts, regenerado sobre el checkout ya organizado.
- Recibo transaccional: `artifacts/tests/c11e/documentation_reorganization/<RUN_ID>/`.

El catálogo Oct-2026 `C11D_DOCUMENTATION_CATALOG_GENERATED.*` queda como artefacto histórico de su auditoría; no debe confundirse con el catálogo combinado nuevo.
