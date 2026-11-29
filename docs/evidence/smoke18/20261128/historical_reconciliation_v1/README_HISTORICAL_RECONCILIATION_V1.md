# Registros de auditoría histórica V1 — solo trazabilidad

Esta carpeta conserva revisiones, verificaciones y ensayos previos del 28/11. No es una fuente de autoridad operativa. Los logs `challenge_*`, `loop_timebase_fresh.log` y `reuse_requalification_fresh.log` documentan diagnósticos ejecutados contra el snapshot staged, con fallos/limitaciones esperados por pins históricos o medios ausentes en ese snapshot. No sustituyen la revalidación que el operador ejecutó en el checkout real y no se deben convertir en una orden de repetir G2, LSEQ o E4C.

El resultado operativo de medios del checkout local es el transcript `../operator/Texto pegado(20261128-105349).txt` y su JSON parseado. La normalización E4C/Drill está documentada en `../DRILL_E4C_RECEIPT_MATRIX_SCHEMA_RECONCILIATION_20261128.json`; el auditor V2 y sus tests son el código vigente.

Los ficheros `ORCHESTRATOR_V1_README_SUPERSEDED.md` y `PLAN_RUNNER_V2_README_HISTORICAL.md` se conservan para explicar entregas previas. En especial, cualquier afirmación de “medios ausentes” referida al snapshot empaquetado no describe el checkout local.
