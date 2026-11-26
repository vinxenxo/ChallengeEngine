# C11-E Current Authority V231 — 2026-11-26

## Active checkout and immutable authorities

- Sole active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- Active checkout is authoritative. Evidence ZIPs are read-only; never extract ZIPs or snapshots over the checkout.
- `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`.
- Windows PowerShell 5.1; Python 3.13.14; PySide6 6.11.2; Godot 4.7.1 Mono pinned by SHA/size/version.
- C11-C frozen manifest: 796,318 bytes / SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; immutable.
- D4.8 V2: 12,996 bytes / SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`; immutable/BLOCKED.
- `AGENTS.md`, `CONTINUE.md` and `.continue/` are protected. No overlay may add or replace those destinations.

## Accepted evidence — do not repeat

- E4A Challenge, E4B Loop, E4C Drill (20/20) accepted in declared scopes; E5 `PASS_CLOSED_TEST_ONLY`.
- Loop LSEQ: six full-timebase source/QImage sequences PASS; 3,990 source PNG + 3,990 QImage composites; operator visual review accepted 6/6. Do not regenerate or recompose. Compact evidence export is a separate pending task.
- Drill: six E4C media/receipts and operator reviews accepted. Reuse audit rehashed six E4C receipts and 91 source pins; 1,680 nested checks are historical Hydration V2 evidence. Do not rerun E4C or regenerate Drill media.
- Challenge static audit: 18/18 envelopes, 117/117 vectors, 9/9 route dependencies. Do not rebuild static material absent a proven source regression.

## Challenge runtime incident — 2026-11-25 UTC

Run `E6CHALLENGERB_20261125T222517Z_C84328B3`; report SHA `05f2b4d783baa9fb5bb73497f75c91891e174b1784740a5b2c96ff188ef3ec6f`; evidence ZIP SHA `9e92510fe018fd2b4963a2836933fda5275e6e4803d37a65838398b8003f8e17`.

- One headless editor-import process was started, but timed out at the 300-second bound and was killed (`EXIT_NONZERO:-9`). It did not complete successfully; completed-process count was 0/19 and runtime probes were 0/18.
- Godot stdout reported 8,230 import scan/reimport steps and was still processing `frame_00000618.png` near termination. Import stderr had two CSV locale warnings (`operator`, `reviewed`); the large generated-asset scan is the primary demonstrated bottleneck.
- Operator inventory found no `.gdignore` under `artifacts/`; `artifacts` contains thousands of PNG/WAV/CSV/MP4/evidence/log files. Largest image folders are historical LSEQ source/composited frames.
- The old one-shot authorization was consumed before the first Godot process. It is permanently retired. Never rerun or reuse it.

## Single corrective design

Add one **empty** `artifacts/.gdignore` (0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Godot documents this exact mechanism to prevent importing a folder and its contents; its contents are ignored, so the file must be empty. It hides the folder from the FileSystem dock and prevents `load()`/`preload()` access to resources under that folder.

This is scoped to `artifacts/`, not the project root. The active Challenge consumer reads envelope and sidecar files using `FileAccess.file_exists()` / `FileAccess.open()` with absolute OS paths; the runtime manifest binds those same paths. The updated preparer/executor reject static `res://artifacts` resource references in active project source/resource files and revalidate the empty `.gdignore` at preparation and immediately before one-shot consumption. No canonical Challenge definitions or E4 evidence are moved or rewritten.

Official Godot references: <https://docs.godotengine.org/en/4.7/tutorials/assets_pipeline/import_process.html> and <https://docs.godotengine.org/en/4.7/tutorials/best_practices/project_organization.html>.

## Next bounded sequence

1. Install this overlay once. It performs three exact SHA-bound D9 support replacements and 14 additions, including the zero-byte `.gdignore`, tests and documentation. Four existing support files/tests are VERIFY_ONLY; notably, the installed argv canonicalization fix is preserved and its six regression tests are rerun. Installer runs Python compile and 43 focused tests before the first checkout write. No Godot process is launched.
2. Run the updated Challenge+Drill PREPARE_ONLY runner once. It verifies `.gdignore`, the FileAccess consumer contract and absence of `res://artifacts` references; it emits fresh run-specific policy/manifest hashes.
3. Inspect the fresh policy/manifest and obtain independent exact approvals. The old policy/manifest hashes and consumed authorization must never be reused.
4. Create one new one-shot authorization through the updated exact approval gate; the gate pins `.gdignore` and its policy/manifest binding.
5. Only then run one editor import plus 18 sequential Challenge readbacks, one Godot process at a time, 300 seconds each, stop on first failure. The import may write generated `.godot` cache only; no images/video/audio/mux/FFmpeg/FFprobe/dispatch/BatchId.
6. If import still fails, stop and inspect its evidence. Do not add an unbounded timeout or repeat the same authorization.

## E6 family state and destination

- Smoke18 remains exactly 18 top-level rows: 6 Challenge, 6 Loop, 6 Drill. Challenge A/B/C are nested under the six Challenge parent rows.
- Loop compact source/metadata export and 2 pending source-closure details remain; colorimetry is `UNDECLARED`—do not infer BT.709.
- Drill rows remain E4C reuse candidates, not E6-accepted, until the frozen matrix predicates are reconciled.
- Challenge static state remains PASS; runtime readback is still pending after the import-timeout incident.
- CHALLENGE_008/009 remain held by the 11-second declared vs 12-second phase-sum discrepancy; E7 Matrix101 remains 99 provisional runnable rows.

## Global locks

C11-C and D4.8 V2 unchanged. E1 `PREPARE_ONLY`; adapter `NOT_CONNECTED_E1`; renderer OFF; dispatch/media OFF; D9.10 `PREPARE_ONLY`; D9.14/D9.16 BLOCKED; D9.17 BLOCKED_NO_GO; D10 BLOCKED_FOR_PROMOTION. `SMOKE18=FALSE`; `E6_ACCEPTED=0`; matrix not frozen; `RELEASE_AUTHORITY=NONE`.
