# Registro de la última ejecución del instalador Smoke18 Day28 — 29/11/2026

**Resultado:** `FAILED_CLOSED`; no se instaló el overlay.

El operador ejecutó el ZIP reparado con SHA-256 `2e2ba0ab3ab930802d2981a7018b5e6e20aab25627ac727b006111712169ea91`. El AST del launcher y del instalador pasó, el project-root discovery pasó, y el preflight informó `PAYLOAD_COUNT=136; ADD_ONLY_NEW=136; NOOP_IDENTICAL=0`. Sin embargo, tanto Verify como Apply terminaron en error durante el harness aislado.

Error reportado en ambos modos (el sufijo temporal cambia):

```text
OVERLAY_STATUS=FAILED_CLOSED
FAILURE=InstallError:APPLY_FAILED_ROLLED_BACK:[Errno 2] No such file or directory: '...\docs\evidence\smoke18\20261128\historical_orchestrator_v1\readiness\E6SMK18ORCHV1_20261128T100235Z_2815C656\.SMOKE18_EXECUTION_MANIFEST_DRAFT_V1.json.smoke18-....tmp';removed=44
```

PowerShell devolvió exit 1 en Verify y exit 1 en Apply. El operador ejecutó después instrucciones que imprimieron `SMOKE18_DAY28_OVERLAY=PASS_INSTALLED_ADD_ONLY`, pero esas líneas se emitieron pese a ambos errores y no están ligadas a un exit 0. No representan evidencia de instalación.

**Estado de autoridad:** `OVERLAY_NOT_INSTALLED`. No repetir ese instalador ni inferir que sus runners/tests están presentes en el checkout. Esta entrega es únicamente documentación/evidencia más la sustitución pedida de `tools/maintenance/Make_zip.ps1`.
