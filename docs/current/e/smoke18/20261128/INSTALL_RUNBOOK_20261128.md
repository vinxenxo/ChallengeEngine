# Instalación — Smoke18 Day28 Overlay V2

## Qué instala

Este paquete incorpora la auditoría y conciliación del 28/11/2026 a `docs/current/e/smoke18/20261128/` y `docs/evidence/smoke18/20261128/`, más el runner, auditor de medios, plan de semillas Challenge, orquestador y tests. Es un overlay **ADD_ONLY**: nunca reemplaza contenido existente. Cada archivo destino debe estar ausente o ser idéntico por tamaño y SHA-256.

## Descarga y validación

Coloca el ZIP y su sidecar `.sha256` directamente en la carpeta `Downloads` del usuario, con su nombre original. Extrae el ZIP en una carpeta temporal nueva. El instalador localiza el ZIP mediante una ruta fija conocida en Downloads; no recorre carpetas ni realiza búsquedas recursivas. Localiza el checkout ascendiendo desde el directorio de trabajo y, como alternativa única, comprobando la ruta convencional `USERPROFILE\Projects\ChallengeEngineV01_STATELESS`. Valida las dos anclas protegidas C11-C y D4.8 V2.

La invocación `-Mode Verify` realiza en una sola ejecución: AST nativo de Windows PowerShell 5.1, SHA del ZIP/sidecar, CRC y miembros, manifiesto completo, pins, destinos ADD_ONLY y un harness aislado Apply/Postimage/segunda pasada/control negativo/Rollback. El harness solo escribe en TEMP. Escribe y verifica cada postimage en un temporal hermano y lo publica con creación exclusiva; no deja un archivo parcial visible. Prueba una colisión divergente antes de cualquier escritura, un NOOP idéntico preexistente, segunda pasada idempotente y rollback negativo con postimage alterado. Debe informar `LIVE_CHECKOUT_WRITES=0`.

## Aplicación real

Solo después de revisar `-Mode Verify`, la invocación separada `-Mode Apply -ApproveArchiveSha256 <SHA-256 exacto>` vuelve a ejecutar todo el preflight y el harness y, si ambos pasan, escribe los archivos nuevos en el checkout. La operación produce su propio recibo en TEMP. No hay sobrescrituras; un conflicto cierra antes de escribir. Si falla a mitad, el instalador valida el conjunto completo de postimages y revierte únicamente los archivos exactos creados por su transacción.

`-Mode Rollback` descubre automáticamente el recibo válido más reciente de una instalación ADD_ONLY de este mismo ZIP en TEMP; no solicita ni acepta una ruta manual de recibo. Solo retira archivos `ADD_ONLY_NEW` cuyos hashes sigan coincidiendo. Los `NOOP_IDENTICAL` nunca se eliminan.

## Ejecutar READINESS tras instalar

Desde la raíz del checkout: `python tools\c11d\d9\c11e_e6_smoke18_orchestrator_v2.py --project-root . --matrix-path definitions\c11e\test_only\C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json --mode READINESS`. La ejecución rehash de nuevo en el checkout real los MP4/PNG/WAV/recibos; no confía en el transcript histórico como sustituto. Escribe recibos y drafts en `artifacts/tests/c11e/e6_smoke18_runs_v2/`, pero no ejecuta Godot, FFmpeg, FFprobe, renderer, audio, mux ni dispatch.

No usar `--mode EXECUTE`: la matriz y los drafts no están armados y G4/G5 continúan bloqueados/no autorizados. No repetir Challenge G2, Loop LSEQ ni Drill E4C.

## Anclas inmutables

- `release/C11C_FREEZE_PACKAGE_MANIFEST.json` — SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`
- `definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json` — SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`

El preflight valida contenido y tamaño (C11-C 796.318 bytes; D4.8 12.996 bytes) y prohíbe ambas rutas como payload.
