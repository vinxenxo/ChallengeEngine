# C11-E E6 Smoke18 Drill Editorial Consumer Contract V4 — 2026-11-30

**Status:** `IMPLEMENTATION_CANDIDATE_PLAN_ONLY_PATH_PIN_HOTFIX_NOT_TARGET_VALIDATED`  
**Authority:** active Windows checkout only; snapshot and evidence ledgers are read-only.  
**Purpose:** define the exact no-media boundary and handoff for the candidate six-row Drill adapter.

## 1. Scope and non-goals

Scope is exactly `E6-DR-01` through `E6-DR-06`, six top-level Smoke18 Drill rows. Challenge nested A/B/B_REPEAT/C probes are out of scope. This adapter produces six derived plan records only. It does not compose QImages, decode video, produce a silent visual, mux audio, generate gameplay/music, invoke FFmpeg/FFprobe/Godot/renderer, or dispatch.

This adapter does not grant E6 acceptance, Matrix freeze, G4, G5, production dispatch or release authority. It is not the Smoke18 18-row coordinator.

## 2. Exact immutable/read-only input identity

Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

Read-only snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261129_193035_337_3ca96eb0.zip`, 70,743,160 bytes, SHA `ea2ee4ccf56ddb420a78de16c66fa8d648d5157f7cec21418ff5bd29c32bef83`.

The candidate adapter pins these inputs by exact relative path, byte length and SHA-256:

| Input | Bytes | SHA-256 |
|---|---:|---|
| `release/C11C_FREEZE_PACKAGE_MANIFEST.json` | 796318 | `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` |
| `definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json` | 12996 | `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` |
| `AGENTS.md` | 4181 | `3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5` |
| `.continue/rules/CONTINUE.md` | 2176 | `09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728` |
| `tools/c11d/d9/c11e_e4c_drill_visual_composition_consumer.py` | 79200 | `d5cd8e24c0cfdd83ec035b006c76468ed637d6babf5f0a9fcca8a93817ba1aa8` |
| `tools/c11d/d9/c11e_e4c_drill_execution.py` | 53851 | `b7cbf7bd97f76f4c2e339840fc694d3f5b0e50186ba2456e45ff00e585751abe` |
| `tools/c11d/d9/REQUALIFY_C11E_E4C_DRILL_AV_FROM_EXISTING_EVIDENCE_V2.py` | 39252 | `91399fc9341d01e10e1bbe7cdcf093e19ad4074afbf9fca2ec47c20492babebb` |
| `definitions/c11e/test_only/C11E_E6_SMOKE18_FAMILY_EDITORIAL_FIXTURE_V1.json` | 8128 | `a63aeb9b97be29c716d6ab8a1f303ef66843a5eb9fb4f972a4ac6cd89f0a78aa` |
| `definitions/c11e/test_only/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json` | 151984 | `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7` |
| `docs/current/e/smoke18/20261130/SMOKE18_ROW_RECONCILIATION_AUDIT_ONLY_20261130_V3.json` | 191408 | `ecad8349a82d754e5a7fe47aba19900da8e95c1395f7730e416ab1ad7fc8cdb9` |
| `docs/current/e/smoke18/20261130/C11E_E6_SMOKE18_DRILL_SOURCE_BINDINGS_20261130_V1.json` | 24209 | `915209820af9acce89afeecb9c17f7625b36c156f966e84dece454a9e25923fe` |

The live 30-Nov read-only preflight checked the first nine repository source pins at `9/9 PASS`; the two new code/test destinations were `ABSENT`, with zero collisions. V3 and source-binding files are included as add-only package evidence/docs. Revalidate them through adapter pins on the target checkout; no active checkout install is claimed here.

## 3. Matrix and six-row source binding

Matrix V4 remains a candidate, not frozen. Candidate file SHA: `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7`. Root identity: `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`. Independent recalculation matches all 18 row identity hashes and the root (19/19).

For each Drill row, V3 ledger, source bindings and Matrix candidate must agree on row identity, selector/family/tier, gameplay seed, timebase, music profile and component paths/bytes/SHA. The aggregate is six E4C receipt JSONs, six native gameplay MP4s and 18 family WAVs. A and B must have equal source hashes and share music seed 840001; C must have a different source hash and music seed 840002. All 30 canonical paths must be distinct; any repeated path or identity mismatch blocks.

Reuse scope is strictly `REUSE_NATIVE_COMPONENTS_ONLY`. Historical E4C final MP4s are excluded as final E6 outputs because editorial copy differs.

## 4. Row timebase and output intent (future only)

| Row | Selector | FPS | Duration | Frames | PRE | GAME | END | Profile |
|---|---|---:|---:|---:|---:|---:|---:|---|
| E6-DR-01 | tracking/tier-2 | 30 | 27 s | 810 | 90 | 630 | 90 | FLOWING_VECTOR |
| E6-DR-02 | pursuit/tier-1 | 30 | 23 s | 690 | 90 | 510 | 90 | ORGANIC_BLOOM |
| E6-DR-03 | saccade/tier-1 | 30 | 23 s | 690 | 90 | 510 | 90 | CIRCUIT_PULSE |
| E6-DR-04 | peripheral_scan/tier-1 | 30 | 23 s | 690 | 90 | 510 | 90 | ORBITAL_RITUAL |
| E6-DR-05 | tracking/tier-5 | 30 | 27 s | 810 | 90 | 630 | 90 | FLOWING_VECTOR |
| E6-DR-06 | peripheral_scan/tier-5 | 30 | 23 s | 690 | 90 | 510 | 90 | ORBITAL_RITUAL |

Future G5-controlled cardinality: six silent D visuals and 18 final A/V variants (A/B/C per row). None are created by this adapter.

## 5. Historical plan bridge

Per row, read the exact E4C receipt from the V3/binding path and the adjacent historical `e1_intent.json`. Require the accepted schema/status, CLI origin, selector/family/variant, gameplay seed, music seed and tier/family matches. The pinned E4C `build_composition_plan_for_existing_media(intent, project_root, accepted_e1_receipt, expected_existing_output_root)` is the only allowed plan builder. It validates the historical E1/receipt pair and must not dispatch or create new E1 state.

Never call ordinary `build_composition_plan()`, the full E4C execution module or request executor. Never create a new intent. Never call `compose_frame()` in this phase.

Deep-copy the E4C base plan. Preserve its original `text.visible_fields` as explicit provenance. Modify only the derived copy:

- `raw_editorial_preserved=false`;
- `visible_fields.title = "E6 · DRILL EN PRUEBA"`;
- `visible_fields.subtitle = "CONTROL DE SERIES EN PRUEBA"`;
- `visible_fields.call_to_action = "INICIAR SERIE"`;
- `phase_visibility = {PRE_ROLL:true, GAME:true, END_CTA:false, DONE:false}`;
- title field visible in PRE_ROLL and GAME; subtitle and fixture CTA visible in GAME only;
- bind fixture ID/hash, row ID, candidate Matrix row/root identity, V3/source-bindings hashes, base-plan SHA, E1 intent SHA, E4C receipt SHA and native MP4 SHA.

Recompute the canonical plan self-hash and call the pinned E4C `validate_plan()`. The fixture CTA is GAME editorial only. C11-C native END_CTA stays authoritative full-frame passthrough. Historical text remains provenance, not displayed fixture copy.

## 6. Source non-mutation and PLAN_ONLY evidence

Before and after building the six plans:

- re-verify all 11 source/authority pins (including exact V3 and source-binding docs);
- rehash exactly 30 distinct source components, receipt + MP4 + WAV A/B/C for each row;
- rehash all six original historical intent files;
- fail closed on any missing, changed, duplicated, symlinked or traversal path.

Expected output is six derived plan JSONs, one report and one receipt, each with SHA-256 sidecar, under:

`artifacts/tests/c11e/e6_drill_editorial_consumer_v1/<RUN_ID>/`

The evidence writer uses exclusive create; an existing evidence filename is a hard error. The adapter emits `visual_fixture_consumption=NOT_PROVEN_NO_FRAMES_COMPOSED`. The six plans are only a PLAN_ONLY record, not frame-level/visual acceptance.

## 7. CLI contract and no-media boundary

The only admitted mode is:

```powershell
& $PythonExe tools/c11d/d9/c11e_e6_smoke18_drill_editorial_consumer_v1.py `
  --project-root $ProjectRoot `
  --mode plan-only `
  --evidence-root (Join-Path $ProjectRoot 'artifacts/tests/c11e/e6_drill_editorial_consumer_v1')
```

The implementation has no `--render` or `--execute` switch and imports no subprocess/module process API. It does not load MP4 frames or create image/video/audio data. A successful plan-only readback still does not prove fixture pixels were consumed.

## 8. Installer, package validation and exact next step

V1.0.1 has completed its own external staged rehearsal PASS; that receipt is package-specific and does not permit active installation. The new V1.1.0 candidate includes a separate active-target authorization contract. Its manifest covers every archive member and payload, exact bytes/SHA, 9 protected source pins, path safety, `max_path_chars=220`, durable plan journal and owned-postimage rollback.

`Verify` is read-only. `Apply / STAGED_REHEARSAL` is limited to `%SystemDrive%\CE1\<32-hex-GUID>\c` with a marker and approval bound to the run ID and archive SHA. `Apply / ACTIVE_CHECKOUT` requires the exact manifest-bound active root, `TargetProfile=ACTIVE_CHECKOUT`, a separately confirmed expected root, a V2 external preflight receipt/sidecar bound to the exact archive and active root, and a separate manual approval string bound to archive SHA, root and preflight receipt SHA. Active rollback requires another approval bound to install-receipt SHA/root. The V2 preflight receipt is never an authorization; it records `NOT_GRANTED_BY_REHEARSAL` and `active_checkout_install=NOT_EXECUTED`. V1.0.1's V1 receipt is not acceptable.

This build host has no Windows PowerShell 5.1 runtime. New V1.1.0 target PS 5.1 AST and external rehearsal are `NOT_EXECUTED` and must be completed on the operator's Windows environment before considering any active-install decision. No active install is authorized by this package build. The adapter remains `PLAN_ONLY`; no target Python 3.13.14/PySide6 6.11.2 six-row execution, frame composition, visual fixture consumption or media is implied.

## 9. Stop conditions and global governance

Stop on any source pin, receipt, component, Matrix identity, plan self-hash, selector, duration, phase, path, package hash, destination collision, AST, rollback or cleanup mismatch. Preserve failed staging and evidence; do not manually clean an incomplete failure before review.

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; G4 `BLOCKED`; G5 `NOT_AUTHORIZED`; media/renderer/audio/mux/dispatch OFF; `release_authority=NONE`.


## 10. Rehearsal incident and path-pin correction (V3 addendum)

The first V1 external rehearsal stopped during installer `Verify` with `PROTECTED_SOURCE_MISSING` because the candidate adapter/manifest referred to a nonexistent normalized filename. The exact source is `tools/c11d/d9/REQUALIFY_C11E_E4C_DRILL_AV_FROM_EXISTING_EVIDENCE_V2.py` (39,252 bytes; SHA-256 `91399fc9341d01e10e1bbe7cdcf093e19ad4074afbf9fca2ec47c20492babebb`). The V1.0.1 package corrects only this path reference in the adapter pin, protected-source manifest and this contract; it does not change the E4C source. A regression test asserts the exact path, byte count and SHA. The corrected native PowerShell 5.1 rehearsal remains pending.


## 11. Active-install target profile and authorization V1 (V4 amendment)

The versioned machine-readable contract is `C11E_DRILL_ACTIVE_INSTALL_CONTRACT_V1_20261130.json` under the matching `docs/history/c11e/overlays/` record. The installer accepts only two write profiles:

- `STAGED_REHEARSAL`: canonical `%SystemDrive%\CE1\<32-hex-GUID>\c`, run-ID-specific marker and approval. The external helper is allowed to use only this profile.
- `ACTIVE_CHECKOUT`: exact root `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`, `ExpectedActiveRoot` exact match, preflight receipt V2/sidecar validation, and an approval string matching `AUTHORIZE_C11E_DRILL_ADAPTER_ACTIVE_ADD_ONLY_V1|<archive_sha256>|<active_project_root>|<preflight_receipt_sha256>`.

The preflight helper's PASS proves only the rehearsal and read-only live verification. It does not set the approval parameter. Active rollback is separately gated by `AUTHORIZE_C11E_DRILL_ADAPTER_ACTIVE_ROLLBACK_V1|<install_receipt_sha256>|<active_project_root>`. Both tokens require a separate operator decision; the package build itself does not supply them.

V1.0.1 rehearsal `C59765F461E947ABA68D02CC8EBA742A` (receipt SHA `6b10a7dc39d5a3dbad1a778e6d86653f9095477119cb16f7022d1fb51cd23932`) remains historical evidence for that staged-only package and is not accepted by the V1.1.0 active profile.


## V1.1.1 installer checkpoint — 2026-12-01

V1.1.0 preflight stopped before writes due to two operational temp paths exceeding 220 chars. V1.1.1 shortens the versioned history destination directory; no limit relaxation. Fresh PS 5.1 AST and external rehearsal are required. Adapter remains PLAN_ONLY; fixture consumption is not yet proven.


## V1.1.2 installer correction checkpoint — 2026-12-01

V1.1.1 external rehearsal stopped at staged rollback with `STAGED_ROLLBACK_MUST_NOT_CARRY_ACTIVE_ROOT_CONFIRMATION`. V1.1.2 explicitly sends an empty expected-root argument only to staged rollback validation. The `ACTIVE_CHECKOUT` path retains its exact root requirement and separate receipt-bound rollback approval. This corrects the staged rehearsal contract only; it does not authorize active installation or adapter execution, and does not prove visual fixture consumption.


## 2026-12-01 V1.1.3 direct-checkout installer correction

V1.1.2 is superseded after its external helper attempted to recursively copy the complete active checkout via `robocopy /E` and failed with `ROBOCOPY_EXIT_9`. That behavior violated the operator's explicit no-copy constraint. Do not rerun V1.1.2 or its helper. V1.1.3 uses the uniquely named `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`. It reads and hashes the ZIP directly without extracting it, verifies nine pins and 21 destination preimages against the single active checkout, and streams the 21 ADD_ONLY payloads directly to that same checkout only after a separate receipt-bound authorization. No full checkout copy, clone, mirror, stage, `robocopy`, `Copy-Item` or `PackageRoot` exists. `Verify` writes only an external receipt and does not mutate the checkout. Native Windows PowerShell 5.1 AST and operator-side direct `Verify` remain pending; no active Apply was performed by the package build. This correction does not alter Smoke18 gates, adapter PLAN_ONLY scope, media restrictions or release authority.
