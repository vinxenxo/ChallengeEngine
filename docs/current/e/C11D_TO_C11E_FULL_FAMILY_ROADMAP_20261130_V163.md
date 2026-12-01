# C11-D to C11-E Full-Family Roadmap V163 — 2026-11-30

## Delivery order

CLI-first remains mandatory. The replacement GUI stays deferred until Smoke18, Matrix101 and E8 acceptance/freeze are complete and a separately approved cutover exists. The active Windows checkout is the only implementation authority; snapshots are read-only context.

## Closed evidence — preserve, never repeat

- E4A/B/C accepted in their declared scopes; E4C 20/20.
- E5 cross-family `PASS_CLOSED_TEST_ONLY`.
- G0 A.3 receipt `a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4`.
- G1 LSEQ receipt `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`; 3,990 + 3,990 full timebase QImage outputs, six visual reviews.
- G2 Challenge receipt `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94`; 18/18 nested no-media tests.
- E4C Drill receipt `04ea287ac6043a12de7aa2e0b7d0dee5847ed0dd69e3ebd534fe15b289f52867`; 6 rows, 91 pins per row, 1,680 historical checks.
- G3 CLI receipt `f34b9b7fbd9fc822e686e82f0567b4a2d0e30bd1dd3ad76a8a1b55e08b488e9e`; PREPARE_ONLY, no media.
- V3 Drill source binding: 30/30 operator-supplied live native component checks; Matrix V4 identity 19/19. Neither is E6 acceptance or Matrix freeze.

## Gate state

| Gate | State | Next action |
|---|---|---|
| G0 | CLOSED PASS | Preserve. |
| G1 | CLOSED / preserve | Preserve LSEQ; no recapture. |
| G2 | CLOSED / preserve | Preserve; no replay. |
| E4C | CLOSED / preserve | Reuse only native Drill MP4 + WAV sources, not old E4C final MP4s. |
| G3 | CLOSED PASS | Preserve. |
| G3b / Matrix freeze | NOT COMPLETE | Wait until all 18 row predicates and exact evidence qualify. |
| G4 | BLOCKED | Successor policy + exact manifest only after G3b and family executors close. |
| G5 | NOT AUTHORIZED | Independent one-shot authorization after G4. |

## Current 18-row predicates

| Family | Rows | State |
|---|---:|---|
| Challenge | 5 | `FRESH_REQUIRED` (CH001/002/005/006/007). |
| Challenge | 1 | `REUSE_CONDITIONAL_ANCHOR_ONLY` (CH004 E4A.7); audio listening and E6 fixture consumption remain open. |
| Visual Loop | 6 | `BLOCKED`; historic MP4 decision is only for first source-binding test; colorimetry/resampler unresolved. |
| Visual Drill | 6 | `REUSE_NATIVE_COMPONENTS_ONLY`; 6 receipts + 6 MP4 + 18 WAV; E6 final editorial copy/recomposition not yet visually consumed. |

## Drill — present implementation candidate and next boundary

A new D-owned `c11e_e6_smoke18_drill_editorial_consumer_v1.py` candidate and focused tests are packaged. The CLI is `plan-only` exclusively. It checks pinned V3/bindings/Matrix/fixture/source files, six receipt-backed historical E1 intents, 30 distinct existing sources, then derives six fixture-bound plans using the pinned E4C historical-media plan builder and `validate_plan()`. It does not compose frames or create media. The exact E4C original copy is retained as provenance. `END_CTA` remains native C11-C full-frame passthrough authority; the synthetic fixture CTA is GAME editorial only.

Package unit tests: 11/11 PASS, Python 3.13.5/Linux, including a regression test for the exact E4C requalifier path. This is not a live PLAN_ONLY run. The snapshot contains the requalifier at `tools/c11d/d9/REQUALIFY_C11E_E4C_DRILL_AV_FROM_EXISTING_EVIDENCE_V2.py` (39,252 bytes; SHA `91399fc9341d01e10e1bbe7cdcf093e19ad4074afbf9fca2ec47c20492babebb`). The first V1 rehearsal exposed a wrong path spelling in the adapter/manifest and stopped during Verify before Apply. V1.0.1 corrects the path only. This environment lacks PySide6 and native PS 5.1; corrected rehearsal remains pending.

**Next sequence:**

1. Run native PowerShell 5.1 AST checks and external `rehearse.ps1` on the exact V1.0.1 ZIP: validate sidecar/member manifest/hash/size; check all live source pins, destination parents/path limits/collisions; copy full checkout to isolated short path; rehearse first ADD_ONLY application, second idempotent application, rollback, collision negative control and injected-failure rollback; clean stage on PASS and retain external sidecar receipt. This does not write the active checkout.
2. Independently review the receipt and any staging log. No apply on failure, mismatch, unclean rollback or missing receipt.
3. The candidate installer is staged-rehearsal-only and explicitly refuses active checkout application. Any active install needs a separately reviewed authorization and appropriate install path; do not repurpose the rehearsal marker.
4. After a separate active overlay installation decision, run the no-media six-row PLAN_ONLY readback under target Python 3.13.14 / PySide6 6.11.2; source MP4/WAV/receipt pins must be rehashed at the execution boundary. Expected output is six plan JSONs and one report/receipt, not media.
5. Continue CH004 audio/fixture predicates and Challenge six-selector executor; then Loop source/color/resampler and full-duration executor. Do not rerun accepted gates.

## Challenge and CH004

Close CH004 audio listening and actual E6 fixture consumption without altering the original Hydration 1,801/1,803 history. Five Challenge rows remain fresh A/V required. Build/qualify a six-selector A/V executor only after the family-owned route is inspected and tests are complete.

## Visual Loop

Keep LSEQ as test-only reference evidence. The `HISTORICAL_MP4_FOR_ALL_SIX_ROWS` decision is scoped to the first test overlay only. Resolve source lineage, color range/colorspace/primaries/transfer and resampler qualification before final E6 source branch or conversion. No unapproved yuvj420p/pc normalization.

## Cross-family closure and promotion

1. Qualify each family execution seam, beginning with no-media plans/readback.
2. Reconcile all 18 rows: sources, copy/locale, timebase, seed domains, freshness/reuse scope, executable pins/argv, outputs, receipts, QA and human review.
3. G3b / Matrix V4 freeze review only after all 18 predicates are closed.
4. Prepare successor G4 policy and exact immutable manifest with binaries/versions/SHA/argv, input/output allowlists, process limits/timeouts, failure/stop policy and receipt. Obtain independent exact-hash approvals.
5. G5 remains separate one-shot permission. Only then visual generation, existing WAV reuse, mux, FFprobe/audio QA, human review and acceptance.
6. E7 Matrix101; then E8 historical C→E regression, independent acceptance/freeze and separately approved cutover.

## Governance and supersession

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; renderer/dispatch/media OFF; `release_authority=NONE`.

V162 supersedes V161 only for the candidate adapter/test and staged rehearsal next-work. Preserve V160's other gate evidence, constraints and historical detail.


## V1.0.1 path-pin correction

Do not use the original V1 archive. Use `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_0_1_20261130.zip` and its matching sidecar. The only executable change is the E4C requalifier path constant in the new adapter; its manifest protected-source path is corrected to the actual existing uppercase `REQUALIFY_...V2.py` file. The added regression test checks path, bytes and SHA. No E4C source, media component or family gate changes.


## V1.1.0 Drill overlay — active-install contract is separate from rehearsal

The V1.0.1 external rehearsal is closed PASS for its own package SHA and isolated clone only. Receipt SHA `6b10a7dc39d5a3dbad1a778e6d86653f9095477119cb16f7022d1fb51cd23932` does not authorize V1.0.1 active installation and cannot be reused for another archive. Its installer remains staged-only.

A new V1.1.0 overlay candidate carries the same plan-only Drill adapter and adds a separately versioned installer contract. `Verify` remains read-only. Staged rehearsal `Apply` is restricted to `%SystemDrive%\CE1\<GUID>\c` with run-ID-bound marker/approval; active `Apply` is a different profile requiring exact compiled checkout root, `ExpectedActiveRoot`, V2 package-specific external rehearsal receipt + sidecar + archive/root binding, and a separate manually supplied approval bound to archive SHA, root and preflight receipt SHA. Active rollback has its own receipt-bound approval. No active installation has occurred or been authorized in this iteration.

**Next sequence:**

1. Run the package-specific V1.1.0 PowerShell 5.1 AST + external rehearsal on the exact archive and sidecar. It must recheck live Verify before/after; rehearse first ADD_ONLY, second zero-add, collision rejection, both rollback paths and cleanup only in the isolated clone; emit a V2 receipt/sidecar that explicitly grants no active install authority.
2. Review receipt SHA/sidecar and every receipt field. A V1.0.1 receipt is not substitutable.
3. Obtain a separate operator decision. The active installation command is not to be executed on the basis of rehearsal PASS alone.
4. After explicit authorization and successful active ADD_ONLY install, verify the installer receipt/postimages and source pins; then run target Python 3.13.14/PySide6 6.11.2 six-row `--mode plan-only` only. No frame composition or media.
5. Preserve all remaining Challenge, CH004, Loop and Matrix gates; no accepted gate reruns.

V163 does not change row predicates or Smoke18 acceptance: `E6_ACCEPTED=0/18`, Matrix V4 `CANDIDATE_NOT_FROZEN`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, media/renderer/dispatch OFF, release authority NONE.


## 2026-12-01 installer correction checkpoint

V1.1.0 rehearsal stopped before writes because two destination temp paths exceeded 220 chars. V1.1.1 shortens the versioned history folder only; it does not relax path policy or grant active install. Require exact-package PS 5.1 AST and external rehearsal. The new 2026-12-01 operator snapshot is the current read-only baseline (SHA `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`).


## 2026-12-01 V1.1.2 correction — isolate staged rollback confirmation

V1.1.1 preflight passed the installer setup and two staged applies but blocked during staged rollback with `STAGED_ROLLBACK_MUST_NOT_CARRY_ACTIVE_ROOT_CONFIRMATION`. V1.1.2 changes the rollback dispatch to pass an explicit empty expected root for `STAGED_REHEARSAL` only; active rollback remains exact-root and separate-approval gated. The external helper is `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`. Run its exact V1.1.2 archive/sidecar through native PowerShell 5.1 before any active-install decision. This is not a preflight PASS and does not alter Smoke18 row gates or authorize media.


## 2026-12-01 V1.1.3 direct-checkout installer correction

V1.1.2 is superseded after its external helper attempted to recursively copy the complete active checkout via `robocopy /E` and failed with `ROBOCOPY_EXIT_9`. That behavior violated the operator's explicit no-copy constraint. Do not rerun V1.1.2 or its helper. V1.1.3 uses the uniquely named `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`. It reads and hashes the ZIP directly without extracting it, verifies nine pins and 21 destination preimages against the single active checkout, and streams the 21 ADD_ONLY payloads directly to that same checkout only after a separate receipt-bound authorization. No full checkout copy, clone, mirror, stage, `robocopy`, `Copy-Item` or `PackageRoot` exists. `Verify` writes only an external receipt and does not mutate the checkout. Native Windows PowerShell 5.1 AST and operator-side direct `Verify` remain pending; no active Apply was performed by the package build. This correction does not alter Smoke18 gates, adapter PLAN_ONLY scope, media restrictions or release authority.
