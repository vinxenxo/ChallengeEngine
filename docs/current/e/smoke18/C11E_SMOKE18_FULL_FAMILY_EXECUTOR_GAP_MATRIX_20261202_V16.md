# Smoke18 full-family executor gap matrix — V16 — 2026-12-02

| Family | Rows | Closed test-only evidence | Open gate / no-repeat rule |
|---|---:|---|---|
| Challenge | 6 | V1.5.2 consumer contract; V1.6.0 geometry PREPARE_ONLY; G2 runtime readback 18/18; CH004 source audio listening PASS | V1.7.2 install 18/18 and tests 33/33 PASS; helper exit 0 generated V1 path instead of V2. Recovery audit reconciled existing outputs; both one-shot guards consumed. V1.7.3 stopped at Verify on one document-path collision; V1.7.4 preserves V2 and reissues the new design under V3, then requires fresh 18/18 preflight before any Apply. D9.9 consumer, field windows, geometry and visual-only capture path remain unproven. Fresh A/V: CH001/002/005/006/007. |
| Visual Loop | 6 | LSEQ full timebase/QImage sequence PASS and six-row review PASS | Final source branch/lineage, range, primaries, transfer, matrix, chroma, bit depth/plane layout and resampler still require explicit operator values. Do not infer `yuvj420p` or raw `pc`. |
| Visual Drill | 6 | Existing source inventory/readback 30/30, sample QImage, 4,380 full-frame QImage compositions and A/C listening PASS for six rows | Reuse existing assets; no regeneration. D+E composition, A/V sync, mux/FFprobe, final playback and visual/audio output review remain separate future gates. |

## Challenge source-pin correction detail

V1.7.1 install and external postimage audit passed. Its helper did not reach marker creation: `(path, bytes, SHA)` tuples were passed to `verify_file(root, path, SHA, bytes)` in the wrong order at both source-group precheck and route post-write rehash. V1.7.2 uses one canonical adapter for both groups and adds two regression tests. No D1.1 edit, pin relaxation, upstream receipt change or protected-pin change is allowed.

## Global gates

18 top-level rows total, not 36. Challenge's A/B_REPEAT/C_CHANGED_MUSIC_SEED are 18 nested probes. `E6_ACCEPTED=0/18`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `release_authority=NONE`.


## V1.7.2 / V1.7.3 / V1.7.4 precise disposition

V1.7.2 is not a full pass of the runner because the final path assertion failed after the helper succeeded. Its install, postimages, pins, tests, helper process and outputs were independently reconciled by the recovery audit (run `CHVISROUTEPREP2_20261202T222146Z_319A6F35`, SHA `7c9429c8e4b5085a832b0c891c4c5ed89eefc1055d1c6629f8f27430e86a0684`). V1.7.2 one-shot guards are consumed; do not repeat. V1.7.3 adds a separate new helper/test path with the correct V2 output root, marker binding and 36 regression tests. Runtime and media remain blocked.


V1.7.3 Verify was blocked before Apply by the single existing V2 pixel-layout document collision; the read-only scan report recorded 17 absent / 1 collision and 24/24 pins. Do not rerun V1.7.3. V1.7.4 renames only the new document destination to V3, retains the helper/test V3 bytes and 36-test suite, verifies the exact collision receipt, and must obtain a fresh 18/18 absent / 24/24 protected-pin Verify before Apply. All runtime and media gates remain blocked.


## Challenge V1.8.0 register status

| Area | Static source known | Runtime evidence | Open items |
|---|---|---|---|
| Visual route | V1.7.4 route-source audit 16/16; V1.5.2 contract 18/18 probes | No six-selector pixel readback | D-owned successor, exact argv, timeout, failure stop, viewport capture allowlist, one-shot authority |
| Pixel/layout | 540×960 logical, Header/Body/Footer dimensions | 0 captures | Safe area, CTA bounds, typography, asset fit, delivery/master transforms |
| Editorial | Field windows and 117 expected states | 0 D-consumer pixel assertions | Actual text consumption, clipping, CTA owner runtime counters; player/challenge identity still blocked |
| Music | D3 V5/profile, six gameplay seeds and A/B/C music seeds | 0 D3, 0 audio | BPM and duration policy; separate D3 TEST_ONLY authorization |

Drill and Loop gates remain independently governed and are not changed by this Challenge package.
