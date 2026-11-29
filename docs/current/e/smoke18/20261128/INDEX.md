# C11-E Smoke18 — documentación consolidada del 28/11/2026

**Versión documental:** V2 (reconciliación de checkout real + runner V2).  
**Estado de fase:** `EVIDENCE_RECONCILED; FAMILY_EXECUTORS_OPEN; G4_BLOCKED; G5_NOT_AUTHORIZED`.  
**Matriz:** V4 candidata, identidad `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`; no congelada.

## Lectura recomendada

0. `INSTALL_RUNBOOK_20261128.md` y `INSTALLER_AND_TEST_REVIEW_20261128.md`: procedimiento del overlay, harness, límites y resultados de pruebas.

1. `SMOKE18_AUDIT_HISTORY_AND_DECISIONS_20261128.md`: cronología, correcciones, auditorías y decisiones cerradas.
2. `SMOKE18_EVIDENCE_LEDGER_20261128.md`: runs, receipts y hashes terminales por familia.
3. `SMOKE18_MEDIA_REVALIDATION_20261128.md`: revalidación de MP4/PNG/WAV en el checkout real, con procedencia del log operador.
4. `SMOKE18_DRILL_RECEIPT_SCHEMA_RECONCILIATION_20261128.md`: normalización de campos E4C, causa del falso BLOCKED y evidencia 6/6.
5. `SMOKE18_CHALLENGE_SEED_BINDING_20261128.md`: seis semillas canónicas y 18 relaciones A/B/C, plan-only.
6. `SMOKE18_FAMILY_EXECUTOR_GAP_MATRIX_V2_20261128.md`: capacidad real de cada familia y bloqueos concretos.
7. `SMOKE18_RUNNER_AND_NEXT_GATES_20261128.md`: uso de READINESS, límites y secuencia hacia G4.
8. `MASTER_HANDOVER_20261128.md`, `CONTINUATION_MASTER_PROMPT_20261128.md`, `FIRST_PROMPT_20261128.md`, `NEXT_WINDOW_START_PROMPT_20261128.md`: continuidad entre sesiones.

## Código activo que instala este overlay

- `tools/c11d/d9/c11e_e6_smoke18_plan_runner_v2.py`: auditor read-only V2 con 268 controles históricos.
- `tools/c11d/d9/c11e_e6_smoke18_media_input_audit_v2.py`: rehash de Loop/Drill en el checkout activo; default matrix checkout-relative, sin rastrear Downloads.
- `tools/c11d/d9/c11e_e6_smoke18_challenge_seed_binding_v1.py`: plan de 18 seeds A/B/C, no crea intents ni ejecuta Godot.
- `tools/c11d/d9/c11e_e6_smoke18_orchestrator_v2.py`: coordinador READINESS V2 y ejecutor fail-closed; todas las filas siguen bloqueadas hasta conectar adaptadores de familia y aprobar G4/G5.
- `tests/c11d/d9/`: suites del auditor de medios, semilla Challenge, orquestador e instalador ADD_ONLY/harness.
- `tools/c11d/d9/c11e_e6_smoke18_overlay_installer_v2.py`: helper Python reproducible del instalador y sus controles transaccionales (el launcher PS1 usa la copia autenticada dentro del ZIP).
- `definitions/c11e/test_only/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json`: matriz candidata, 18/18 row identities.

## Evidencia archivada

`docs/evidence/smoke18/20261128/` contiene el transcript operador original y JSON parseado, reconciliaciones E4C, logs integrados 57/57 ×2, resultados de la matriz y evidencia histórica de los runners V2/V1. Los artefactos anteriores de auditoría del 28/11 se preservan bajo `historical_reconciliation_v1/` con un README que los etiqueta como históricos/supersedidos. Los registros con `SUPERSEDED` se conservan para trazabilidad, no como autoridad actual.

## Reglas esenciales

- ZIPs recibidos son evidencia/snapshot, no se extraen sobre el checkout.
- No ejecutar Git/HEAD/branch/status; commits los gestiona el operador.
- No repetir Challenge G2, Loop LSEQ ni Drill E4C aceptados, salvo regresión objetiva.
- No normalizar `yuvj420p/pc` sin una decisión de colorimetría aprobada.
- C11-C y D4.8 V2 son anclas SHA-pinned inmutables.
- `release_authority=NONE`, `E6_ACCEPTED=0/18`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`.
