# C11-D → C11-E Full-Family Roadmap — V150 — 2026-11-25

## Product objective

D+E may replace C11-C as the production video factory only after E1 family-adapter connection, E6 Smoke18, E7 Matrix101, E8 historical C→E regression, independent acceptance, immutable freeze and explicit governance cutover. C11-C 2.19.12 remains the only production authority until then. Preserve distinct Challenge, Loop and Drill binders, timelines, editorial ownership and family music.

## Gate status

- E0 CLOSED.
- E1 PREPARE_ONLY; family adapters NOT_CONNECTED_E1.
- E4A/B/C ACCEPTED within their recorded scopes; do not repeat.
- E5 PASS_CLOSED_TEST_ONLY.
- E6 Smoke18 ACTIVE: 18 top-level A/V rows (6 Challenge, 6 Loop, 6 Drill); matrix not frozen; `E6_ACCEPTED=0`.
- E7 Matrix101 pending: 54 Challenge + 27 Loop + 20 Drill; CH008/009 held (11-second declared duration vs 12-second phase sum); 99 provisional.
- E8 pending historical regression, independent acceptance, freeze and explicit cutover.

## E6 progress — Loop full-timebase

Run `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` is a completed technical PASS for six full-timebase direct C11-C scene captures and six QImage PNG sequences:

- Report SHA-256 `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`.
- Receipt SHA-256 `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`.
- Authorization SHA-256 `69ea855b0205aec33b0e3f6601ab31cf1b406d228846b473c080903608776650`; consumed one-shot.
- Six selectors: 660, 690, 660, 600, 690, 690 frames; total 3,990 source PNG and 3,990 QImage compositions.
- Godot import, GDScript `--check-only`, and capture exit 0; three processes; 6/6 selector PASS; no failure in report; invocation-owned temporary project cleanup PASS.
- Operator explicitly confirmed complete-sequence visual review PASS for all six selectors on 2026-11-25. This is a separate operator decision, not a rewrite of the immutable technical receipt.
- FFmpeg/FFprobe/audio/mux/dispatch/BatchId/Smoke18 all false; `E6_ACCEPTED=0`; `release_authority=NONE`.

The uploaded evidence ZIP intentionally excludes the approximately 2 GB `source` and `composited` frame trees. The next read-only evidence export collects the six selector receipts, source/composite JSONL manifests, source metadata/snapshots and logs without copying PNGs. The exporter validates per-frame PTS, frame order, RGB24 hash/byte contracts and PNG presence. Do not rerun LSEQ.

### Loop residuals — keep separate and honest

- Source Closure V2 remains its historical 116 PASS / 2 PENDING / 0 FAIL receipt; do not rewrite it. Its two pending predicates are source colorimetry (UNDECLARED; no BT.709 assumption or transform) and the separate synthetic resampler qualification gate.
- The full-timebase run's per-frame manifests record RGB24 hashes and 2,764,800 bytes/frame; reconcile the actual six manifests/receipts using the read-only exporter before updating the source-closure status. The previous V2 receipt's `real_buffers_present=false` is historical and cannot be silently edited.
- Operator approval of the six real sequences is recorded, but it does not automatically close the synthetic color-bar/gradient/checkerboard resampler gate.
- LSEQ is a PNG sequence/compositor proof, not a completed Smoke18 A/V row. No MP4, audio, FFmpeg, FFprobe, mux or E6 acceptance is implied.

## Next phase — Challenge and Drill, parallel preparation / serialized execution

### Challenge

1. Preserve the existing six-selector proposal: CHALLENGE_001, 002, 004, 005, 006, 007. CH003 remains excluded from the sample due to seed collision; CH008/009 remain held pending timing authority.
2. Preserve the already-generated 18 A/B/B_REPEAT/C_CHANGED_MUSIC_SEED envelopes, 117 static vectors and their exact hashes. Do not regenerate them unless the evidence audit identifies a concrete missing/corrupt artifact.
3. Run a read-only reconciliation of the installed Challenge live-consumer readback plan, envelope lineage, 18 selector/variant references, current consumer/adapter pins, native HOOK/CTA ownership, phase windows, frame/timebase mapping and output collisions.
4. Prepare a separate Challenge runtime readback successor: exact scene/consumer route, six selector mappings, source pins, bounded process/output allowlist and negative controls. Runtime/Godot/media remains OFF until an exact separate TEST_ONLY authorization.
5. CH004 reuse remains conditional on its E4A.7 receipt and nested A/B/C hashes satisfying the final E6 predicates. Five fresh Challenge A/V groups remain; E3 music pilot is not generalized by implication.

### Drill

1. Reuse accepted E4C evidence; do not rerun its 20/20 closeout or accepted A/V batches.
2. Reconcile six E6 Drill rows against exact E4C receipts, selectors/types/variants, nested media hashes, review envelope and source lineage.
3. Verify `PRE_ROLL → GAME → END_CTA → DONE`, 3-second countdown and END_CTA ownership/precedence; native Drill binder remains the owner of its phase semantics. Preserve Drill family music and independent gameplay/music seeds.
4. Audit the existing D-owned Drill consumer and selector-authoring coverage against current source pins. Prepare a bounded six-row runtime/editorial readback plan with per-row receipts and negative controls.
5. No Godot, media, audio, FFmpeg/FFprobe or mux until a separate exact TEST_ONLY policy/manifest and approvals are in place.

### Integration order

Run the Loop evidence export/reconciliation first. Then complete Challenge and Drill read-only source/evidence preparation together, and run any approved runtime readbacks in separately bounded family scopes. Freeze the 18-row matrix only after exact selectors, seeds, profile, durations, fps/timebase, source/output hashes, provenance, family semantics, negative controls, A/V QA and human-review evidence reconcile. Only then prepare the separate Smoke18 media authorization.

## After Smoke18

E7 Matrix101 (99 provisional until CH008/009 timing is resolved), complete historical C→E coverage, then E8 independent acceptance, immutable freeze and explicit C11-C → D+E cutover.

## Immutable constraints

C11-C frozen manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` unchanged. D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` unchanged/BLOCKED. No protected C11-C mechanics/generator/audio/binder changes, no sixth module, no parallel Producer/binder/adapter. `GIT_CHECKS=SKIPPED`; `COMMITS=OPERATOR_MANAGED`; `SOURCE_FILE_PINS=ENFORCED`.
