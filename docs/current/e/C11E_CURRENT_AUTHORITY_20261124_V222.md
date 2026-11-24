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
