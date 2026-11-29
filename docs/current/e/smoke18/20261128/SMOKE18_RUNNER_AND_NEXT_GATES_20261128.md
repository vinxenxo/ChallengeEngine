# Runner Smoke18 V2 — operación y siguiente secuencia

## Archivos

- `tools/c11d/d9/c11e_e6_smoke18_plan_runner_v2.py`: revalidación read-only V2.
- `tools/c11d/d9/c11e_e6_smoke18_media_input_audit_v2.py`: rehash de fuentes de Loop/Drill en el checkout. Descubre el proyecto recorriendo solo el directorio de trabajo y sus ancestros, más la ruta convencional `USERPROFILE\Projects\ChallengeEngineV01_STATELESS`; no rastrea Downloads.
- `tools/c11d/d9/c11e_e6_smoke18_challenge_seed_binding_v1.py`: 18 seeds plan-only.
- `tools/c11d/d9/c11e_e6_smoke18_orchestrator_v2.py`: READINESS V2, drafts no armados y ejecutor secuencial fail-closed.

## READINESS V2

Desde la raíz del checkout, tras instalar el overlay y superar su preflight:

```powershell
& (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe') tools\c11d\d9\c11e_e6_smoke18_orchestrator_v2.py --project-root . --matrix-path definitions\c11e\test_only\C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json --mode READINESS
```

El comando escribe solamente un run único bajo `artifacts/tests/c11e/e6_smoke18_runs_v2/`. Revalida el runner V2, 18 filas, definiciones/probes G2, manifiestos/PNGs Loop, 18 RGB24 frame-zero y seis receipts/91 pins/MP4/3 WAV Drill. Además guarda el `SMOKE18_CHALLENGE_SEED_BINDING_PLAN_V1.json` con su sidecar.

Resultado esperado **solo cuando la revalidación de medios del checkout local pase**: `PASS_READINESS_DRAFT_BLOCKED_FOR_FAMILY_EXECUTOR_AND_G4`, 18 filas bloqueadas por adaptadores aún no conectados, READY=0, G4 blocked, G5 not authorized, MEDIA=0. Si falta un input/hash, debe terminar `FAILED_CLOSED` antes de emitir un readiness PASS.

No usar `--mode EXECUTE`. El draft contiene `steps=[]`, `argv` vacío, `execution_authorized=false`. No hay autorización G4/G5.

## Próximos gates

1. Instalar docs/código/auditorías mediante overlay ADD_ONLY.
2. Ejecutar READINESS V2 en el checkout real y archivar el recibo bajo el propio checkout.
3. Implementar el adaptador audiovisual Challenge batch seis.
4. Resolver y dejar decisión documentada de colorimetría/resampler; completar Loop Option C secuencia completa.
5. Implementar Drill E6 editorial/recomposition batch seis usando fuentes ya rehasheadas.
6. Definir manifest G4 con ejecutables, versiones, hashes, argv, inputs, outputs, límites/timeouts, receipt contract y fail-fast.
7. Solicitar aprobación separada por SHA exacto de policy y manifest; luego G5 one-shot independiente.
8. Solo entonces planificar/ejecutar Smoke18 productivo.

No reejecutar G2, LSEQ o E4C. No crear medios antes de los gates.
