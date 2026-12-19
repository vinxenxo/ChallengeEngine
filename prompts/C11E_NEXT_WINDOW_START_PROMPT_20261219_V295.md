# C11E NEXT WINDOW START PROMPT V294 — CHVIS207 — 18-12-2026

## Baseline and accepted continuity

Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
Latest snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip`, SHA-256 `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`.
CHVIS205 and CHVIS206 installation/tests are accepted. G4 visual gate and 306-PNG human review are closed. Do not repeat.

## Decision record adopted

Challenge test-only D3 V5 fixture: 104 BPM, variation 0, A/B music seed 840001, C 840002; canonical phase-sum durations 9/10/15/7/9/10 seconds, confirmed against final visual timebase. E1 global tempo/duration remain null. Loop/Drill preserve C11C family music routes and source WAV bytes.

## CHVIS206 Windows result

- AST parse succeeded; the attempted bare text marker caused only a harmless command-not-found message.
- ValidateOnly: 10 missing/0 writes.
- Apply: 10 added.
- Idempotent Apply: 10/10 identical, 0 new.
- 12/12 unit tests PASS.
- Decisions, Challenge request matrix, historical evidence, G4 receipts and protected pins PASS; Drill WAV source bytes 18/18 PASS.
- Blockers: Challenge silent MP4 path/hash, Loop source paths, FFprobe exact path/version/SHA.

## CHVIS207 action

Apply CHVIS207 ADD_ONLY and run:
```powershell
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
Set-Location $Project
$Python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
& $Python tests\c11d\e6\test_smoke18_g5_candidate_chvis207_v1.py -v
& $Python tools\c11d\e6\c11e_smoke18_g5_candidate_preflight_chvis207_v1.py --project-root $Project
& .\tools\c11d\e6\c11e_smoke18_asset_toolchain_audit_chvis207_v1.ps1 -ProjectRoot $Project
```
The preflight/audit are read-only and do not invoke FFmpeg, FFprobe, D3, Godot, mux, encode or dispatch.

G4 receipt reports `video_encode_invoked=false`; its Challenge artifacts are sampled PNGs, not silent MP4 sources. CH004 E4A6 silent MP4 remains a conditional historical anchor; never auto-promote. The 12 Loop WAV paths come from the pinned V5 row identity candidate and need active rehash. FFprobe is discovered as a sibling of the pinned FFmpeg; path/SHA/file-version metadata are collected without executing it.

## Authorization barrier

G5 remains NOT_AUTHORIZED_NOT_RUN. Keep Challenge input paths null until six exact current silent MP4s, their SHA-256 values and zero-audio stream receipts are authoritative. Keep FFprobe exact path/bytes/SHA/version unbound until verified. A new final G5 manifest requires its own separate preflight and explicit approval bound to its exact SHA-256.

No Git/HEAD/status/branch, clone, snapshot extraction or overwrite. Strict ADD_ONLY, preserve C11-C freeze, D4.8 V2, Matrix V5, D9.10, compositor V3, gameplay seeds, source WAV bytes, and all prior accepted audits. C11-C remains production authority until E8/cutover.

## CHVIS208 authoritative continuation update — 19-12-2026

Current active checkout remains `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`; baseline is `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip` (SHA-256 `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`). CHVIS207 was successfully installed: PS 5.1 AST marker PASS, ValidateOnly PASS (11 missing/0 writes), Apply added 11, second Apply identical 11/11, and Python static tests 13/13 PASS. Its read-only active audit confirmed Loop WAV paths/hashes 12/12, Drill WAV hashes 18/18, G4 Challenge capture PNG-only / `video_encode_invoked=false`, CH004 anchor hash conditional, FFmpeg exact pin and FFprobe exact path/bytes/SHA. FFprobe `FileVersionInfo` remained blank; no FFprobe CLI was invoked.

CHVIS208 expands source reconciliation to all 18 top-level rows. Matrix V5 + G4 evidence show: six Challenge selectors have PNG samples only (no full-frame silent MP4); five require fresh full-frame D9 materialization; CH004 has a 720x1280 H.264 High 30fps 450-frame 15s silent anchor with zero audio in its historical E4A.7 receipt, but D9 route evidence explicitly disallows automatic reuse pending source-pin adjudication. Six Loop rows have 3,990 full-frame hashes and LSEQ source-manifest bindings; historical MP4 is reference-only/not feed. Six Drill rows have 4,380 full-frame hashes plus native source MP4 path/hash and video-only decode evidence; every G4 row receipt says `video_file_written=false`.

Do not repeat G4 or regenerate the existing 306-PNG review package. P14 is runtime approval only; current governance still says `E6_ACCEPTED=0/18_PENDING_HUMAN_VISUAL_REVIEW`, so one exact-hash human visual-review closure remains outstanding. The 306 review PNG paths, sizes and hashes are preserved in the CHVIS208 matrix and independently rehashed by the read-only preflight. Future Loop/Drill silent video materialization must reproduce every `composed_rgba8888_sha256` from the exact G4 frame-hash ledgers before encoding; Challenge must preserve the existing G4 sample PNG identity and materialize one video per selector; human review remains pending until explicitly closed against those exact hashes. One silent video is shared by A/B/C for each row (18 sources total, later 54 final A/V outputs). Loop must stay `LSEQ_DIRECT_CAPTURE`; Drill stays Godot/FFmpeg and must not use Media Foundation. Preserve original WAV bytes, gameplay seeds, timeline, RNG, C11-C freeze, D4.8, V5 Matrix, D9.10 and compositor pins.

CHVIS208 candidate manifest: `docs/current/e/smoke18/20261219/C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261219_V3.json` SHA-256 `ce442f0d0963735b993e10e2443aec3c3ab158eb97771c409d80d5c8857fc9a8`. Visual materialization matrix: `docs/current/e/smoke18/20261219/C11E_SMOKE18_D9_SILENT_VISUAL_SOURCE_MATERIALIZATION_MATRIX_CHVIS208_V1.json` SHA-256 `da85f364cd1322f5491bcf7d823efcf9e4e107087919f73281fc6bbef26686ab`. FFprobe pin: `docs/current/e/smoke18/20261219/C11E_SMOKE18_FFPROBE_BINARY_PIN_CHVIS208_V1.json` SHA-256 `aab48cd313a405962b29e02650d175a66504184bbe640cf9190a02e1979611b8`. Preflight: `tools/c11d/e6/c11e_smoke18_g5_candidate_preflight_chvis208_v1.py`; tests: `tests/c11d/e6/test_smoke18_g5_candidate_chvis208_v1.py`.

CHVIS208 is still PREPARE_ONLY. Five Challenge outputs, six Loop outputs and six Drill outputs remain to be materialized; CH004 remains conditional. D4.8 R1V V2 remains protected and not superseded; no new authority for D3, audio, FFmpeg/FFprobe, encode, mux, Godot, dispatch or G5 has been granted. `G5_EXECUTION=NOT_AUTHORIZED_NOT_RUN`; release authority NONE. Do not execute runtime based on this continuation prompt. Next step: install CHVIS208 ADD_ONLY, run PS 5.1 AST + ValidateOnly + Apply twice, then 20 static tests and the independent read-only preflight. Use the exact active checkout above; never use D3D-Path.
