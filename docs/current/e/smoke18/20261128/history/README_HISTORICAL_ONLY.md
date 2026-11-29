# Registros históricos — no son autoridad actual

Esta carpeta conserva documentos y pruebas de diagnóstico anteriores del 28/11 para que los fallos, pins y correcciones no se pierdan. Ningún archivo de esta carpeta sustituye a los documentos principales situados un nivel arriba.

- `ORCH_V1_*`: implementación/readiness V1, supersedida por el Orchestrator V2 y por la revalidación real del checkout aportada por el operador. Los runs V1 inspeccionaron un snapshot staged sin binarios y no deben interpretarse como estado del checkout local.
- `SMOKE18_EVIDENCE_RECONCILIATION_*`, `SMOKE18_FORENSIC_*`, `loop_timebase_fresh.log`, `reuse_requalification_fresh.log` y `challenge_*_fresh.log`: auditorías/diagnósticos sobre el snapshot. Se preservan con sus PASS/FAIL reales, sin promover sus resultados parciales a cierre de familia.
- `CHALLENGE_AUDITOR_PIN_REPAIR_EXPERIMENT_20261128.md`: experimento histórico de binding del auditor; los archivos históricos no se reescriben. El plan de semillas vigente es `tools/c11d/d9/c11e_e6_smoke18_challenge_seed_binding_v1.py`.
- `SMOKE18_RUNNER_V2_STATUS_AND_NEXT_WORK_20261128.md`: informe de corte anterior al Orchestrator V2 y a la revalidación de medios del checkout local.

La fuente vigente del estado es `../SMOKE18_AUDIT_HISTORY_AND_DECISIONS_20261128.md`, `../SMOKE18_EVIDENCE_LEDGER_20261128.md`, `../SMOKE18_MEDIA_REVALIDATION_20261128.md` y `../SMOKE18_FAMILY_EXECUTOR_GAP_MATRIX_V2_20261128.md`.
