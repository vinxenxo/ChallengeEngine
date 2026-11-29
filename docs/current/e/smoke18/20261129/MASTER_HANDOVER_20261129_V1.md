# C11-E Smoke18 — Master Handover V1 (2026-11-29)

**Estado documental:** `DOCUMENTATION_AND_SNAPSHOT_TOOL_OVERLAY_PREPARED_NOT_YET_OPERATOR_APPLIED`  
**Alcance de este overlay:** documentación/evidencia de Smoke18 + sustitución solicitada de `tools/maintenance/Make_zip.ps1`. No instala el runner Smoke18, no ejecuta auditorías del checkout y no crea medios.

## 1. Objetivo de esta entrega

Esta entrega prepara el checkout para que el siguiente snapshot que suba el operador sea una fuente de trabajo completa y trazable en la Biblioteca. El usuario aplicará el ZIP directamente sobre la raíz del checkout, sin instalador. Después ejecutará la nueva herramienta `Maintenance -> Make_zip` y subirá el ZIP, su sidecar SHA-256 y su receipt.

El siguiente análisis debe partir de ese snapshot recién creado, no del snapshot histórico del 27/11 ni de los paquetes overlay anteriores.

## 2. Checkout y disciplina

- Checkout de trabajo: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- Python de destino: `C:\Users\vinxe\AppData\Local\Programs\Python\Python313\python.exe` (Python 3.13.14).
- Windows PowerShell de destino: 5.1; los scripts `.ps1` deben parsearse con el AST nativo antes de ejecutarse.
- Godot de referencia: 4.7.1 Mono.
- No ejecutar Git, HEAD, branch, status ni comprobaciones de commits; los commits los gestiona el operador.
- Los ZIP recibidos son snapshots/evidencia; no se extraen sobre el checkout, salvo este overlay documental que el operador ha indicado expresamente que sí descomprimirá directamente.
- No sobrescribir C11-C ni D4.8. Verificar siempre las anclas SHA indicadas más abajo.
- Antes de cualquier overlay futuro: comprobar SHA/sidecar, CRC, conjunto de miembros, rutas, tamaños, hashes, padres, colisiones y ensayo aislado de Apply/idempotencia/rollback. No volver a usar los instaladores Smoke18 anteriores como si hubieran quedado instalados.

## 3. Estado Smoke18 consolidado

- 18 escenarios superiores: 6 Challenge + 6 Loop + 6 Drill.
- Challenge: seis selectores de trabajo `001, 002, 004, 005, 006, 007`; G2 terminal 18/18 `PASS_TEST_ONLY`, tres subprobes A/B/C por selector. No repetir G2.
- Loop: LSEQ terminal test-only, 3.990 source frames + 3.990 composiciones QImage y seis selectores. No repetir LSEQ. La cualificación visual completa sigue pendiente: color space/primaries/transfer/resampler y cierre L2.
- Drill: seis receipts E4C, 91 source pins por fila y 1.680 controles históricos. No repetir E4C ni regenerar gameplay/música. Las fuentes MP4/WAV fueron rehasheadas en el checkout real en el transcript del operador.
- G0 PASS y G3 CLI PASS; no repetirlos salvo regresión objetiva.
- Matriz V4 candidata, root identity `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`; todavía no congelada.
- `E6_ACCEPTED=0/18`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

## 4. Anclas inmutables

| Ancla | SHA-256 | Estado |
|---|---|---|
| `release/C11C_FREEZE_PACKAGE_MANIFEST.json` | `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` | Inmutable |
| `definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json` | `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` | Inmutable/bloqueada |

## 5. Auditorías y reconciliación

La entrada de referencia de auditoría es `docs/current/e/smoke18/20261129/SMOKE18_AUDIT_REGISTER_AND_RECONCILIATION_20261129_V1.md`. Los originales del 28/11 se preservan bajo `docs/evidence/smoke18/20261128/independent_audits/`; la auditoría de puerta de lanzamiento que faltaba está incluida allí en su versión Markdown y JSON originales.

Distinción obligatoria de fuentes:

1. El snapshot ZIP `ChallengeEngineV01_STATELESS.zip` de 27/11 tiene SHA `0e8e6f76499031912b2b85c3b74dacf98ee649d2310530015811a014bf6e6675`. Sirve como referencia histórica, no como identidad del checkout vivo de hoy.
2. La auditoría inicial de medios del snapshot no encontró los binarios porque el ZIP de contexto no los contenía.
3. El transcript PowerShell del operador de 28/11 a las 10:53 confirmó en el checkout real `PASS_SOURCE_MEDIA_REVALIDATION`, cero bloqueos, cero procesos externos, cero medios creados y cero escrituras.
4. El auditor Drill V1 tuvo un defecto de normalización de esquema E4C. La reconciliación V2 mapea `native_source.mp4/mp4_sha256/mp4_bytes` a `historical_E4C_evidence.native_source.path/sha256/bytes` y añade bloqueo global por fila. El test de la corrección no equivale todavía a afirmar que el auditor V2 se ejecutó en Windows.
5. La auditoría Launch Gate sigue siendo válida en su decisión central: no lanzar el Smoke18 audiovisual completo. Su observación de medios ausentes se refiere al snapshot examinado, no a ausencia en el checkout local tras el transcript del operador.

## 6. Tres huecos audiovisuales que siguen abiertos

### Challenge

Falta el ejecutor audiovisual batch para los seis selectores, con consumo dinámico de seed por fila y salidas E6. El módulo A/B/C preparado el 28/11 es plan-only; no transforma por sí solo el consumidor CH004/single-route en un ejecutor seis-selectores.

### Loop

Las secuencias/manifest/PNG y MP4 de fuente quedaron identificados/rehasheados según el transcript local. Falta cerrar colorimetría y cualificación del resampler, ejecutar el camino Option C a duración completa y cerrar encode/mux/FFprobe/QA. No normalizar `yuvj420p/pc` por suposición.

### Drill

Los seis MP4 de gameplay y 18 WAV A/B/C son componentes reutilizables tras revalidación; el final E4C tiene copy editorial antiguo y no es una salida E6. Falta el consumidor de fixture editorial E6, recomposición de las seis filas y encode/mux/FFprobe/QA. No repetir captura ni generar música.

## 7. Secuencia autorizada de trabajo (después del snapshot nuevo)

1. Recibir el nuevo snapshot producido por `Make_zip.ps1` V2, su `.sha256` y su `.receipt.json`.
2. Verificar identidad, CRC, integridad del manifest, anclas, inventario de medios y ausencia de cambios inesperados. Establecer qué versión exacta de checkout representa.
3. Leer este handover, `INDEX.md`, el registro de auditorías y la matriz de huecos antes de tocar nada.
4. Comparar la documentación incorporada con el código real del nuevo snapshot. No dar por instalado ningún runner que este overlay no contiene.
5. Solo después, preparar una fase read-only de reconciliación/READINESS con código presente y pins verificados; emitir recibo en checkout. No repetir G0/G2/LSEQ/E4C/G3.
6. Diseñar y cualificar los tres ejecutores de familia. Mantener CLI-first; la GUI queda para después de demostrar el camino CLI.
7. Fijar exactamente toolchain, argv allowlists, límites de procesos, timeouts, inputs, output roots, QA y recibos. Someter policy y execution manifest G4 por hashes separados.
8. G5 requiere autorización explícita y separada; no inferirla de ninguna aprobación anterior.

## 8. Historial de instalador (no usar como guía operativa)

El overlay de código/runner V2 del 28/11 no quedó instalado en el checkout. En la última ejecución comunicada el 29/11, tanto `Verify` como `Apply` terminaron `OVERLAY_STATUS=FAILED_CLOSED` con un error de archivo temporal inexistente en el harness y `removed=44`. El texto `SMOKE18_DAY28_OVERLAY=PASS_INSTALLED_ADD_ONLY` se imprimió después mediante una instrucción separada y no acredita instalación. Estado que debe conservarse: `OVERLAY_NOT_INSTALLED`; no contabilizar ese intento como PASS.

Esta entrega no incluye ni repara ese instalador. Cumple una fase distinta: documentación y herramienta de snapshot. No ejecutar el instalador anterior durante esta fase.

## 9. Qué contiene este overlay

- Documentación consolidada de Smoke18 del 28/11 y su historial de evidencia.
- Originales de auditoría Markdown/JSON, transcript del operador, reportes, fuentes de verificación y logs relevantes.
- `SMOKE18_LAUNCH_GATE_AUDIT_20261128.md/.json`, incorporado en este paquete por primera vez en el checkout.
- Candidata de matriz V4, conservada como test-only y no congelada.
- Sustitución del `tools/maintenance/Make_zip.ps1` genérico por `AI_WORK_SNAPSHOT_V2`, especificada en `MAKE_ZIP_AI_WORK_SNAPSHOT_SPEC_20261129_V1.md`.

**No contiene:** instalador de overlay, patcher de instalación, runner Smoke18 V2, cambios a productores, política G4 armada, autorización G5 ni nuevos medios.
