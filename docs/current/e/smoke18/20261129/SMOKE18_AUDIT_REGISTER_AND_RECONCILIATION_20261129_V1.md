# Smoke18 — registro maestro de auditorías y reconciliación V1

**Corte documental:** 29/11/2026.  
**Estado:** `AUDIT_SOURCES_PRESERVED; MEDIA_FINDING_RECONCILED; AV_LAUNCH_STILL_BLOCKED`.

Este registro existe para evitar que una sesión futura mezcle resultados de snapshots distintos, convierta un test-only en aceptación o vuelva a ejecutar pruebas one-shot ya cerradas. Los documentos originales se preservan sin alteración en `docs/evidence/smoke18/20261128/independent_audits/` y en `docs/current/e/smoke18/20261128/`.

## 1. Fuentes principales y función de cada auditoría

| Documento / evidencia | Qué demuestra | Qué no demuestra |
|---|---|---|
| `SMOKE18_EVIDENCE_RECONCILIATION_20261128.md/.json` | Reconciliación forense de evidencias y procedencia; dos procesos, 68/68 checks cada uno; resultado byte-equivalente. | No cierra E6 ni sustituye el rehash de medios en el checkout vivo. |
| `SMOKE18_LAUNCH_GATE_AUDIT_20261128.md/.json` | Decisión `BLOCKED` para el lanzamiento audiovisual integral; runner común sin execute válido, G4 draft/unarmed, huecos por familia. | Su observación de MP4/WAV ausentes corresponde al snapshot inspeccionado, no invalida el transcript posterior del checkout local. |
| `SMOKE18_MEDIA_INPUT_REVALIDATION_REPORT.md` + transcript `Texto pegado(20261128-105349).txt` | Auditoría Windows local: `PASS_SOURCE_MEDIA_REVALIDATION`, exit 0, `blockers=[]`, 0 procesos, 0 medios, 0 escrituras. | No es aceptación audiovisual E6 ni prueba de un MP4 final nuevo. |
| `CHALLENGE_AUDITOR_PIN_REPAIR_EXPERIMENT_20261128.md` | Demuestra que cambiar solo la constante del auditor Challenge producía 8/2 por divergencia con el pin del binding histórico. | No autoriza a mutar el plan o los recibos históricos. |
| `SMOKE18_FAMILY_EXECUTOR_GAP_MATRIX_20261128.md` y `SMOKE18_FAMILY_EXECUTOR_GAP_MATRIX_V2_20261128.md` | Diferencia evidencia reutilizable por familia y trabajo final realmente pendiente. | No constituye una implementación de los tres ejecutores. |
| `SMOKE18_RUNNER_V2_STATUS_AND_NEXT_WORK_20261128.md` | Estado y límites del runner V2 de desarrollo. | El runner no se considera instalado por este overlay documental. |
| `SMOKE18_FORENSIC_VERIFY_V1.py` + PASS1/PASS2 | Fuente del verificador que produjo dos reconciliaciones forenses. | No ejecuta Godot/media ni altera el checkout. |
| `SMOKE18_DAY28_FINAL_DELIVERY_VERIFICATION_20261128.md` + logs de paquete | Ensayo de paquete V2 en entorno aislado: dos Verify, Apply sandbox, suite y rollback. | No prueba instalación real en el checkout Windows ni AST nativo de Windows si el propio informe lo deja pendiente. |

## 1.1 SHA-256 de originales preservados

| Original | Bytes | SHA-256 |
|---|---:|---|
| `SMOKE18_LAUNCH_GATE_AUDIT_20261128.md` | 3.181 | `cf49ebdcae5aa3458759f4740918716e59d0b980975d05cdd2d71b5ef3637e17` |
| `SMOKE18_LAUNCH_GATE_AUDIT_20261128.json` | 6.441 | `09458720b2b73555d0b4d742c07519d37c70b6bfb1f896634324791c3fba863a` |
| `SMOKE18_EVIDENCE_RECONCILIATION_20261128.md` | 17.596 | `09fd0653c053e6fc8db1ea5e3aa19bfbad01736cfe12e23833f9dc8aae858e57` |
| `SMOKE18_EVIDENCE_RECONCILIATION_20261128.json` | 12.880 | `e6cee01493fdbcb9507e433e512bc2187d63773cba73c157056746c03ecbd972` |
| `SMOKE18_MEDIA_INPUT_REVALIDATION_REPORT_V1.md` | 2.887 | `9233c899f62242e61e45044f6726bce522b5c52c18d68ca64785678deb6f953a` |
| `CHALLENGE_AUDITOR_PIN_REPAIR_EXPERIMENT_20261128.md` | 1.918 | `9a5a8f8e89bcef07817c21ebd3dea6afdc5eaf5fcdd42ae486753e6936e16b36` |
| `SMOKE18_FAMILY_EXECUTOR_GAP_MATRIX_20261128_V1.md` | 7.793 | `b220659ba14d474dcdd3c752344c6cc7f7e3e2a9f2732bd3a00214b9fd567aa9` |
| `SMOKE18_RUNNER_V2_STATUS_AND_NEXT_WORK_20261128_ORIGINAL_LIBRARY_SOURCE.md` | 9.326 | `75c77fc397f6ee81a43e82eadbc0cbbc0c388cbce090160d1e02ce302527c554` |
| `OPERATOR_TRANSCRIPT_20261128_105349.txt` | 47.394 | `7e3259f7d53d6ac2cbfaa69d5e9b5c935755fdbd22832377a25b62c075d7995a` |
| `SMOKE18_FORENSIC_VERIFY_V1.py` | 27.713 | `7ac60b90bc7869694da406feda74843a4af18196ce4cd0e29a886803d63bbdfa` |

Los tamaños y hashes corresponden a los bytes fuente recuperados de la Biblioteca antes del empaquetado. `SHA256SUMS_INDEPENDENT_AUDITS_20261129.txt` enumera estos diez originales independientes; el manifest general del overlay registra además el tamaño y SHA-256 de todos los payloads, incluidos JSON auxiliares y logs preservados.

## 2. Cronología y autoridad de los hallazgos

### 2.1 Reconciliación forense del snapshot

La reconciliación de evidencias del 28/11 informa dos ejecuciones independientes de `SMOKE18_FORENSIC_VERIFY_V1.py`, cada una con 68/68 PASS y cero FAIL. Los dos JSON de salida son byte-equivalentes, SHA-256 `283301dc053978d3200b5d4a4050a6111694bf3a7e13a5fb15b190426e4591c5`. Se inspeccionaron recibos/manifests, sin ejecutar Godot, FFmpeg o FFprobe y sin producir medios ni escribir el checkout activo.

La auditoría reconoció tres resultados terminales de familia con evidencia, pero no Smoke18 cerrado: `E6_ACCEPTED=0/18`, matriz no congelada, G4 bloqueado y G5 no autorizado.

### 2.2 Launch Gate — decisión bloqueada

`SMOKE18_LAUNCH_GATE_AUDIT_20261128` concluyó que no debía lanzarse el Smoke18 audiovisual completo. Entre los bloqueos: ausencia de un AV executor común para las 18 filas, manifest G4 sin armar, policy draft que desactiva dispatch/media, row-level reuse/output roots/timeouts/QA no congelados, cierre de colorimetría Loop pendiente y ejecutores audiovisuales Challenge/Drill incompletos.

La auditoría inspeccionó el ZIP/snapshot suministrado y el development drop. El ZIP de snapshot no llevaba los medios binarios de Drill/Loop. Esa limitación debe leerse junto al resultado local posterior.

### 2.3 Revalidación del checkout Windows — corrige la lectura de ausencia de medios

El transcript operator `Texto pegado(20261128-105349).txt` documenta una ejecución en el checkout local con:

- `status=PASS_SOURCE_MEDIA_REVALIDATION`, exit 0 y `blockers=[]`.
- `external_processes_invoked=0`, `media_created=0`, `project_files_written=0`.
- Loop: 6/6 MP4 de fuente, 12/12 manifests JSONL, 3.990 source frame records + 3.990 composite frame records y 7.980 PNG presentes con hash válido.
- Drill: 6/6 receipts E4C, 6/6 MP4 gameplay y 18/18 WAV A/B/C.

Por tanto, el diagnóstico “los binarios no existen en el checkout” queda corregido. El enunciado correcto es: “los binarios estaban ausentes del snapshot auditado, pero sí estaban presentes y fueron rehasheados en el checkout vivo del operador”. El transcript es evidencia aportada por el operador; este entorno de empaquetado no releyó los binarios de Windows.

### 2.4 Defecto de esquema Drill V1 y reconciliación V2

El receipt E4C usa `native_source.mp4`, `native_source.mp4_sha256`, `native_source.mp4_bytes`; la matriz usa `historical_E4C_evidence.native_source.path`, `.sha256`, `.bytes`. V1 no normalizaba esos campos y además no propagaba de forma global un bloqueo de fila. V2 realiza el mapeo explícito y exige 6/6 filas sin bloqueos. La reconciliación independiente informa 6/6 mapeos MP4 y 18/18 mapeos WAV, SHA del reporte `2774bc378a3fd0c5788ced6b6aa1f172d680b491959bbc363847981767471a11`.

La corrección del comparador y sus pruebas no deben presentarse como una nueva ejecución nativa de V2 en el Windows del operador. El handover mantiene esa distinción.

## 3. Evidencia terminal que no se repite

| Gate / familia | Run o referencia | Resultado terminal | Acción |
|---|---|---|---|
| G0 A.3 | `G0A3_20261127T164951Z_CE264929` | PASS; receipt `a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4` | No repetir |
| Challenge G2 | `E6CHALLENGERB_20261126T162227Z_8A803EE5` | 18/18 `PASS_TEST_ONLY`; receipt `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94` | No repetir |
| Loop LSEQ | `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` | 3.990 source + 3.990 QImage; receipt `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f` | No repetir |
| Drill E4C readback | `E6CDREADBACK_20261125T191800Z_FCEBD2BB` | 6 receipts / 91 pins por fila / 1.680 checks; receipt `04ea287ac6043a12de7aa2e0b7d0dee5847ed0dd69e3ebd534fe15b289f52867` | No repetir |
| G3 CLI | `G3CLI_20261127T205708Z_1D456212` | PASS readback/preparación CLI; receipt `f34b9b7fbd9fc822e686e82f0567b4a2d0e30bd1dd3ad76a8a1b55e08b488e9e` | No repetir |

## 4. PLAN/READINESS histórico y su alcance

- PLAN Runner V2: dos ejecuciones con 268/268, 22/22 pins y 5/5 receipts. Receipt SHA: `bace4d46c4a76bb80eb8451533a058420aa8c03a9de39ff93852709f24809c89` y `533db1cb3f95f1d670ab83cee3ccb3803e1744422663796216d039906770895c`.
- Orchestrator V1: dos ejecuciones históricas produjeron 18 filas bloqueadas, READY=0, G4 blocked y G5 not authorized. Eran lecturas del snapshot staged incompleto; no deben prevalecer sobre el transcript posterior del checkout activo.
- Orchestrator/READINESS V2 y media auditor V2 fueron parte del paquete de desarrollo/documentación V2, no de esta fase de sustitución de Make_zip. No afirmar que sus ejecutables están instalados por este ZIP.

## 5. Validación histórica del paquete anterior y error final del operador

El paquete de desarrollo del 28/11 pasó una validación independiente sobre un clon aislado: dos Verify del paquete, Apply sandbox, pruebas 57/57 en dos procesos y rollback sandbox. La validación no demostraba instalación real en el checkout.

El intento posterior del operador en Windows falló tanto en `Verify` como en `Apply`, con `APPLY_FAILED_ROLLED_BACK` y un `FileNotFoundError` relativo al temporal de `SMOKE18_EXECUTION_MANIFEST_DRAFT_V1.json` dentro del harness. El mensaje `removed=44` indica que el intento de sandbox retiró los archivos que había creado. La línea `SMOKE18_DAY28_OVERLAY=PASS_INSTALLED_ADD_ONLY`, emitida a continuación manualmente pese a los exits 1, no es evidencia válida de instalación. Estado: `OVERLAY_NOT_INSTALLED`.

No se debe reintentar ese instalador ni contabilizarlo como PASS. El overlay documental actual no depende de él.

## 6. Resultado autorizado y próximos pasos

- `E6_ACCEPTED=0/18`.
- Matriz V4: candidata no congelada.
- `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
- Mantener CLI-first. No añadir requisito GUI antes de Smoke18.
- Obtener un snapshot reciente producido por `Make_zip.ps1` AI_WORK_SNAPSHOT_V2.
- Tras comprobarlo, reconciliar código, documentación y fuentes del checkout actual y diseñar los tres ejecutores AV con contratos explícitos. Solo después se podrá preparar la aprobación independiente de G4 y, más adelante, G5.
