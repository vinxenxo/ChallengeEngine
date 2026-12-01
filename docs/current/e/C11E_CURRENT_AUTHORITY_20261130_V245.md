# C11-E Current Authority V245 — 2026-11-30

## 1. Implementation authority and protected boundaries

The sole implementation authority remains the active Windows checkout:

`C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

The 29-Nov snapshot is read-only context; never extract it over the active checkout. `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`.

Immutable / protected pins:

- C11-C freeze manifest: 796,318 bytes, SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 V2 policy: 12,996 bytes, SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.
- `AGENTS.md`: 4,181 bytes, SHA-256 `3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5`.
- `.continue/rules/CONTINUE.md`: 2,176 bytes, SHA-256 `09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728`.

The operator's read-only live preflight on 30-Nov verified all nine rows (the four pins above, E4C visual consumer/execution/requalifier, E6 fixture and Matrix V4) as `9/9 PASS`; both intended new code/test destinations were `ABSENT`, with zero collisions. The initial D4.8 expected constant contained a malformed 65-character value; it was corrected in the in-memory audit object only. The actual D4.8 file was unchanged and matched the independently recorded 64-character SHA above.

## 2. Baseline and identity evidence

- Snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261129_193035_337_3ca96eb0.zip`, 70,743,160 bytes, SHA-256 `ea2ee4ccf56ddb420a78de16c66fa8d648d5157f7cec21418ff5bd29c32bef83`, receipt SHA `00fa72cd9728733b3354d331fcc1b010becbe6b97f5009cda32aafc3a211d27c`.
- Snapshot integrity recheck: 29,453/29,453 manifest payload sizes and hashes PASS; 29,455 ZIP members including the manifest and one snapshot README; CRC PASS. This does not turn the partial media export into a full mirror (8,673 media inventory-only; 214 path-length omissions).
- V3 row ledger: `SMOKE18_ROW_RECONCILIATION_AUDIT_ONLY_20261130_V3.json`, SHA `ecad8349a82d754e5a7fe47aba19900da8e95c1395f7730e416ab1ad7fc8cdb9`.
- Matrix V4 candidate: 151,984 bytes, SHA `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7`; stored/recomputed root identity `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`.
- Independent Matrix identity record: 18/18 row hashes + matrix root = 19/19 matched; still `CANDIDATE_NOT_FROZEN`.

The original historical `45/46 EXIT_2` auditor is preserved unchanged. Its bad hash constant was a 63-character malformed reference. The independent 19/19 identity record resolves Matrix identity only; it does not rewrite the old report or grant acceptance.

## 3. Accepted gates — preserve; do not rerun

- G0 A.3: `G0A3_20261127T164951Z_CE264929`, receipt `a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4`.
- G1 Loop LSEQ: `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF`, receipt `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`; report `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`; 3,990 source + 3,990 QImage frames; six-row human review PASS.
- G2 Challenge: `E6CHALLENGERB_20261126T162227Z_8A803EE5`, receipt `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94`; 18/18 nested no-media probes.
- Drill E4C: `E6CDREADBACK_20261125T191800Z_FCEBD2BB`, receipt `04ea287ac6043a12de7aa2e0b7d0dee5847ed0dd69e3ebd534fe15b289f52867`; six rows, 91 source pins per row, 1,680 historical checks.
- G3 CLI: `G3CLI_20261127T205708Z_1D456212`, receipt `f34b9b7fbd9fc822e686e82f0567b4a2d0e30bd1dd3ad76a8a1b55e08b488e9e`; terminal PREPARE_ONLY PASS, no media.
- D9 configuration-only 18/18 and C6 seed readback 6/6 remain auxiliary and outside the critical path. No D9→C6 integration.

## 4. Smoke18 row dispositions

Exactly 18 top-level rows: six Challenge + six Loop + six Drill. Challenge A/B/B_REPEAT/C are nested probes, not additional top-level rows.

| Family | Rows | Current disposition |
|---|---:|---|
| Challenge | 5 | `FRESH_REQUIRED`: CH001/002/005/006/007. |
| Challenge | 1 | `REUSE_CONDITIONAL_ANCHOR_ONLY`: CH004 E4A.7 anchor; audio listening and E6 fixture consumption remain open. Preserve original 1,801/1,803 Hydration history. |
| Loop | 6 | `BLOCKED`: historical MP4 choice applies only to the first source-binding test overlay; final E6 source branch and color/resampler remain open. LSEQ is separate test evidence, not fallback. |
| Drill | 6 | `REUSE_NATIVE_COMPONENTS_ONLY`: 6 receipts + 6 native gameplay MP4 + 18 WAV = 30 component checks, as operator evidence dated 30-Nov. Historical E4C final MP4s are not final E6 outputs because copy differs. |

## 5. Drill adapter implementation candidate V1

A new D-owned file is packaged as a candidate, not yet installed in the live checkout:

`tools/c11d/d9/c11e_e6_smoke18_drill_editorial_consumer_v1.py`

Its only CLI mode is `plan-only`. It checks pinned source/evidence identities, V3/bindings/Matrix cross-links, six historical E1 intent/E4C receipt pairs, and 30 distinct source components (receipt + native MP4 + WAV A/B/C for each row). It deep-copies the historical E4C plan, preserves old visible text in provenance, binds the exact TEST_ONLY fixture strings, rehashes the derived plan and calls the existing E4C `validate_plan()`.

The adapter calls only `build_composition_plan_for_existing_media(...)`; it does not call ordinary `build_composition_plan()`, the E4C full request executor, `compose_frame()`, any frame decoder, subprocess, renderer, encoder or muxer. It writes only six PLAN_ONLY plan JSONs, report, receipt and sidecars under the dedicated test evidence root. `visual_fixture_consumption=NOT_PROVEN_NO_FRAMES_COMPOSED` remains explicit.

The E4C visual consumer, execution module, historical requalifier, E1 intents, receipts, fixture, Matrix, C11-C and D4.8 remain read-only. The adapter verifies 30 source component pins before and after preparing plans, verifies intent file hashes before/after, and re-verifies source anchors. Duplicate source paths are rejected; evidence files use exclusive create semantics.

## 6. Test and validation evidence for this package candidate

- Adapter and focused tests compile under container Python 3.13.5.
- Focused suite: 10/10 PASS in an isolated Linux test tree. These are adapter logic/static unit tests; this is not a Windows integration test or a six-row PLAN_ONLY execution.
- The 29-Nov snapshot does contain the exact pinned requalifier at `tools/c11d/d9/REQUALIFY_C11E_E4C_DRILL_AV_FROM_EXISTING_EVIDENCE_V2.py` (39,252 bytes; SHA `91399fc9341d01e10e1bbe7cdcf093e19ad4074afbf9fca2ec47c20492babebb`). The initial V1 adapter/manifest path spelling was wrong (`c11e_e4c_drill_visual_composition_requalifier_v2.py`) and the first external Verify correctly stopped on `PROTECTED_SOURCE_MISSING` before any Apply. V1.0.1 corrects that path only and adds a regression test. PySide6 is unavailable in this container; target `prepare_six_plans()` remains untested here.
- Native Windows PowerShell 5.1 AST: `NOT_EXECUTED` here. `install.ps1` and `rehearse.ps1` are not target-validated until their own AST self-checks and the full external rehearsal run on the user's Windows PowerShell 5.1 environment.
- No installer rehearsal, live plan-only invocation or checkout mutation has been performed by this package build.

## 7. Add-only overlay and next mandatory external preflight

Package `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_20261130.zip` is an add-only candidate. `install.ps1` has `Verify`, `Apply`, and `Rollback`, but `Apply` is intentionally restricted to a marked isolated rehearsal clone and rejects the active checkout. `rehearse.ps1` is the only offered next entrypoint: it verifies exact ZIP+sidecar+manifest members, hashes, live pins, all payload/destination paths and collisions; clones the checkout into a short isolated staging path; rehearses first add, second idempotent apply, rollback, divergent-collision rejection and failure-injection rollback; then removes staging on PASS and emits an external receipt. On failure it preserves the staging tree for diagnosis.

The rehearsal is not to be run over the active checkout, and the ZIP is never to be extracted over the active checkout. This build host has no `powershell.exe` or `pwsh`; `TARGET_PS51_AST=NOT_EXECUTED`. Run the supplied rehearsal helper in native Windows PowerShell 5.1 and retain its receipt. Do not apply the overlay to the active checkout based solely on this package build.

## 8. Global governance and next order

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; renderer/FFmpeg/FFprobe/audio/mux/dispatch/media `OFF`; `release_authority=NONE`.

Next: (1) native PowerShell 5.1 AST + external exact two-pass rehearsal; (2) independently review rehearsal receipt and package source; (3) obtain a separate operator decision before any active-checkout add-only installation (the current installer does not permit it); (4) run the adapter's no-media six-row PLAN_ONLY readback in the active target environment; (5) keep Challenge and Loop gaps as described by V3; only after all 18 family predicates close may G3b/Matrix freeze and then G4 be prepared. G5 remains separate.

## 9. Supersession

V244 supersedes V242 only for the 30-Nov read-only preflight correction/result, exact adapter candidate scope, unit-test evidence and external rehearsal requirements. It does not change V242's family predicates, accepted gates, immutable pins or product/release governance beyond these narrow facts.


## 10. V1.0.1 installer path-pin hotfix

The initial native rehearsal attempt of overlay V1 was stopped during read-only installer Verify by `PROTECTED_SOURCE_MISSING`. The package's requalifier pin used an invented lowercase path; the actual existing source path is `tools/c11d/d9/REQUALIFY_C11E_E4C_DRILL_AV_FROM_EXISTING_EVIDENCE_V2.py`, matching 39,252 bytes and SHA `91399fc9341d01e10e1bbe7cdcf093e19ad4074afbf9fca2ec47c20492babebb`. V1.0.1 changes only the adapter source-pin string, protected-source manifest path and documentation, and adds a regression test. It does not alter the E4C source. No Apply was reached, and active checkout writes remain zero. The first script invocation was also initially blocked by Windows downloaded-file marking; the operator used `Unblock-File`. Corrected V1.0.1 native PS 5.1 AST/rehearsal is still pending.

V244 supersedes V243 only for this exact path-pin correction and failed-rehearsal disposition; all family gates and release authority remain unchanged.


## 11. V1.0.1 external rehearsal result — valid only for that staged package

The operator supplied the complete external rehearsal receipt for `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_0_1_20261130.zip`:

- Archive SHA-256: `172dd77c719af41bff23f693bf6d53c86e6d944dba63e751e117bd4991f80f85`.
- Receipt: `EXTERNAL_PREFLIGHT_REHEARSAL_C59765F461E947ABA68D02CC8EBA742A.json`.
- Receipt SHA-256: `6b10a7dc39d5a3dbad1a778e6d86653f9095477119cb16f7022d1fb51cd23932`.
- `EXTERNAL_PREFLIGHT=PASS`; ZIP/sidecar/member hashes, 9/9 source pins, 17 destinations, path budget, PowerShell 5.1 installer AST, first ADD_ONLY, second idempotent zero-add, negative collision control, owned rollback, injected-failure rollback and cleanup all PASS.
- `LIVE_CHECKOUT_MUTATED=FALSE`; no media/runtime/Godot/FFmpeg/FFprobe/audio/mux/dispatch; `release_authority=NONE`.

This receipt proves only the V1.0.1 isolated-clone rehearsal and its read-only live verification. It does not grant permission to install V1.0.1, does not authorize any other archive SHA, and is not accepted by the new V1.1.0 active-install contract. V1.0.1's `ACTIVE_CHECKOUT_INSTALL_DISABLED_IN_V1_STAGED_REHEARSAL_INSTALLER` remains an explicit boundary. `LIVE_CHECKOUT_INSTALL=NOT_EXECUTED`.

## 12. V1.1.0 active-install contract candidate — separate authorization boundary

Package candidate: `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_1_1_20261201.zip`. Its installer contract distinguishes:

1. `Verify`: read-only on the exact active checkout, reports the live destination and nine protected-source pins.
2. `Apply / STAGED_REHEARSAL`: permitted only on the canonical short clone path `%SystemDrive%\CE1\<32-hex-GUID>\c`, with a run-ID-bound marker and approval string. The supplied rehearsal helper is limited to this profile and never calls active `Apply`.
3. `Apply / ACTIVE_CHECKOUT`: requires all of the following independently: `TargetProfile=ACTIVE_CHECKOUT`; `ProjectRoot` equal to the manifest's compiled active root `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`; a separately supplied `ExpectedActiveRoot` matching that exact root; a V2 external rehearsal receipt whose SHA sidecar, archive SHA, root, native PowerShell 5.1, live read-only verification, staged two-pass result, rollback and cleanup all validate; and a manual `ApprovalText` bound to the exact archive SHA, active root and external receipt SHA.
4. `Rollback / ACTIVE_CHECKOUT`: separately requires `TargetProfile=ACTIVE_CHECKOUT`, exact expected root and a rollback approval bound to the exact install-receipt SHA and active root. Only receipt-owned postimages with exact hashes and empty transaction-owned directories can be removed.

The external rehearsal receipt is **not** an authorization. Its V2 schema explicitly records `active_install_authorization=NOT_GRANTED_BY_REHEARSAL` and `active_checkout_install=NOT_EXECUTED`. The active installer requires a separate operator-issued approval string; this package build does not issue that approval. A V1 receipt cannot satisfy the V1.1.0 active receipt schema or archive hash binding.

The active-install authorization template, to be used only after an explicit operator decision, is:

`AUTHORIZE_C11E_DRILL_ADAPTER_ACTIVE_ADD_ONLY_V1|<archive_sha256>|<active_project_root>|<preflight_receipt_sha256>`

The active rollback template is separate:

`AUTHORIZE_C11E_DRILL_ADAPTER_ACTIVE_ROLLBACK_V1|<install_receipt_sha256>|<active_project_root>`

These templates are contract syntax, not current approval. No active Apply or Rollback has been executed. The new package still requires its own native Windows PowerShell 5.1 AST and external exact-package rehearsal; these have not been run in this build environment. Even after those tests pass, install approval remains a separate operator decision.

`E6_ACCEPTED=0/18`; Matrix V4 remains `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

## 13. Current next step

Run `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1` externally against the exact V1.1.2 ZIP and sidecar. Review its V2 receipt and sidecar, including the before/after live read-only Verify equality. Do not execute active Apply from the rehearsal helper. After receipt review, the operator may decide separately whether to issue the exact hash/root/receipt-bound active-install authorization. After any future install, the adapter still requires its separate six-row target `PLAN_ONLY` execution; visual fixture consumption remains unproven.


## 2026-12-01 V1.1.1 path-budget correction

The V1.1.0 external rehearsal was blocked before writes by two operational temporary paths (224 and 226 chars). V1.1.1 shortens the versioned history destination folder to `DRILL_E6_INSTALL_V111`; the manifest limit remains 220 chars. This is a package rebuild, not a rehearsal pass. Require native Windows PowerShell 5.1 AST and fresh external rehearsal for the exact V1.1.1 archive/sidecar. Active install remains separately unauthorized. Baseline is the operator snapshot dated 2026-12-01, SHA `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`.


## 2026-12-01 V1.1.2 staged-rollback correction

The operator's V1.1.1 external rehearsal stopped at staged rollback with `STAGED_ROLLBACK_MUST_NOT_CARRY_ACTIVE_ROOT_CONFIRMATION`; no active checkout Apply was performed. The V1.1.2 installer dispatch explicitly supplies an empty `ExpectedRoot` when `TargetProfile=STAGED_REHEARSAL`. It continues passing the operator-confirmed exact root for `ACTIVE_CHECKOUT`; active rollback still requires the distinct install-receipt/root-bound approval. Use `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1` and only the exact V1.1.2 archive/sidecar. Its native PowerShell 5.1 AST and external rehearsal remain pending. The prior V1.1.1 stage is preserved for diagnostics and is not reused. Active install remains `NOT_AUTHORIZED`; `E6_ACCEPTED=0/18`; `release_authority=NONE`.


## 2026-12-01 V1.1.3 direct-checkout installer correction

V1.1.2 is superseded after its external helper attempted to recursively copy the complete active checkout via `robocopy /E` and failed with `ROBOCOPY_EXIT_9`. That behavior violated the operator's explicit no-copy constraint. Do not rerun V1.1.2 or its helper. V1.1.3 uses the uniquely named `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`. It reads and hashes the ZIP directly without extracting it, verifies nine pins and 21 destination preimages against the single active checkout, and streams the 21 ADD_ONLY payloads directly to that same checkout only after a separate receipt-bound authorization. No full checkout copy, clone, mirror, stage, `robocopy`, `Copy-Item` or `PackageRoot` exists. `Verify` writes only an external receipt and does not mutate the checkout. Native Windows PowerShell 5.1 AST and operator-side direct `Verify` remain pending; no active Apply was performed by the package build. This correction does not alter Smoke18 gates, adapter PLAN_ONLY scope, media restrictions or release authority.
