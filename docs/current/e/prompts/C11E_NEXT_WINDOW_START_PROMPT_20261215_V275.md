# C11-E next-window start prompt — V275 — 15 December 2026

Resume from the exact CHVIS192 APPLY V4 checkpoint. Do not restart, repeat accepted work, or rerun CHVIS191.

## Active checkout / policy

Implementation authority: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Snapshot ZIPs are context only; never extract to checkout. No Git, clone, full checkout copy or staging checkout. Operator clarified D+E's two installation passes are performed directly on the active checkout, as in branch C.

## First reads

1. `docs/current/e/C11E_MASTER_HANDOVER_20261215_V49.md`
2. `docs/current/e/smoke18/20261215/C11E_SMOKE18_PHASE_STATE_AND_NEXT_ACTIONS_20261215_V4.md`
3. `docs/current/e/smoke18/20261215/C11E_SMOKE18_G4_INCIDENT_RCA_CHVIS192_20261215_V4.md`
4. `docs/current/e/smoke18/20261215/C11E_SMOKE18_EVIDENCE_LEDGER_V25_20261215.md`
5. `docs/current/e/smoke18/20261215/C11D_TO_C11E_FULL_FAMILY_ROADMAP_V169_20261215.md`
6. `docs/current/e/smoke18/20261215/C11E_SMOKE18_DE_HARNESS_COMPLIANCE_CHVIS192_V4.md`
7. Applicable live D+E harness sources.

## Exact preserved state

CHVIS191 G4 manifest `d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b` was consumed. First Challenge process exited 2 before runtime due string/hash identity comparison. Preserve failed state, one-shot marker, first runtime auth+sidecar and log; no retry.

CHVIS192 candidate run `CH192_F1A69E6DDED9204903F32E07DCB8DE43`; plan `4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970`; binding `48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3`; controller `6cda6aefb2a47c9491d64789aa3e007de49d7e6fd4126f9d4c7aca26db0e502d`; scene `be9f35033915c5fc6b844cffc028a0003dc5b3ad7479f86b2aefab5f70189516`; 18 P13 candidates pending. No P13 approvals, P14 or runtime authorization.

## APPLY V1/V2 incidents and V4 status

V1 `-ValidateOnly` failed signed Int32→UInt32 conversion of ZIP attributes; no writes. V2 fixed bit preservation but failed its control-temp path gate because `.json.sha256.tmp` measured 222 characters; failure was before any V2 Apply/write. V3 failed the protected-anchor identity gate because its manifest/build test copied a 65-character superseded D4.8 transcription. The correct value is the 64-character `verified_sha256` `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` (12,996 bytes); V3 made no checkout writes. V4 is rebuilt as one coherent installer and test contract: same signed-safe bitmask and symlink check; explicit six short same-directory control temp paths; global 220-char budget for all final/temp/control paths; 122 payloads; committed receipt+journal verification; installed-state audit test. Independent package/source audit 30/30 PASS; CHVIS192 version identity 12/12 PASS; Python compile 4/4 PASS. Native PowerShell 5.1 and active-checkout tests remain pending. Do not use V1, V2 or V3.

## Immediate actions — exact order

1. Verify V4 ZIP and installer sidecars with their supplied SHA values. Keep both pairs together in Downloads.
2. Run native Windows PowerShell 5.1 V4 `-ValidateOnly` at checkout root. Require 125/125 members, 122/122 payloads, 32/32 live pins, 2/2 anchors, incident PASS, complete path/temp budget PASS and zero writes.
3. Pass 1: run V4 installer `-Apply` once on the actual checkout; require `PASS_INSTALLED_PREPARE_ONLY_RUNTIME_HELD`.
4. Pass 2: exact same installer + ZIP, again `-Apply` on same checkout; require `PASS_ALREADY_INSTALLED_IDENTICAL`, 0 new / 122 identical. Do not switch package between passes.
5. Run:

```powershell
py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_apply_installed_state_v1.py
py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_version_identity.py
py -3.13 .\tools\c11d\e6\c11e_smoke18_chvis192_p13_preflight.py --project-root $Project
```

If journal exists without committed receipt, stop and preserve every transaction file; no same-run retry. No clone/stage/full copy.

## Roadmap / guardrails

E6 Smoke18 → E7 Matrix101 (54 Challenge + 27 Loop + 20 Drill) → E8 full C11-C→D+E regression → separate cutover. C11-C remains production authority. G4 visual-only expected scope: 18 rows, 8,370 compositions, 306 review PNG, concurrency 1, STOP_FIRST_FAILURE, Challenge timeout 180s; no audio/D3/FFprobe/mux/encode/dispatch/G5/release/WAV mutation. QImage SmoothTransformation and LSEQ direct capture remain; colorimetry UNDECLARED.
