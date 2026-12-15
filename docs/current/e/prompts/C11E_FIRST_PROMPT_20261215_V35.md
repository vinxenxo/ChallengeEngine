# C11-E first prompt — V35 — Smoke18 CHVIS192 APPLY V4

Continue ChallengeEngine C11-D/C11-E from the exact active Windows checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Do not restart, rerun accepted evidence, use Git, clone, copy the full checkout or stage a second checkout. Snapshot archives are reference only and must never be extracted over checkout. D+E installer two-pass tests must run on the actual active checkout, as was done for branch C.

## Read before action

- `docs/current/e/C11E_MASTER_HANDOVER_20261215_V49.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_PHASE_STATE_AND_NEXT_ACTIONS_20261215_V4.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_G4_INCIDENT_RCA_CHVIS192_20261215_V4.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_EVIDENCE_LEDGER_V25_20261215.md`
- `docs/current/e/smoke18/20261215/C11D_TO_C11E_FULL_FAMILY_ROADMAP_V169_20261215.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_DE_HARNESS_COMPLIANCE_CHVIS192_V4.md`
- current D+E harness docs.

## Current incident state

CHVIS191 G4 preflight passed but Challenge invocation 1 exited 2 before capture. Root cause: banner identity contained a Git suffix but the controller compared it to `Engine.get_version_info().string`, which excludes Git hash. The G4 one-shot is consumed; preserve its state/marker/authorization/log and do not retry.

CHVIS192 candidate run `CH192_F1A69E6DDED9204903F32E07DCB8DE43`; plan SHA `4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970`; binding `48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3`; controller `6cda6aefb2a47c9491d64789aa3e007de49d7e6fd4126f9d4c7aca26db0e502d`; scene `be9f35033915c5fc6b844cffc028a0003dc5b3ad7479f86b2aefab5f70189516`; 18 new pending P13 candidates. Correct version identity is Godot string `4.7.1.stable.mono.official`, separate Git hash prefix `a13da4feb`, full executable SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. P13 candidates already contain actual CHVIS192 scene path in argv.

## Installer incidents and recovery policy

V1 `-ValidateOnly` overflowed on signed Int32 ZIP attributes `-2119958528`; no writes. V2 corrected the bit pattern but failed path preflight because a journal sidecar `.tmp` suffix made a 222-char absolute path; no V2 Apply/write. V3 failed `PROTECTED_ANCHOR_PIN_IDENTITY_INVALID`: its manifest and test used the 65-char superseded D4.8 transcription rather than `verified_sha256`; it also stopped before writes. The canonical D4.8 SHA is `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`, 12,996 bytes, sourced and cross-checked from the V5 reconciliation record. V4 is a complete coherent rebuild with the same bit-preserving `ExternalAttributes` validation and symlink block, six short precomputed same-directory control-temp paths, a global 220-character preflight and 122 package payloads. Independent package/source audit is 30/30 PASS, CHVIS192 identity is 12/12 PASS and Python compile is 4/4 PASS. Native Windows PowerShell 5.1 and active-checkout two-pass results remain unclaimed until run by the operator. Do not reuse V1/V2/V3.

## Immediate task — V4 direct two-pass on active checkout

Native Windows PowerShell 5.1, exact project root:
1. Verify V4 ZIP and installer SHA sidecars.
2. Run V4 installer `-ValidateOnly`; require AST PASS, 125 members, 122 payloads, 32 source pins, 2 protected anchors, incident evidence PASS, all payload/control target+temp paths <=220, and zero checkout writes.
3. Pass 1: V4 `-Apply` once against this active checkout; expect `PASS_INSTALLED_PREPARE_ONLY_RUNTIME_HELD`.
4. Pass 2: same V4 installer and exact ZIP, `-Apply` again; expect `PASS_ALREADY_INSTALLED_IDENTICAL`, zero new and 122 identical.
5. Run the V4 installed-state test and existing version-identity tests, followed by read-only P13 preflight.

No clone/stage/full copy. Never manually remove the journal/receipt. If journal without committed receipt appears, stop and preserve. Same-run retry is prohibited.

## Roadmap and invariants

E6 Smoke18 → E7 Matrix101 (54 Challenge + 27 Loop + 20 Drill) → E8 full historical C11-C→D+E regression → separate cutover decision. `E6_ACCEPTED=0/18`; C11-C remains production authority. G4 visual-only expected scope: 18 rows, 8,370 compositions, 306 review PNG; 18 Challenge invocations, 3,990 Loop LSEQ/QImage SmoothTransformation, 4,380 Drill existing MP4 video-only FFmpeg RGB24 pipe/QImage; concurrency 1, STOP_FIRST_FAILURE, 180s timeout. No audio/D3/FFprobe/mux/encode/dispatch/G5/release or WAV mutation. Colorimetry `UNDECLARED`.
