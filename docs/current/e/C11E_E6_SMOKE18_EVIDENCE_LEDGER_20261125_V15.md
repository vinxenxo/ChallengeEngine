# C11-E E6 Smoke18 Evidence Ledger — V15 — 2026-11-25

## Global status

18 top-level audiovisual rows: six Challenge, six Loop, six Drill. `E6_ACCEPTED=0`; matrix not frozen. Candidate/requalified evidence and PNG-only technical sequences do not equal an accepted A/V row.

## Loop full-timebase technical evidence

Run `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` PASS:
- report SHA `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`;
- receipt SHA `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`;
- six selectors / 3,990 source PNG / 3,990 QImage composites / 30fps / time base 1/15360 / PTS step 512;
- import, GDScript parse-only and capture exit 0; six selector PASS; 3 Godot processes; cleanup PASS;
- operator full-sequence visual review confirmed PASS 6/6.

The evidence ZIP omits the large source/composited PNG trees. The metadata-only exporter reconciles six selector receipts, source/composite JSONL manifests, per-frame RGB24 hashes and 2,764,800-byte contracts, PTS/order and PNG existence without copying frames. Upload its small output ZIP to close the evidence lineage.

## Remaining Loop distinctions

- Full-sequence visual review is accepted by operator; no repeat review requested.
- Source Closure V2 is a historical 116/118 receipt and remains unmodified. Its source colorimetry is UNDECLARED; do not infer BT.709 or apply a transform.
- The synthetic resampler qualification gate is separate from the real-sequence visual review and remains pending until its own exact previews/decision are reconciled.
- LSEQ PNG sequences are not MP4/A/V, audio, mux, FFprobe or E6 row acceptance.

## Challenge / Drill evidence

- Challenge: retain 18 A/B/B_REPEAT/C_CHANGED_MUSIC_SEED envelopes and 117 static vectors; six proposed selectors 001/002/004/005/006/007; CH003 excluded; CH008/009 held; CH004 reuse conditional; five fresh A/V groups.
- Drill: E4C 20/20 and existing accepted A/V evidence remain reusable candidates; six Smoke18 row-level runtime/editorial readbacks still required. Preserve phase/countdown/END_CTA precedence and family music.
- No E4/E5 accepted evidence is to be rerun absent concrete regression.

## Row acceptance

Each row requires exact selector/family, source lineage, gameplay/music seeds, profile/duration/frame/timebase, full frame order, source/composite hashes, family binder/editorial semantics, correct family music, deterministic A/V output, authorized mux, FFprobe stream/duration/frame/audio/sync checks, negative controls, receipt/sidecar and operator review. Only then may it enter `E6_ACCEPTED`.
