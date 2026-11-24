# C11-E Current Authority — V217 — 2026-11-23

## Authority and working discipline

- Sole working checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- The uploaded `ChallengeEngineV01_STATELESS-NIGTHTLY-LATEST.zip` is a read-only snapshot used for forensic reconciliation, not an extraction source for the active checkout.
- Uploaded evidence archives: `ALL_L4_ATTEMPTS_TEMP.zip` and `L2_L3_L4_ALL_TEST.zip`. They are evidence sources; do not extract them over the checkout.
- `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`.
- Target: Windows PowerShell 5.1, Python 3.13.14, PySide6 6.11.2.

## Baseline and hard constraints

C11-C 2.19.12 remains the only production authority. Frozen manifest: 796,318 bytes / SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`. D4.8 V2 SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` remains immutable and BLOCKED. No C11-C generator/mechanics/audio changes, no D4.8 edits, no new Producer, no sixth suite module, no Git bookkeeping. Production renderer/dispatch/media OFF; `release_authority=NONE`.

## Reconstructed L2/L3/L4 state

### L2

- V5 one-frame QImage composition receipt SHA-256 `192182958c08bf5c00b4756181481ebfea974eea06f9fe88af3cd9597e0fd340`.
- Source and composite are 720x1280 RGB24, stride 2160, 2,764,800 bytes; body rectangle 504x896 at (108,192).
- Source PNG SHA-256 `39ae0a4df012faf1b2fd087443ccadf963bb59610affc2756c1732fa42669908`.
- Composited PNG SHA-256 `6e2039590b086d0c93f66f848be833175618606368ecba14f7b1e200cb5e333c`.
- The L2 receipt is technically PASS; visual review/resampler qualification is separately represented by the operator decision record.

### L3

- Negative-controls receipt SHA-256 `da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52`; report SHA-256 `b5a7cf1beb93eafb8fa967f168234942564a0538ddf3375a1a91d342c4c4dad3`.
- Nine structured negative controls are `REJECTED_AS_EXPECTED`; technical suite 65/65 PASS.
- Operator resampler decision V2 records `ACCEPT_SMOOTH_TRANSFORMATION` for resampler quality only. It is not L4 capture acceptance or Smoke18 approval.

### L4

- Executor V1 install: PASS_ADD_ONLY 20/20; focused Windows suite 48/48 PASS. Do not repeat.
- Gate V3.1: 91/91 tests and 16/16 ADD_ONLY installation accepted. Do not repeat.
- L4 has not produced any six-selector frame-zero capture. The latest V6 recovery stopped at the read-only preparation audit before authorization verification, Godot launch or QImage composition.
- Root cause: one transposed expected SHA-256 in the V1.7 preparation module for `FractalBloomRenderer.gd`; actual NIGHTLY file is correct. A second, older L3 producer/consumer shape mismatch is handled in memory by the compatibility adapter.

## Current repair overlay

`C11E_E6_L4_SOURCE_PIN_REPAIR_ATTEMPT2_V2_20261123` provides:

- New adapter that compiles exact pinned executor/preparation source bytes, performs exactly one in-memory digest correction, and derives two legacy L3 count fields in a copied dictionary.
- 24 focused tests.
- PowerShell 5.1 runner with `Prepare` and opt-in `Execute` modes.
- Machine-readable contract, incident record, runbook, current ledger, Smoke18 roadmap update, document index and continuity prompts.

The isolated reconstruction ran the 24 focused tests successfully and executed the actual 17-check preparation function under an explicitly simulated Python/PySide identity and QImage backend identity. This is not native Windows verification, not a Godot run, not an image capture and not an install result. The target Windows installer/runner remains pending operator execution.

## Next exact steps

1. Install this V2 repair overlay once; require its own PowerShell 5.1 AST, payload hashes, pre-write 24-test suite using direct .NET process capture and `PASS_ADD_ONLY` receipt.
2. Run the installed runner with `-Mode Prepare`; require L4 audit 17/17 on the active Windows checkout. No Godot/QImage launch in this mode.
3. Only if the operator chooses, run `-Mode Execute` for the exact six Loop selector frame-zero captures. It requires fresh interactive acknowledgement/consent, creates a new Attempt 2 authorization record with `CreateNew`, and invokes the existing executor once. No retries after any process starts. Review all 12 PNGs manually.
4. Resume the existing Smoke18 G0–G5 roadmap. L4 completion does not authorize Smoke18.

## Smoke18 product destination

Smoke18 remains exactly 18 top-level candidate rows: six Challenge, six Visual Loop and six Visual Drill. The 18 Challenge A/B/C runs are nested under six Challenge rows. There are 13 prior evidence reuse candidates and five fresh Challenge A/V groups. CH004 remains a candidate, not accepted; CH003 remains excluded in the current sample due duplicate seed; CH008/CH009 remain held on the 11s/12s duration discrepancy. Matrix is not frozen; `E6_ACCEPTED=0`.

The Smoke18 route remains: reconcile Loop lineage; qualify the D-owned six-selector Loop consumer; complete Challenge runtime/editorial readback and fresh A/V groups; complete Drill row-level readback; reconcile/freeze evidence and matrix; issue a separate Smoke18-specific policy and exact execution manifest, secure independent approvals and explicit operator authorization; then run bounded row-by-row visual/A/V qualification. Do not infer Smoke18 permission from L4 Attempt 2.


## V2 installer correction — 2026-11-23

The operator ran the Attempt 2 V1 installer. It passed the runtime, 9/9 source pins, runner AST and staged py_compile; it then stopped with PowerShell 5.1 `NativeCommandError` at `python -m unittest -v` after the first visible `... ok` line. This is the PS5.1 native-stderr bridge failure under `$ErrorActionPreference='Stop'`, not evidence of a failing Python assertion. The stop occurred before the first checkout destination write; no install receipt was created. The V1 temporary stage is preserved. V2 replaces native PowerShell invocation capture in the installer and runner with direct .NET `Process` stdout/stderr capture and validates the explicit exit code and `Ran 24 tests` / `OK` summary. V2 remains ADD_ONLY and preserves the same nine source pins and all execution boundaries.
