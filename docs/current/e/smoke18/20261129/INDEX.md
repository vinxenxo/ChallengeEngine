# C11-E Smoke18 — punto de entrada actual (2026-11-29)

**Estado:** documentación y snapshot tool preparados; aplicación del overlay pendiente del operador. Este directorio es el punto de entrada para la siguiente sesión.

## Lectura obligatoria en este orden

1. `MASTER_HANDOVER_20261129_V1.md` — estado, reglas, secuencia y límites.
2. `SMOKE18_AUDIT_REGISTER_AND_RECONCILIATION_20261129_V1.md` — auditorías originales, cronología y correcciones.
3. `SMOKE18_EXECUTOR_DESIGN_INPUTS_20261129_V1.md` — requisitos específicos Challenge/Loop/Drill y contrato común CLI.
4. `MAKE_ZIP_AI_WORK_SNAPSHOT_SPEC_20261129_V1.md` — alcance de la nueva herramienta de snapshot.
5. `NEXT_SESSION_PROMPT_20261129_V1.md` — continuidad para el siguiente análisis.

## Evidencia del 28/11

- `docs/current/e/smoke18/20261128/`: documentación consolidada y su historial.
- `docs/evidence/smoke18/20261128/independent_audits/`: originales de las auditorías del día 28, transcript del operador y fuentes de verificación preservadas.
- `docs/evidence/smoke18/20261128/overlay_package_validation/`: resultados de validación aislada del paquete anterior; no son prueba de instalación en el checkout.
- `docs/evidence/smoke18/20261129/`: preimagen y evidencia de la nueva herramienta Make_zip.
- `definitions/c11e/test_only/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json`: candidata de matriz V4, no congelada.

## Aplicación

Este ZIP se descomprime directamente sobre la raíz del checkout, como ha pedido el operador. No contiene instalador ni script de instalación. Los únicos destinos esperados ya existentes son `tools/maintenance/Make_zip.ps1`, que se sustituye intencionadamente, y cualquier documentación homónima del overlay si ya existiera deberá ser comparada por SHA antes de reemplazar. La matriz V4 y las rutas de documentación del overlay deben ser ADD_ONLY respecto al snapshot de referencia 27/11.

Después de extraerlo, no ejecutar Smoke18 ni un instalador anterior. Ejecutar únicamente `Maintenance -> Make_zip` para generar el nuevo AI work snapshot y subirlo a la Biblioteca.
