# Aviso sobre el material de instalación del 28/11 — supersedido el 29/11

Los documentos de `docs/current/e/smoke18/20261128/` y los artefactos bajo `docs/evidence/smoke18/20261128/` se conservan para trazabilidad histórica.

**No ejecutar el instalador ni los bloques de instalación del overlay de código Day28 V2.** La ejecución comunicada el 29/11 terminó `OVERLAY_STATUS=FAILED_CLOSED` tanto en Verify como en Apply, con rollback del harness. El mensaje de éxito impreso después no fue un resultado válido. Estado real: `OVERLAY_NOT_INSTALLED`.

Este ZIP es distinto: contiene documentación, evidencias, la candidata de matriz V4 y una sustitución deliberada de `tools/maintenance/Make_zip.ps1`. No contiene instalador ni runner Smoke18. Se descomprime directamente sobre la raíz del checkout por instrucción expresa del operador; el único archivo existente que debe reemplazarse es `tools/maintenance/Make_zip.ps1`.

No borrar ni reescribir los recibos históricos. No repetir G0, Challenge G2, Loop LSEQ, Drill E4C ni G3 sin regresión objetiva.
