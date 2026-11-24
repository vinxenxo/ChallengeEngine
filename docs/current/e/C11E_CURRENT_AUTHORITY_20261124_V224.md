# C11E Current Authority V221 — 2026-11-23

## Authority and immutable baseline

Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. It is the only working-tree authority; ZIPs are evidence/reference only and are never overlaid. Windows PowerShell 5.1; Python 3.13.14; PySide6 6.11.2. `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`.

Frozen C11-C manifest SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` / 796318 bytes is immutable. D4.8 V2 SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` is immutable and BLOCKED. No C11-C generator/mechanics/audio writes, no parallel Producer/binder, no sixth suite module.

## L4 evidence and Attempt 5 package-install correction

- Attempt 2: headless capture timeout; no retry.
- Attempt 3: GL initialized; E6-L-01 generated a chromatic 720x1280 source frame; E6-L-02 failed on missing `GeometricWavesRenderer.gd` in the 49-member temporary closure; operator observed a grey host window. No retry.
- Attempt 4: closure grew to 59 files, but the harness rejected the executor's new output namespace. GL and GDScript started; zero selectors and zero QImage. The `.NET: Failed to load project assembly` message was non-causal for that run.
- Attempt 5 original package: installer failed before the copy phase on the raw SHA pin for `godot_capture.stdout.log`. This is a mutable runtime log, not a frozen source or stable receipt. **No Attempt 5 payload was installed and no Attempt 5 authorization was created by that failed install.**
- Consolidated Attempt 5 V2 installer retains exact SHA-256 pins for 17 immutable source/evidence artifacts and validates the eight Attempt 3/4 logs and launch records with presence, semantic markers and parsed launch fields. Receipts, reports, closure manifests, authorizations and source files remain exact-hash pinned. It does not relax the namespace guard or any execution limits.
- Policy V4 SHA `1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`; Manifest V4 SHA `9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`. Both remain drafts until independently approved in the new runner session.

## Scope and gates

Attempt 5 remains six Loop frame-zero captures + six QImage compositions only. Human review of all 12 PNGs follows successful capture. Then G0 source lineage, G1 D-owned Loop Option C, G2 Challenge, G3 Drill, G4 exact 18-row matrix plus separate Smoke18-only D4.8 successor and manifest approvals, and G5 bounded visual then separately authorized A/V qualification.

`E6_ACCEPTED=0`; `release_authority=NONE`; full Smoke18 rendering not authorized. D9.10 PREPARE_ONLY; D9.14/D9.16 BLOCKED; D9.17 BLOCKED_NO_GO; D10 BLOCKED_FOR_PROMOTION.


## Update 2026-11-24 — Attempt 5 Consolidated V3 installer deadlock fix

**Incident:** The consolidated V2 installer emitted `RUNTIME_EVIDENCE_CONTRACT=PASS/8_OF_8` and then appeared to stop. Forensic inspection of its next stage identified a .NET pipe deadlock: PowerShell synchronously read redirected stdout to EOF before reading stderr, while `python -m unittest -v` writes over 20 KB to stderr. The bounded anonymous pipe filled, preventing the Python child from exiting and therefore preventing stdout EOF.

**Correction:** V3 starts `StandardOutput.ReadToEndAsync()` and `StandardError.ReadToEndAsync()` concurrently before waiting. `WaitForExit(120000)` enforces a 120-second test limit; timeout kills only the focused-test Python process, emits `FOCUSED_TESTS_TIMEOUT_120S`, and occurs before any ADD_ONLY copy. Both async tasks are drained and collected after process exit. Five new static installer-contract tests protect this behavior. Existing 33 focused adapter/contract tests remain; total is 38.

**Attempt state:** The V2 instance was stopped during focused tests, before the install/copy loop. No Attempt 5 payload, install receipt or execution authorization was created by that hung instance. V3 is an installer-only correction plus documentation/tests; it does not change the Attempt 5 capture runner, GDScript, adapter runtime behavior, Policy V4, Manifest V4 or their exact SHA values. Existing approvals are not interpreted as fresh consent; runner still requires the prescribed V4 hash approvals and Attempt 5 fresh consent at execution time.

`GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. Frozen C11-C manifest and D4.8 V2 remain immutable. `E6_ACCEPTED=0`; `release_authority=NONE`; Smoke18 full rendering remains unauthorized.

## Update 2026-11-24 — Attempt 5 pre-Godot harness pin correction

**Observed:** Attempt 5 V3 installation passed 38/38, PS 5.1 AST, runtime and ADD_ONLY (31/31). The first runner invocation rejected the fresh-consent token because it was entered with a leading space. The second invocation accepted the exact Policy V4 hash, Manifest V4 hash and fresh consent, then stopped in adapter preflight before the authorization-record builder or Godot launch.

**Root cause:** The installed `CaptureLoopSelectorsAttempt5.gd` is 16,278 bytes with SHA-256 `80e03f99f98bb8a4f14a1800dcf05bcf7b523df4a87f01c0b62e1b076c787c1e`. Attempt 5 adapter V1/V3 incorrectly pinned that same file as `c70cf6106bd53af76aca4695b2e11ada8dec7971e7e4f3735afbb53bea5b05d6`. The file itself is unchanged; the adapter constant is wrong. This was a deterministic package self-pin defect missed by the earlier tests.

**Correction overlay:** Adds a separate V2 runner and adapter in new ADD_ONLY paths. The corrected adapter pins the exact on-disk harness SHA and reorders deterministic preflight so executor module pinning and in-memory patching complete before the authorization record is written. V4 policy and manifest bytes remain unchanged because the execution scope and namespace remain unchanged. The new runner nevertheless requires a new fresh-consent token; previous inputs are not treated as a durable authorization.

**No execution occurred:** The adapter's `verify_preflight()` failed before `build_auth_record()` and before `executor.run()`. No Attempt 5 execution authorization record, Godot launch, capture, QImage, or output root was created by this failure. The exact Policy V4/Manifest V4 approval strings were accepted by the runner in the console, but no durable authorization was generated.

**QA guard:** The new focused suite directly computes the hash of the predecessor GDScript and compares it to `CAPTURE_SHA`, tests the byte count, and verifies that static executor patching precedes authorization creation. The installer verifies the installed predecessor GDScript against the same SHA before adding anything.

Frozen C11-C manifest `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` remain immutable. `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. `E6_ACCEPTED=0`; `release_authority=NONE`; Smoke18 full rendering remains unauthorized.


## Attempt 5 Pin Correction V3 — PowerShell byte-pin fix (2026-11-24)

The Pin Correction V2 installer stopped before payload copy with `PREDECESSOR_BYTES_MISMATCH:release\C11C_FREEZE_PACKAGE_MANIFEST.json`. Forensics identified an installer implementation defect: `Assert-Pin` declared `[Nullable[long]]$Bytes` and compared `$Bytes.Value`. PowerShell boxes populated Nullable values as their underlying value type, so `.Value` access did not reliably yield the expected numeric length. This false mismatch occurred before SHA-256 validation and before any ADD_ONLY copy.

V3 changes the optional byte-count parameter to `[long]$Bytes=-1`; `-1` means no byte-count predicate, otherwise the comparison is direct numeric `Length -ne $Bytes`. The frozen manifest remains strictly pinned to 796318 bytes and SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`. D4.8 V2 remains unchanged. New tests forbid Nullable byte pins and require a direct Int64 comparison. No Git checks; operator-managed commits.

Attempt 5 execution has not started. The correction installer V2 failure performed no copy. Attempt 5 runner previously stopped during static preflight at the corrected GDScript SHA check before authorization creation and before Godot. New V3 adapter/runner target paths are ADD_ONLY and must be installed before execution.
