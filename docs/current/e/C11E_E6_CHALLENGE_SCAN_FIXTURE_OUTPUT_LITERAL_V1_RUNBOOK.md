# C11-E E6 Challenge scan false-positive correction — 2026-11-26

## Incident and exact cause

The fresh PREPARE_ONLY attempt after `C11E_E6_CHALLENGE_ARTIFACT_SCAN_EXCLUSION_V1` stopped before Godot launch with `GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS:tests\C10CPreparePhysicalFixtures.gd`. The operator verified that source file SHA-256 is `A91DAA362D03108B21D9F7C6C1C3A127253B1E86E61F998F3A563DDFFABA57F7`. The only reported match is line 10: `const OUTPUT_DIR: String = "res://artifacts/qa/physical_smoke/c10c_e2e/definitions"`.

The scanner was too broad: it rejected any literal `res://artifacts` occurrence, including this legacy test-fixture output-directory constant. The failure is in PREPARE_ONLY static classification, not in the runtime consumer, `.gdignore`, Godot import, authorization or Challenge envelope validation. No Godot process started and no authorization was created by this failed preparation.

## Surgical correction

The preparation helper now recognizes exactly one exception: path `tests/C10CPreparePhysicalFixtures.gd`, full source SHA-256 `a91daa362d03108b21d9f7c6c1c3a127253b1e86e61f998f3a563ddffaba57f7`, and exactly one matching line equal to the pinned `OUTPUT_DIR` assignment. If the file hash changes, the line changes, another artifact reference is added, or the literal appears in any other file, the scan fails closed. All `.tscn`, `.tres`, `.godot`, shader, C# and other GDScript references remain rejected. The fixture source itself is not modified.

## What remains locked

- `artifacts/.gdignore` remains exactly empty (0 bytes; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).
- Challenge envelope and sidecar reads remain absolute-path `FileAccess`; no ResourceLoader access is allowed.
- Approval gate, runtime executor, argv comparator, source pins, one-shot authorization semantics and 300-second process timeout are unchanged.
- No C11-C, D4.8, canonical definitions, Challenge envelopes, Loop/Drill media or accepted E4 evidence are modified.
- No Godot, media, FFmpeg, FFprobe, audio, mux or renderer is invoked by this overlay installer.

## Next operational action

Install this exact overlay once. Then run the installed `RUN_C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_V1.ps1` exactly once. A successful preparation should pass the artifact-scan exclusion and continue through the Challenge and Drill checks, producing a fresh run-bound policy and manifest. Do not run the approval gate or runtime until the preparation completes successfully and its new outputs are inspected. If it passes, approve those exact fresh policy/manifest hashes and issue a new one-shot authorization; then launch the Challenge runtime runner once. Do not reuse the retired authorization from 2026-11-25.

## Progress ledger

- Artifact scan exclusion installer: `PASS`, including PS 5.1 AST and Python 3.13.14 on the operator host, 43/43 prior targeted tests.
- Latest PREPARE_ONLY attempt: blocked by the exact false-positive above; no runtime invocation.
- This overlay: one exact replacement of the preparation helper, one add-only focused regression suite, and add-only documentation/prompts.
- `E6_ACCEPTED=0`; Smoke18 remains unaccepted and unfrozen; renderer/dispatch/media remain OFF/BLOCKED; `RELEASE_AUTHORITY=NONE`.
