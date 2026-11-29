> HISTORICAL RECORD — superseded by the consolidated Smoke18 Day28 Overlay V2. This file is preserved verbatim as evidence and is not the current operating authority.

# C11-E Smoke18 Execution Orchestrator V1 — Development Drop

Fecha de corte: 28/11/2026. Tipo de entrega: código fuente, matriz candidata y evidencia reproducible de READINESS. **No es un overlay instalable**; no contiene instalador ni debe extraerse sobre el checkout activo.

## Resultado validado

- `py_compile` del runner y sus tests: PASS.
- Suite del orquestador: 24/24 en dos procesos independientes.
- READINESS: dos ejecuciones independientes capturadas completas; cada una vuelve a validar 268 checks del auditor V2.
- En ambas: 18/18 filas bloqueadas; READY=0; G4=BLOCKED; G5=NOT_AUTHORIZED; E6=0/18; MEDIA=0.
- No se ejecutó Godot, FFmpeg, FFprobe, renderer, audio, mux ni dispatch.

Los recibos, reportes, manifests/policies draft, sidecars, logs y los dos recibos internos V2 PLAN_ONLY se encuentran en `evidence/`.

## Código

- `payload/tools/c11d/d9/c11e_e6_smoke18_orchestrator_v1.py`: coordinador de 18 filas, auditoría de reutilización por familia, READINESS y executor secuencial fail-fast protegido por hashes G4/G5.
- `payload/tools/c11d/d9/c11e_e6_smoke18_plan_runner_v2.py`: dependencia V2 revalidada por SHA exacto.
- `payload/tests/c11d/d9/test_c11e_e6_smoke18_orchestrator_v1.py`: 24 pruebas.
- `payload/tests/c11d/d9/test_c11e_e6_smoke18_plan_runner_v2.py`: suite de la dependencia V2.
- `payload/definitions/c11e/test_only/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json`: matriz candidata, no congelada.

## Matriz V4 candidata

- 18 filas: 6 Challenge, 6 Loop, 6 Drill.
- 18/18 hashes de identidad de fila comprobados.
- Identidad raíz: `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`.
- C11-C y D4.8 V2 pins correctos; D4.8 SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.
- `matrix_frozen=false`; `e6_accepted=0`. Es una candidata técnica, no una congelación ni aprobación de producción.
- Rehash del checkout aportado: C11-C (796.318 bytes) y D4.8 V2 (12.996 bytes) coinciden con sus SHA inmutables; D4.8 vuelve a calcular `0866b53a…3208239c07` con 64 caracteres. La matriz conserva en `authority_pin_correction.superseded_transcription` la transcripción antigua incorrecta como dato histórico, pero el pin activo `authority.d4_8_v2_sha256` es el valor correcto de 64 caracteres. El detalle está en `evidence/identity/CHECKOUT_MATRIX_ANCHOR_REHASH.json`.

La matriz referencia el ZIP de checkout aportado por el operador con SHA `0e8e6f76499031912b2b85c3b74dacf98ee649d2310530015811a014bf6e6675`. No se ha demostrado equivalencia binaria con el snapshot anterior `dd0500...`; no se normalizan ambas referencias.

## Evidencia reutilizable

### Challenge

Se verifican seis definiciones, recibo/reporte terminal G2, sidecars y los 36 logs stdout/stderr. Estado: 18/18 nested probes `PASS_TEST_ONLY`; 19 procesos Godot históricos (1 editor import + 18 runtime). No repetir G2. Falta adaptador AV multiselect de seis filas, consumidor D visible, música D3 V5 por duración canónica, encode/mux/FFprobe y QA individual.

### Loop

Se verifica LSEQ terminal, seis recibos selector, 3.990 source + 3.990 composite manifest records y 18 ficheros RGB24 de frame-zero rehasheados (6 capturas iniciales + seis pares QImage source/composite; 12 hashes únicos porque las 6 fuentes QImage repiten byte a byte la captura original). Faltan 7.980 PNG de la secuencia completa. Color space/primaries/transfer siguen `UNDECLARED` y dos predicados de color/resampler siguen pendientes. No repetir LSEQ.

### Drill

Se verifican 6 recibos E4C, 91 pins por fila, 1.680 controles históricos y 546 source pins rehasheados en el snapshot. MP4 gameplay y WAV de música no están presentes en este snapshot; deben rehashearse en el checkout real antes de reutilizar. El copy de MP4 E4C no coincide con E6 y no se reutiliza como salida final. No repetir E4C.

## Seguridad del executor

- READINESS solo lee evidencia fuente y escribe su recibo/report/drafts en un directorio único bajo `artifacts/tests/c11e/e6_smoke18_runs/` en la copia del proyecto.
- EXECUTE exige policy, manifest y autorización G5 separados y aprobaciones exactas de SHA G4. Valida herramientas, argv, cwd, entorno, timeouts, outputs, límites, fail-fast y consumo one-shot.
- `shell=False`, sin intérpretes de comandos como entrypoints.
- Ejecución secuencial; límite activo por paso y timeout por proceso.
- POSIX: process group y terminación de descendientes al acabar el wrapper o al vencer timeout.
- Windows: `CreateProcessW` suspendido, Job Object antes de `ResumeThread`, kill-on-job-close, pipes stdout/stderr y terminación de emergencia del proceso directo si falla el cierre del árbol.

**Limitación Windows:** la rama Win32 no se ha ejecutado en Windows nativo; `py_compile` no prueba Win32 API. Antes de armar G4 en Windows se debe validar nativamente el Job Object con procesos sintéticos inocuos, descendientes, timeout y captura de stdout/stderr. El código falla cerrado si crear/configurar/asignar el Job falla.

## Estado de fase

G0 PASS; G2 Challenge PASS_TEST_ONLY terminal; LSEQ Loop PASS_TEST_ONLY terminal; Drill E4C seis recibos verificados; G3 PASS cerrado. E6 aceptados 0/18. G4 BLOCKED. G5 NOT_AUTHORIZED. `release_authority=NONE`; renderer/audio/mux/dispatch OFF.

## No hacer

No ejecutar `--mode EXECUTE`; los 18 rows no tienen steps armados. No inventar aprobaciones G4/G5. No repetir G2, LSEQ ni E4C. No extraer el ZIP sobre tu checkout activo. Esta entrega es fuente de desarrollo y evidencia, no instalación ni Smoke18 final.
