# C11E NEXT WINDOW START PROMPT V293 — 18-12-2026

## Entry point

Continue from CHVIS206 on the active checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

## Baseline

Use only `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip`, SHA-256 `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`. Older snapshot references in V66/V60/V52/V292 and CHVIS205 index are historic because they were authored before this latest snapshot existed. This is not a defect.

## Accepted and closed

CHVIS205: PS 5.1 AST PASS; ValidateOnly 19 missing/0 writes; Apply 19 new; Apply idempotent 19/19 identical; 16/16 tests; read-only baseline preflight PASS. G4 receipt PASS, row receipts 18/18, human review of 306 PNG accepted by operator attestation. Do not repeat or reopen.

## Historical D decisions now resolved by operator direction

Challenge only: D3 V5 `challenge_8bit_v1`; 104 BPM; `variation_index=0`; A/B music seed 840001; C 840002; per-selector duration equals canonical phase sum (9,10,15,7,9,10 s) and the exact D-composited silent visual must be FFprobe-confirmed at expected final review fps/frame count/duration before D3. Test-only; E1 general fields remain null. D3.2 four-second fixture is not a delivery length. Loop/Drill preserve C11C family-native music and source WAV bytes.

Decision record SHA: `2c9772099db5e2c9c3406d76f1addbf27e8fd4d869aee4b1aaa9680bb06984e2`.
G5 candidate SHA: `a9a9ec8d7061d45c53b0fcdbb756895a76003d52db9d6e2ea526a6b4af0a3993`.

## Immediate work

Install CHVIS206 ADD_ONLY; run:
```powershell
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
Set-Location $Project
$Python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
& $Python tests\c11d\e6\test_smoke18_g5_candidate_chvis206_v1.py -v
& $Python tools\c11d\e6\c11e_smoke18_g5_candidate_preflight_chvis206_v1.py --project-root $Project
```

This preflight is independent from CHVIS205 but still only a candidate-path reconciliation. It is expected to report blockers if any active media or FFprobe pin is not yet resolved. Do not invoke D3, FFmpeg, FFprobe or any runtime. Resolve missing active checkout bindings; then create a new final G5 manifest + independent final preflight. Present exact final manifest SHA and side effects. Wait for explicit one-shot approval bound to that SHA. Never execute G5 without it.

## Permanent controls

ADD_ONLY, direct active checkout, no Git/HEAD/status/branch, no clones, no snapshot extraction over checkout, preserve anchors/source WAVs, STOP_FIRST_FAILURE, concurrency 1, no same-run retry, no dispatch/release. C11-C remains production authority until E8 and separate cutover approval.
