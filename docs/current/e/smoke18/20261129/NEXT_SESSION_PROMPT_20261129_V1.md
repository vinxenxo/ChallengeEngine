# Prompt de continuidad — C11-E Smoke18 V1 (2026-11-29)

Continúa el checkout `ChallengeEngineV01_STATELESS` desde el snapshot AI_WORK recién subido por el operador, no desde snapshots anteriores ni desde supuestos de sesiones pasadas.

## Primera acción obligatoria

1. Recupera el ZIP, su `.sha256` y su `.receipt.json` desde la Biblioteca.
2. Recalcula el SHA del ZIP y compáralo con el sidecar y receipt.
3. Comprueba el manifest interno, el número de miembros, los hashes/tamaños de archivos y el inventario de medios.
4. Recalcula las anclas C11-C y D4.8. No inspecciones Git/HEAD/branch/status.
5. Lee `docs/current/e/smoke18/20261129/INDEX.md`, `MASTER_HANDOVER_20261129_V1.md`, `SMOKE18_AUDIT_REGISTER_AND_RECONCILIATION_20261129_V1.md` y `SMOKE18_EXECUTOR_DESIGN_INPUTS_20261129_V1.md`.

## Misión

Preparar y ejecutar con seguridad la ruta CLI Smoke18 (18 filas superiores: 6 Challenge + 6 Loop + 6 Drill) usando la evidencia real del checkout actual. No reiniciar el proyecto, no repetir pruebas terminales aceptadas, no crear medios hasta que los gates estén aprobados y no construir GUI antes de demostrar CLI.

## Evidencia cerrada — no repetir

- G0 PASS `G0A3_20261127T164951Z_CE264929`.
- Challenge G2 18/18 test-only `E6CHALLENGERB_20261126T162227Z_8A803EE5`.
- Loop LSEQ `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF`.
- Drill E4C/readback seis receipts y 1.680 checks.
- G3 CLI `G3CLI_20261127T205708Z_1D456212`.

Solo repetir comprobaciones si existe una regresión objetiva o si el gate requiere revalidación de bytes actuales. No repetir la captura/ejecución histórica.

## Estado vigente

`E6_ACCEPTED=0/18`; Matrix V4 candidate not frozen; G4 blocked; G5 not authorized; release authority NONE. La revalidación Windows del 28/11 confirmó existencia/hash de las fuentes MP4/WAV/PNG. El auditor V1 tuvo un fallo de mapping Drill; su normalización V2 está diseñada/testeada pero no se debe atribuir ejecución Windows V2 sin receipt.

## Trabajo pendiente

- Challenge: adapter AV batch seis selectores, seeds dinámicas A/B/C, final outputs/QA.
- Loop: decisiones de colorimetría/resampler; secuencia Option C full-timebase y final encode/mux/FFprobe/QA.
- Drill: editorial E6 recomposition seis filas, reutilizando gameplay/WAV ya validados; encode/mux/FFprobe/QA.
- Coordinador G4: hashes/versiones/rutas ejecutables, argv allowlists, inputs, output roots, presupuestos de proceso, timeouts, stop-on-fail, contratos FFprobe/QA y recibos.

Antes de implementar, comparar estos requisitos con el código/fuentes del snapshot recién subido. No des por instalado el runner V2: el overlay de esta fase solo contiene documentación/evidencia, la candidata de matriz V4 y el Make_zip actualizado.

No ejecutes G4/G5 ni renderer/media por inferencia. Las aprobaciones son explícitas, separadas y por SHA exacto.
