# 01 — Baseline reconciliation and evidence pins

## Archive identity

| Item | Value |
|---|---|
| Uploaded archive | `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip` |
| SHA-256 | `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e` |
| Size | 76,661,427 bytes |
| Members | 31,797 |
| Uncompressed member bytes | 272,085,721 |
| ZIP integrity | `testzip() = None` |
| Extraction used for audit | `/mnt/data/.../project` only; not the user's checkout |

## Relevant repository facts

The repo is a Godot project with Python CLI tooling and a legacy PySide6 C11C operator suite. `c11c-suite/` says the suite is the canonical GUI/CLI operator shell and that GUI actions launch canonical scripts. It also says no sixth operational suite is allowed. RRSS therefore must be a separate service process, not another C11C Suite tab or another in-process producer workflow.

The repository has no root `services/` directory and no `docs/rrss_publisher/` at this baseline. The overlay creates only those new namespaces and a separate `tests/rrss_publisher/` path.

## Source pins observed in the supplied baseline

| Path | SHA-256 | Meaning |
|---|---|---|
| `prompts/C11E_MASTER_HANDOVER_20261218_V66.md` | `36a7ace761d1710133105085d50821660a0cfd63f2ab34c9af90f5e3c9adcbe3` | Current supplied C11-E handover |
| `docs/current/e/smoke18/20261218/C11E_SMOKE18_G4_CLOSEOUT_AND_HUMAN_REVIEW_20261218_V1.md` | `9e0afb482f9e442aad761b735ec5c91438672aafbde2dfa3924e7bdb2b323165` | G4 closeout + operator review distinction |
| `docs/current/e/smoke18/20261218/C11E_SMOKE18_G5_PREPARE_ONLY_PLAN_20261218_V1.json` | `96b1366bdbeab9782d91385b8fe893400fd8f702fe18dc520eb94a5b4e4777e2` | G5 prepare-only boundary |
| `docs/current/e/smoke18/20261218/C11E_SMOKE18_G4_HUMAN_REVIEW_OPERATOR_ATTESTATION_20261218_V1.json` | `2dd57711216dccd463d526e2d205f9dfa6165f0b82870f0d622e83c2c0130396` | Operator's 306-PNG visual-review attestation |
| `artifacts/tests/c11e/e6_g4_smoke18_visual_v19/G4_RUN_RECEIPT_V1.json` | `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74` | Immutable G4 technical receipt |
| `tools/c11d/d3/c11d_music_engine_v5.py` | `03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1` | D3 V5 source pin; not an RRSS dependency |
| `artifacts/production/c11e/E4C-SAC-T1-57fdf44b/native_source/saccade/VisualDrill_saccade_seed_12345_T1_constant_S075/production_manifest.json` | `7feeb2c96b7d35aa7b849f9f9aeea2a0c1b61e08d3d45b16cba31c3c842c4714` | Legacy manifest example; qualification/review only |
| sibling `*_social.txt` | `5dc984d26a0d40dabdf5a976965ec209f05e977b86573577f1fca35e1eb60b13` | Human copy sidecar, not an API contract |
| `docs/06_PRODUCTION_AND_DISTRIBUTION.md` | `98ed1f8175099a1cbde170a4bcfb8a4880a187ed33a843f171dc91436437f5f8` | Legacy C11-C distribution description |

These hashes must be recomputed in the live checkout before the AI agent relies on them. If a mismatch is expected because the active checkout has advanced, record the new source state; do not restore the older baseline bytes.

## Authority hierarchy / stale document warning

`AGENTS.md` in the archive is dated 2026-11-25 and still says E6 Smoke18 is active and visual review has not been accepted. That is stale relative to `prompts/C11E_MASTER_HANDOVER_20261218_V66.md` and the 2026-12-18 G4 closeout/attestation. The agent must not use that stale phase status to reopen G4. **Do not edit AGENTS.md as part of this RRSS work.**

The V66 handover says C11-C remains the production authority until E8 and explicit cutover; D4.8, D9.10, D-only compositor and Matrix V5 remain protected; G4 is closed operator-attested; and G5 is not authorized. The publisher must respect this authority.

## Actual legacy social output evidence

The example C11-C E4C production manifest includes:
- `schema`: `C11-C-PRODUCER-VISUAL-DRILL-PRODUCT-V3`;
- `delivery_profile`: `REVIEW_720`;
- `audio_enabled`: `false`;
- an absolute Windows MP4 path;
- a large embedded FFprobe record.

The sibling `*_social.txt` is a copy/paste artifact with title, description and hashtags, not versioned JSON. The inspected bytes display mojibake under UTF-8 decoding. It contains no destination account identity, rights clearance, explicit AI disclosure evidence, revision contract or event idempotency.

**Conclusion:** neither file can be ingested automatically as a publishable product. `REVIEW_720` is categorically non-publishable. The old manifest is a useful diagnostic input to a future read-only bridge only after a distinct release-grade contract exists.

## Smoke18 / G4 boundary

The G4 receipt reports 18 visual rows, 8,370 Loop+Drill pixel compositions and 306 review PNGs. It records `dispatch_invoked=false`, `G5_authorized=false` and `release_authority=NONE`. The operator's separate attestation accepts the visual review. That does not grant publishing eligibility. The 306 PNGs are review artifacts, not video uploads.

A publisher MVP may be developed and tested using synthetic fixtures or a separately approved existing release-grade product. Do not use G4 review outputs as publication samples.
