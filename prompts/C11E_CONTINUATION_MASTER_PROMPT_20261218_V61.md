# C11E CONTINUATION MASTER PROMPT V61 — CHVIS206 — 18-12-2026

Continue C11-E Smoke18 from CHVIS206. First read `prompts/C11E_MASTER_HANDOVER_20261218_V67.md` and `docs/current/e/smoke18/20261218/C11E_SMOKE18_CHVIS206_HISTORICAL_D_DECISIONS_AND_G5_CANDIDATE_V1.md`.

Current baseline is `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip`, SHA-256 `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`. Historical baseline references in older V66/V60/V52/V292/CHVIS205 documents are not errors; they predate this newer snapshot.

CHVIS205 is already installed on the active checkout with PS 5.1 ValidateOnly, Apply and idempotent Apply; 19/19 installed; 16/16 tests; read-only baseline preflight PASS. Do not reinstall or rerun G4. Human review of 306 PNG is operator-attested and accepted; do not repeat.

Historical D records plus the operator's current instruction resolve the Smoke18 Challenge test-only parameters: 104 BPM, variation index 0, A/B music seed 840001, C 840002, duration from canonical Challenge phase sum per selector with exact FFprobe confirmation of the final D-composited silent visual (9/10/15/7/9/10 s). These values are not product defaults. Keep E1 general tempo/duration null. D3.2's 4 s is only a deterministic test duration. Loop and Drill retain C11C family-native music and WAV bytes.

Decision record: `2c9772099db5e2c9c3406d76f1addbf27e8fd4d869aee4b1aaa9680bb06984e2`. G5 manifest candidate: `a9a9ec8d7061d45c53b0fcdbb756895a76003d52db9d6e2ea526a6b4af0a3993`. Candidate status is BLOCKED, not final/executable. Unresolved live checkout items are listed in the candidate: six Challenge visual MP4 input path/hash bindings, Loop WAV source paths, revalidation of all 18 Drill source WAVs, FFprobe path/version/SHA, output-root absence.

Next: install CHVIS206, run its tests, run `tools/c11d/e6/c11e_smoke18_g5_candidate_preflight_chvis206_v1.py --project-root $Project`; capture the full output. This tool is static/read-only; it must not invoke D3, FFmpeg, FFprobe or media/runtime. Resolve blockers by read-only path/hash capture and create a new final manifest version. Run a separate final-manifest preflight. Present its exact SHA and effects. Do not execute G5 until one-shot approval is explicitly bound to that SHA.

Strict ADD_ONLY, active checkout direct, no Git/clone/snapshot extraction, protected anchors intact, STOP_FIRST_FAILURE, no same-run retry. C11-C remains production authority until E8/cutover.
