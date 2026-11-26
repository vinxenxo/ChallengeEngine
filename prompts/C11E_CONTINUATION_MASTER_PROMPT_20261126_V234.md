# C11-E Continuation Master Prompt V234 — 2026-11-26

Continue the existing project from active Windows checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. The checkout is authoritative; never extract evidence ZIPs over it. No Git checks; commits operator-managed; source SHA pins enforced.

## Read first

1. `docs/master-prompts/C11E_MASTER_HANDOVER_20261126_V39.md`
2. `docs/current/e/C11E_CURRENT_AUTHORITY_20261126_V234.md`
3. `docs/current/e/C11D_TO_C11E_FULL_FAMILY_ROADMAP_20261126_V153.md`
4. `docs/current/e/C11E_E6_SMOKE18_EXECUTION_ROADMAP_20261126_V139.md`
5. `docs/current/e/C11E_E6_NEXT_GATES_20261126_V34.md`
6. `docs/current/e/C11E_E6_PHASE_LEDGER_20261126_V44.md`
7. `docs/current/e/C11E_INSTALLER_INCIDENT_REGISTER_20261126_V85.md`
8. `docs/current/e/C11E_E6_CHALLENGE_EMPTY_VALUE_SHA256_FIX_V3_RUNBOOK.md`
9. `docs/current/e/C11E_POWERSHELL_RUNNER_STYLE_GUIDE_20261126_V48.md`

## Accepted/no-repeat

E4A/B/C (E4C 20/20), E5 PASS_CLOSED_TEST_ONLY, Loop LSEQ 6/6 plus review, Drill E4C six accepted A/V rows, Challenge static 18 envelopes/117 vectors/9 route deps. Do not regenerate or rerun accepted evidence without a concrete regression.

## Current blocker

Runtime `E6CHALLENGERB_20261126T124713Z_DC4CA2DC` imported Godot, then failed at `CHALLENGE_001_A` because zero-length buffers reached `HashingContext.update()`. Five empty values are valid and correctly hashed. Exact one-file Consumer postimage: `c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc`.

V1 failed destination preflight. V2 staged 9/9 tests but failed at `File.Replace(...,$null,...)`; its catch attempts rollback, Consumer stayed at preimage. The PREPARE run `E6CDPREP_20261126T153314Z_FC3795F6` was executed despite failed install and is stale. Never approve its manifest `fe585fe688458211c05c834286426ae56a406dd48a15c106856aefd6e70b44fe`.

## Immediate operation

Use the V3 overlay and run only `RUN_INSTALL_AND_PREPARE.ps1`. This single fail-fast wrapper installs with a real same-directory backup, verifies exact source postimage + receipt + 9/9 tests, then runs fresh PREPARE_ONLY and confirms all 12 runtime dependency pins include the Consumer postimage. If install fails, PREPARE is not called. Do not paste the previous sequence of commands interactively.

After a V3 pass, build a dynamic approval/launch wrapper against those exact fresh paths/hashes, obtain exact approvals and create a new one-shot TEST_ONLY authorization. Previous auth `CHALAUTH_20261126T124709Z_22DD98C1` is consumed forever.

Runtime scope: one editor import +18 sequential Challenge no-media probes, max concurrency one, 300s each, stop first failure. Then G0 Loop compact evidence export and G1 Drill reuse; freeze exact Smoke18 6/6/6; separate Smoke18 A/V authorization. C11-C/D4.8 immutable/BLOCKED; renderer/dispatch/media OFF; E6 accepted 0; release authority NONE.
