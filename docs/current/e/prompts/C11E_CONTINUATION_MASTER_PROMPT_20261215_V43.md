# C11-E continuation master prompt — V43 — 15 December 2026

Continue the existing ChallengeEngine C11-D/C11-E project from the active Windows checkout only:

`C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

Do not restart the project, repeat accepted gates, use Git/HEAD/status, clone, create a full checkout copy or stage a second checkout. Operator explicitly clarified that D+E two-pass installer testing is performed directly on the real active checkout, as done for branch C. Snapshots are context only and must never be extracted over checkout.

## 1. Mission and roadmap

Close E6 Smoke18 (18 rows: six Challenge, six Loop, six Drill), then E7 Matrix101 (54 Challenge + 27 Loop + 20 Drill), E8 full C11-C→D+E historical visual/audio/layout/editorial/GUI/CLI regression, and only then a separately approved cutover. C11-C remains production authority. `E6_ACCEPTED=0/18`.

Read the current versioned authority docs first:
- `docs/current/e/C11E_MASTER_HANDOVER_20261215_V49.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_PHASE_STATE_AND_NEXT_ACTIONS_20261215_V4.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_G4_INCIDENT_RCA_CHVIS192_20261215_V4.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_EVIDENCE_LEDGER_V25_20261215.md`
- `docs/current/e/smoke18/20261215/C11D_TO_C11E_FULL_FAMILY_ROADMAP_V169_20261215.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_DE_HARNESS_COMPLIANCE_CHVIS192_V4.md`
- applicable current D+E harness source files.

## 2. CHVIS191 incident — never retry

CHVIS191 G4 manifest `d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b` was P14-bound and run once. Challenge invocation 1 exited 2 before runtime capture because it compared the Godot banner (with short Git hash suffix) against `Engine.get_version_info().string`. The API returns Git hash separately. Preserve run state, consumed marker, first runtime authorization+sidecar and process log. Same-run retry prohibited; no captures/Loop/Drill/QImage/FFmpeg/audio happened.

## 3. CHVIS192 prepare-only candidate

Run `CH192_F1A69E6DDED9204903F32E07DCB8DE43`; plan SHA `4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970`; binding SHA `48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3`; controller SHA `6cda6aefb2a47c9491d64789aa3e007de49d7e6fd4126f9d4c7aca26db0e502d`; scene SHA `be9f35033915c5fc6b844cffc028a0003dc5b3ad7479f86b2aefab5f70189516`. Controller requires `string=4.7.1.stable.mono.official`, Git hash prefix `a13da4feb`, full executable SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. Actual scene is directly present in each P13 process argv. Eighteen P13 candidates pending; no fresh P13 approvals, P14 or runtime authorization.

## 4. APPLY V1/V2/V3 failures and V4 unified rebuild

- V1 `-ValidateOnly`: direct signed Int32→UInt32 cast overflow on ZIP `ExternalAttributes=-2119958528`; stopped before writes.
- V2 `-ValidateOnly`: bit-preserving cast correct, but constructed journal sidecar temporary as `.json.sha256.tmp`, absolute path length 222 > 220. Stopped before directory creation/journal/payload write. V2 was not applied.

- APPLY V3 `-ValidateOnly`: stopped at `PROTECTED_ANCHOR_PIN_IDENTITY_INVALID`, before any checkout write. The V3 package manifest and build test copied the 65-character `superseded_transcription` instead of `verified_sha256`; the test repeated that same wrong literal and was not an independent oracle. The correct verified SHA is `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` (64 hex; 12,996 bytes), verified against the source-rebind expected and actual fields. No V3 Apply was run.
- V4: one unified rebuild (not a patch chain). It retains bit-preserving ZIP mode extraction and symlink rejection `0xA000`; defines six short same-directory control temps `.c192ctl_001.tmp` through `.c192ctl_004.tmp`, `.c192_123.tmp`, `.c192_124.tmp`; uses the same precomputed values in path preflight and writers; checks all target/temp/control paths <=220; includes 122 payloads and an installed-state audit test. Do not mix V1/V2/V3.

## 5. Mandatory direct active-checkout two-pass protocol

1. Keep exact V4 ZIP, its `.sha256`, installer and installer `.sha256` together in Downloads. Verify the supplied hashes. Run native Windows PowerShell 5.1 from the checkout root and execute `-ValidateOnly`. Require AST PASS, 125 ZIP members, 122 payloads, 32 live source pins, 2 immutable anchors, old incident preservation, ADD_ONLY/reparse/collision and 220-char path checks, `VALIDATE_ONLY_PREFLIGHT_PASS_NO_CHECKOUT_WRITES`.
2. Pass 1: same V4 installer, `-Apply`, actual active checkout. Expected `PASS_INSTALLED_PREPARE_ONLY_RUNTIME_HELD`, 122 payloads and durable receipt/journal.
3. Pass 2: same V4 installer, same exact ZIP, same active checkout, `-Apply`. Expected `PASS_ALREADY_INSTALLED_IDENTICAL`, 0 new and 122 identical; receipt, journal, sidecars and all payloads rehashed. It must make no payload writes.
4. Do not run V1/V2. Do not change archives between passes. If journal exists without committed receipt, preserve all files/logs and stop; no same-run retry.

## 6. Tests and next gates

After pass 2, run:

```powershell
py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_apply_installed_state_v1.py
py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_version_identity.py
py -3.13 .\tools\c11d\e6\c11e_smoke18_chvis192_p13_preflight.py --project-root $Project
```

Review all 18 candidates and obtain fresh explicit P13 approvals; CHVIS191 approvals do not transfer. Then bind P13, independently audit final CHVIS192 G4 runner/manifest, obtain fresh P14 bound to exact manifest, install and execute once (STOP_FIRST_FAILURE/no retry), then human-review all 18 rows.

## 7. G4 boundary and E roadmap

Visual-only: 18 rows, 18 Challenge A/B/C invocations, 3,990 Loop LSEQ direct QImage `QImage_SmoothTransformation`, 4,380 Drill existing MP4 video-only FFmpeg RGB24 pipe/QImage; 8,370 compositions and 306 review PNG; concurrency 1; STOP_FIRST_FAILURE; 180s per Challenge. No audio decode/generation/playback/WAV mutation/D3/FFprobe/mux/encode/dispatch/G5/release. Loop colorimetry remains `UNDECLARED`. After E6: E7 Matrix101 → E8 full C→D+E regression → separately authorized cutover; C11-C remains production authority.
