# Auditoría integral del baseline Markdown — 25/11/2026

**Baseline autoritativo de referencia solicitado por el operador:** `ChallengeEngineV01_STATELESS_CHECKOUT_25112026.zip`  
**Tamaño:** 85,143,015 bytes  
**SHA-256:** `0575704d199e3fe4a1ce917e8521fc649c504565b62bf2c72cf4662196757cbc`  
**Miembros ZIP:** 25,490 · **CRC:** PASS

## 1. Alcance y método

Se enumeraron y leyeron los **3,760 archivos `.md`** existentes en el ZIP. No se limitó la búsqueda a `docs/current`: incluye raíz, `.continue`, `docs`, `prompts`, `tools`, `tests`, `artifacts`, código, perfiles, definiciones y documentación histórica. Para cada archivo se calculó SHA-256 y se registró ruta, bytes, fecha interna del ZIP, líneas, palabras, H1, fences, enlaces relativos y marcadores de estado. La codificación UTF-8 se validó en todos.

El corpus Markdown original completo está incluido sin modificación en `C11E_BASELINE_MARKDOWN_CORPUS_20261125.zip`, con su ruta original. Los CSV y JSON permiten comprobar el resultado por archivo.

**Límite declarado:** el examen automatizado cubre contenido, estructura, hashes, duplicados, referencias y marcadores en los 3.760 documentos. La interpretación de autoridad/roadmap se hizo mediante lectura cruzada de los documentos rectores actuales y closeouts de E4/E5; no afirmo una lectura crítica humana línea por línea de cada duplicado o nota histórica. Los 3.760 archivos sí están incluidos y fingerprinted.

## 2. Inventario cuantitativo

| Métrica | Resultado |
|---|---:|
| Markdown leídos | 3,760 |
| Tamaño Markdown | 26,868,107 bytes |
| Huellas SHA-256 únicas | 3,498 |
| Grupos con duplicados exactos | 181 |
| Copias redundantes adicionales | 262 |
| Errores UTF-8 | 0 |
| Archivos Markdown vacíos | 3 |
| Sin H1 | 25 |
| Fences de código impares | 2 |
| Enlaces relativos no resueltos | 28 |
| Fuentes de enlaces no resueltos | 1 |
| `docs/current/e` | 998 |
| Familias de nombres en `docs/current/e` (fecha/versión normalizada) | 179 |

### Distribución por carpeta superior

- `.continue`: 4
- `<root>`: 28
- `artifacts`: 198
- `assets`: 4
- `c11c-suite`: 6
- `challenges`: 1
- `core`: 31
- `definitions`: 9
- `docs`: 2,980
- `evidence`: 1
- `profiles`: 8
- `prompts`: 386
- `release`: 2
- `schemas`: 1
- `tests`: 70
- `tools`: 31

### Marcadores encontrados (ocurrencias / documentos que los contienen)

- `BLOCKED`: 5,147 ocurrencias / 1,783 documentos
- `NOT_YET`: 886 ocurrencias / 472 documentos
- `PENDING`: 5,296 ocurrencias / 1,025 documentos
- `PLACEHOLDER`: 25 ocurrencias / 23 documentos
- `TODO`: 43 ocurrencias / 37 documentos


Los marcadores `BLOCKED` y `PENDING` aparecen de forma abundante porque muchos documentos son contratos/recibos históricos con estados deliberadamente bloqueados. No equivalen a defectos actuales ni a tareas abiertas sin clasificar. `TODO` y `PLACEHOLDER` requieren revisión por contexto; no se deben borrar masivamente.

## 3. Hallazgos de calidad documental

- **Duplicados exactos:** 181 grupos; 262 copias adicionales. Se conservaron todas las rutas: pueden ser snapshots intencionados y no deben eliminarse automáticamente.
- **Markdown vacío:** `docs/current/web/BRIEFS.md`, `docs/current/web/CURRENT.md`, `docs/current/web/PROMPT.md`. Son stubs de web; no tienen cuerpo que auditar.
- **Sin H1:** 25 archivos; se concentran en contratos C11 históricos, READMEs antiguos, notas de brainstorm y BUILD_VALIDATION. No se consideran por sí solos fallos de contenido.
- **Fences impares:** `docs/history/reference/contracts/DATA_MODEL_V0.1.md` (5 líneas), `docs/history/reference/contracts/DOMAIN_MODEL_V0.1.md` (7 líneas); ambos son contratos históricos V0.1. Quedan señalados, no corregidos.
- **Enlaces relativos no resueltos:** los 28 destinos detectados proceden exclusivamente de `docs/current/d/C11D_DOCUMENTATION_CATALOG_GENERATED.md`. Son referencias a manifests/README de overlays que no están en el ZIP de checkout; no hay evidencia de 28 enlaces rotos repartidos por el repo. Se conserva la lista exacta en `audit_summary.json`.
- **UTF-8:** cero errores en 3.760 archivos.

## 4. Autoridad documental efectiva y contradicciones

### Documentos rectores actuales por fecha interna del ZIP

Los documentos más recientes de autoridad relevantes en `docs/current/e` son:

| Documento | Fecha ZIP | SHA-256 |
|---|---|---|
| `C11E_CURRENT_AUTHORITY_20261124_V7.md` | 2026-11-24 22:22:20 | `689acc81032f0fb9e0ac1e168e51c08bbed7039cb65e0536e016b0c7ed1180b8` |
| `C11E_E6_SMOKE18_EXECUTION_ROADMAP_20261124_V7.md` | 2026-11-24 22:22:20 | `c030a519d34ae8e47b3cfbfebcaf301e02579a9d1eec9429758a72a1101ac318` |
| `C11E_LOOP_SEQUENCE_INCIDENT_REGISTER_20261124_V5.md` | 2026-11-24 22:22:20 | `d6c3aba5acae6fb0638ccbde9e5a38d76ffe50393da797773b1cd3d8104879f8` |
| `C11E_E6_PHASE_LEDGER_20261124_V38.md` | 2026-11-24 19:24:08 | `e616a5d2ad52785c3310892d2b588d5886eaaa27a22f993aaf500a3b7b85cd32` |
| `C11E_E6_SMOKE18_EVIDENCE_LEDGER_20261124_V12.md` | 2026-11-24 19:24:08 | `bdfe7c423d33a4ff8d532a5e6d506f8296ca9087f3b2b43a360631b3c6821e7a` |

The authority V7 and Smoke18 roadmap V7 have later ZIP timestamps than phase ledger V38 and evidence ledger V12. The latter ledgers still say `Smoke18 NOT STARTED` and describe the pre-L4/QImage state. They are stale relative to the later authority and must be superseded by new ledger revisions; old versions remain historical.

### Root instruction conflict

`AGENTS.md` V18 and `.continue/rules/CONTINUE.md` V18 still describe E2/V9 work as current and instruct Git branch/HEAD/status verification. That conflicts with the later E6 authority and the operator's standing `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED` rule. These instructions must be reconciled so a new work window does not restart E2 or run Git bookkeeping.

### Version naming is not authority by itself

The repository contains hundreds of versioned current/history copies. Highest V-number is not enough to select the truth. This audit ranks current E files by ZIP member timestamp and then reconciles them against runtime receipts and current operator messages. Historical/duplicated documents remain read-only evidence unless a newer signed/hashed authority supersedes them.

## 5. Roadmap: true current point

**Project phase:** E6 Smoke18, active. **Smoke18 acceptance:** 0/18. **Matrix frozen:** no.

| Phase | Current state | Meaning |
|---|---|---|
| E0 | closed | Foundation and baseline governance |
| E1 | PREPARE_ONLY | Shared service exists, but family production adapters remain `NOT_CONNECTED_E1` |
| E4A Challenge | accepted in declared scope | Does not imply E6 row A/V acceptance |
| E4B Loop | accepted in declared scope | Does not imply complete Loop sequences or Smoke18 acceptance |
| E4C Drill | accepted in declared scope | Does not imply E6 Drill readbacks |
| E5 | `PASS_CLOSED_TEST_ONLY` | GUI/CLI and visible Qt test behavior only; not a production-connected factory |
| E6 Smoke18 | active, 0/18 accepted | 6 Challenge + 6 Loop + 6 Drill audiovisual rows |
| E7 Matrix101 | pending | 54 Challenge + 27 Loop + 20 Drill; 99 provisional while CH008/009 held |
| E8 | pending | Historical C→E regression, independent acceptance, immutable freeze and separately governed cutover |

### Challenge (6 rows)

- 18 static A/B/C envelopes and 117 vectors exist; runtime/editorial readback is still outstanding.
- Five fresh Challenge A/V groups remain.
- CH004 is conditional on exact predicates and review.
- CH003 is excluded because of the gameplay-seed collision with CH004.
- CH008/009 are held: 11-second declaration versus a 12-second phase sum.

### Loop (6 rows)

- L4's six frame-zero QImage images were operator visually accepted 6/6 on 2026-11-24; this is only frame-zero review.
- LSEQ full-timebase attempted one run on 2026-11-24 21:26:07 UTC. Godot import succeeded. Capture Godot process exited 1 at `CaptureLoopFullSequence.gd:260` with `Cannot infer the type of "source_rgb24"`; no source PNG, no QImage compositions.
- V6 installer failed before writes because the expected preimage digest in its package manifest is 62 hex characters, while the actual V5/baseline file is 64 hex characters and matches the correct digest. No checkout file was modified by the V6 installer.
- Loop source-closure receipt: 116 PASS, 2 PENDING, 0 FAIL; `L2_ready=false`; real RGB24 buffers absent; colorimetry undeclared; resampler/operator visual review pending. Full-timebase PNG capture is a necessary proof but does not alone close the Loop Smoke18 A/V row.

### Drill (6 rows)

- Six historical closeouts remain reuse candidates only. Six row-level runtime/editorial readbacks and exact predicates/receipts remain to be reconciled for Smoke18.

### E6 ordered work

1. Correct LSEQV6's malformed preimage hash in the package manifest, add an explicit SHA256-64-width preflight and a regression test, and validate all preimages/postimages against the 25-Nov checkout baseline before offering the overlay.
2. On Windows PS5.1/Python 3.13.14, install the correction. Do not repeat accepted L4, LSEQV3 tests 1–39 or LSEQV5 tests 40–42.
3. Obtain new exact-hash approval because the policy/manifest/runner changed. The consumed authorization `ec795dc7241be0d250c21ece3a2b50d144ca58f97bac93875cbf5e87965dd8e1` must never be reused.
4. Run one guarded three-process chain: Godot import, non-consuming GDScript `--check-only`, then one-shot authorized capture. Only consume after import and script parse succeed. Preserve logs and receipts.
5. Inspect 3,990 source frames, 3,990 QImage compositions, contiguous PTS, exact frame-zero identity, hashes and all six full-sequence visual reviews. Resolve 2 pending source-closure gates (colorimetry and resampler/visual review) rather than asserting acceptance from PNG counts.
6. Complete Challenge and Drill runtime/editorial/A/V predicates; only then freeze all 18 rows.
7. Prepare a separate Smoke18-only D4.8 successor/manifest/authorization for A/V and media; never modify D4.8 V2.
8. Execute authorized A/V, native family audio, FFmpeg mux and FFprobe QA, then operator visual/listening review for all rows.

## 6. What must still happen before C11-C can be replaced as video factory

C11-C 2.19.12 remains the only production factory. D+E cannot replace it merely because Smoke18 passes. Required: E1 service no longer PREPARE_ONLY; the one shared GUI/CLI service connects the three family adapters; D consumes presentation/editorial at existing family boundaries; each family keeps its grammar, binder, timeline and correct native music; gameplay/music seeds remain independent; production visual + audio + authorized mux + FFprobe/audio QA + receipts + recovery + dispatch are tested; E6, E7 and E8 all close; independent acceptance and immutable D+E baseline are created; a separate governance decision authorizes the cutover.

## 7. Time in phase (measured from dated docs/evidence)

- E6 Smoke18 is documented as active from 2026-11-16. At 2026-11-25 this is **9 calendar days elapsed**. It is not true that there was zero progress: E5 closed, E4 family scopes were accepted and L4 frame-zero visuals were accepted. It is true that E6 still has **0 accepted rows**.
- L4 source work has been active since 2026-11-20: **5 calendar days elapsed**.
- LSEQ full-timebase packaging and first failed runtime were on 2026-11-24. The first actual runner failure was at 21:26:07 UTC (22:26:07 Europe/Madrid). As of 2026-11-25 13:13 Europe/Madrid, that specific blocker had lasted approximately **14 h 47 min**, not nine days.

## 8. Immutable governance and operational rules

- C11-C frozen manifest: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` (796,318 bytes) unchanged.
- D4.8 V2: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` (12,996 bytes), immutable and BLOCKED.
- No protected C11-C generators/mechanics/core audio/manifest changes; no sixth module; no parallel Producer/binder/adapter.
- Evidence/baseline ZIPs are references only. Never extract over the active checkout.
- No Git state checks; commits are operator-managed; enforce source-file SHA pins.
- Windows PowerShell 5.1; Python 3.13.14; PySide6 6.11.2.

## 9. Files shipped with this audit

- `markdown_inventory_3760.csv`: one row for every Markdown file with exact SHA-256 and structural findings.
- `duplicate_markdown_groups.csv`: every exact-hash duplicate group and paths.
- `audit_summary.json`: machine-readable totals, anomalies, link destinations and recent current-E docs.
- `C11E_BASELINE_MARKDOWN_CORPUS_20261125.zip`: all 3,760 original Markdown files at original archive paths plus these audit indexes.
