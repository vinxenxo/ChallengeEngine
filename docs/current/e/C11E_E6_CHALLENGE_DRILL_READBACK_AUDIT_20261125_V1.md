# C11-E E6 Challenge + Drill Readback Reconciliation — V1 — 2026-11-25

## Purpose and disposition

This read-only audit revalidates the existing Challenge static consumer contract and the six selected E4C Drill A/V reuse candidates against the active checkout. It writes one report, receipt, sidecars and compact ZIP under a unique `artifacts/tests/c11e/e6_challenge_drill_readback_audit/<RUN_ID>/` directory. It does not invoke Godot, FFmpeg, FFprobe, audio, mux, a renderer or dispatch. It does not create media or consume a BatchId.

The audit is **not** an E6 acceptance receipt. `E6_ACCEPTED=0`, Smoke18 is not frozen and `release_authority=NONE` remain authoritative.

## Local baseline validation of the audit implementation

Before packaging, the audit was executed against the read-only 2026-11-20 checkout archive (85,143,015 bytes; SHA-256 `0575704d199e3fe4a1ce917e8521fc649c504565b62bf2c72cf4662196757cbc`; 25,490 members; CRC PASS). It returned `PASS_STATIC_CHALLENGE_AND_DRILL_RECONCILIATION_RUNTIME_HELD`:

- Challenge: 18/18 envelopes, six selectors, 117/117 sample vectors, 27 visible and 27 zero-window-suppressed field slots; 9/9 additional runtime route dependencies pinned; binding lineage and consumer/adapter pins pass.
- Drill: six exact E4C receipts; all six family/tier/profile/seed/timebase contracts pass; 1,680/1,680 nested output/source-reference checks are PASS in the pinned historical Hydration V2 report; 91/91 distinct Drill source files rehash against the reference checkout.
- Focused tests: 10/10 PASS on Python 3.13.14 using the same read-only snapshot.

This is build-host evidence only. The Windows runner will repeat the same exact hash checks against the active checkout and will stop on any source or artifact drift.

## Challenge reconciliation

The existing readback plan `E6CHLIVECONTRACT_20261119T081811Z_D0FCF727` remains static-only. It contains six selectors and 18 A/B/B_REPEAT/C_CHANGED_MUSIC_SEED envelopes, with 117 frame vectors. The selected Challenge sample remains 001/002/004/005/006/007; 003 is excluded from this sample due to seed collision; 008/009 remain held because the declared 11-second duration conflicts with the 12-second phase sum.

The audit verifies the plan and receipt hashes, all 18 envelope hashes and sidecars, selector/variant identity, gameplay/music seed separation, null product tempo/duration fields, planned output nonexistence, current consumer/adapter hashes, nine additional runtime source dependencies and the earlier editorial-binding install/manifest/receipt lineage.

**Important boundary:** the six-selector D9 Movie Maker/orchestration seam is not present. Existing E4A.6 and E4A.7 are CHALLENGE_004-only; the existing E3 D3 V5 pipeline is CHALLENGE_001-pilot-only. Do not call them as generic six-selector workers. Five fresh Challenge A/V groups remain; CH004 reuse is conditional on the final E6 predicates. A D9-owned selector-generic PREPARE_ONLY orchestrator must be implemented and pinned before Challenge runtime preparation can advance.

## Drill reconciliation

Six historical E4C rows are reused; no E4C matrix, A/V batch or media is regenerated:

| E6 candidate | Family/tier | Duration | Frames | Receipt SHA-256 prefix |
|---|---|---:|---:|---|
| E6-DR-01 | tracking / 2 | 27 s | 810 | `f95e9b4e787f` |
| E6-DR-02 | pursuit / 1 | 23 s | 690 | `57206b4560b9` |
| E6-DR-03 | saccade / 1 | 23 s | 690 | `930ba103153f` |
| E6-DR-04 | peripheral_scan / 1 | 23 s | 690 | `eb290666163d` |
| E6-DR-05 | tracking / 5 | 27 s | 810 | `6e55dc3fd4fc` |
| E6-DR-06 | peripheral_scan / 5 | 23 s | 690 | `5644ffa386c2` |

Each original receipt is SHA-pinned and its six-row family/tier/profile, gameplay seed 12345, music seeds 840001/840001/840002, pre-roll/game/end-CTA frame counts, final video/audio metadata and A/B/C stream-isolation predicates are revalidated. The three historical source-pin stages in each receipt must be identical; 91 distinct pinned source files are rehashed against the active checkout.

Hydration V2 (`E6HYDRATE_20261118T073344Z_1A9D7C52`) is pinned by report SHA `11f0eeba941f4740759132b3ba984eecf80c68a69aad27fe605a81a4ff8f5a77`. Its overall status is `BLOCKED_E6_REUSE_EVIDENCE_INCOMPLETE` because of exactly two historical CH004 nested source-pin divergences (the D9 editorial model and E1 service). It records zero other failures and 1,680/1,680 Drill nested file checks PASS (280 for each of the six rows). This audit does not misattribute those CH004-only failures to Drill and does not rewrite the old Hydration V2 report. The six Drill media binaries are not copied into the readback ZIP; their historical nested hash verification is linked to that exact report. The six receipt and 91-source-pin live rechecks are separate current-run checks.

### Drill timebase decision

The exact user decision record `C11E_E4C_DRILL_COMPOSITION_OPERATOR_DECISION_RECORD_20261112_V2.json` is pinned. It explicitly approves D-owned design/contract implementation and focused visual/pixel requalification from existing media. GAME uses native `social_regions.body_rect`; final presentation index is `pre_roll_frames + game_payload_frame_index`; native PRE_ROLL and END_CTA are preserved. The older source ownership audit contains a stale “not approved” phrase; the exact-hash V2 user decision supersedes that field. This decision does **not** authorize Godot invocation, new media creation, audio, production renderer, dispatch or release.

## Next actions

1. Run the fixed LSEQ metadata exporter once and upload its compact ZIP. It validates the six Loop receipts/manifests, PTS/order/RGB24 contracts and PNG presence without copying PNGs. Do not rerun LSEQ.
2. Install and run this Challenge/Drill readback audit once against the active checkout. If all pins reconcile, preserve its report and receipt.
3. Prepare the Challenge D9 multi-selector orchestrator in PREPARE_ONLY and a separate bounded Drill runtime readback contract. Use the existing family-owned binders/timelines; do not introduce a parallel Producer, binder or family adapter.
4. Prepare exact, independent Challenge and Drill TEST_ONLY policies/manifests and obtain scoped approvals before any Godot or media invocation. General permission to continue engineering is not runtime/media authorization.
5. Reconcile all 18 E6 row-level predicates and freeze Smoke18 only after the required evidence, A/V QA and human reviews are present.

## Governance

C11-C frozen manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` remain immutable; D4.8 remains BLOCKED. E1 PREPARE_ONLY; renderer OFF; production dispatch/media false; D9.10 PREPARE_ONLY; D9.14/D9.16 BLOCKED; D9.17 BLOCKED_NO_GO; D10 BLOCKED_FOR_PROMOTION. `GIT_CHECKS=SKIPPED`; `COMMITS=OPERATOR_MANAGED`; `SOURCE_FILE_PINS=ENFORCED`.
