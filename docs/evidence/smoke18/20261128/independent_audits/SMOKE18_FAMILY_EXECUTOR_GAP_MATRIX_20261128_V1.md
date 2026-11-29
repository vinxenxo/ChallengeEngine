# Smoke18 family executor gap matrix — 2026-11-28

This note records the current checked-out executable interfaces and why none of them is yet a valid common Smoke18 production runner. Source SHA-256 values were recalculated from the user-supplied checkout export `0e8e6f76499031912b2b85c3b74dacf98ee649d2310530015811a014bf6e6675`.

## Challenge (6 rows)

| Existing source | Current CLI / contract | Actual scope | Why it is not the Smoke18 Challenge executor |
|---|---|---|---|
| `tools/c11d/d9/c11e_e4a6_challenge_live_editorial_envelope.py` | `--root`, required `--output`, `--show-hook-countdown on|off` | Builds an E1-bound live editorial envelope. Its raw request is hard-bound to `CHALLENGE_004`, gameplay seed 314159, music seed 840001, `REVIEW_720`, test origin, and preparation-only state. | Single selector; no render; no six-row orchestration; E1 remains not dispatched. It is not a D-owned production media consumer. |
| `tools/c11d/d9/c11e_e4a_challenge_av_review.py` | `--root`, `--base-run`, `--compositor-run` | E4A4 isolated CH004 audio/mux review. It pins E4A.2 + E4A.3, the 15-second/450-frame CH004 review video, then prepares A/B/C intents, D3 V5 music, mastering, AAC mux and FFprobe checks. | Hard-coded to CH004; the E4A.3 record explicitly says visual placement is not approved and this is audio-mux review only, not a D overlay composite. It cannot cover the other five Challenge rows. |
| `c11c-suite/c11c-producer/c11e_e3_audio_pipeline.py` | Python API `run_e3_audio_pilot(...)` | R4 Challenge 001 audio pilot; A/B/C audio determinism, QA and source verification. | Pilot fixture only, not the six canonical Challenge durations/family AV batch; this audio pilot declares no FFmpeg mux. |
| `tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd` | Godot consumer source, no standalone CLI | Current D consumer source is pinned at `c0fb83b...`. | Must be exercised by the six-selector runtime path and shown to render correct visible, non-black D-owned editorial content with phase windows, suppressed zero-second values and per-row receipts. A source pin/readback is not a visual acceptance. |

Canonical Challenge rows: `CHALLENGE_001` (seed 193847, 9s/540f), `002` (987654, 10s/600f), `004` (314159, 15s/900f), `005` (998877, 7s/420f), `006` (884422, 9s/540f), `007` (7770001, 10s/600f), all 60 fps. A/B music seeds are equal per row; C changes only music seed. The G2 18 nested runtime probes are complete and must not be rerun. The missing work is the post-readback audiovisual route and E6 fixture rendering/review, not G2.

## Loop (6 rows)

| Existing source | Current CLI / contract | Actual scope | Why it is not the Smoke18 Loop final-delivery executor |
|---|---|---|---|
| `tools/c11d/d9/c11e_e6_l4_loop_six_selector_executor_v1.py` | `--project-root`, `--godot-exe`, explicit `--execute` required | Runs the L4 six-selector capture flow: prep audit, copies project closure to TEMP, Godot editor import, one direct RGB24 source frame per selector, QImage frame-zero composition, receipts. | It is one source frame per selector, not full-duration output; current policy/manifest constants require `DRAFT_PREPARED_NOT_APPROVED_NOT_EXECUTION_AUTHORIZED` / `DRAFT_UNARMED...`; it does not encode/mux final MP4 or audio. Do not execute again under the current gate. |
| `tools/c11d/d9/c11e_e6_loop_option_c_frame_compositor_v3.py` | Pure API `build_composition_plan(...)`, `compose_rgb24_frame(...)` | Deterministic, dependency-free one-frame RGB24 Option C compositor: rational area resampling, 720×1280 canvas, 504×896 content region. | No file I/O, selector binding, video timeline, encoder, audio or mux. It is a frame function, not an AV runner. |

LSEQ is closed test-only evidence: six selectors, 3,990 source + 3,990 composite manifest records, 12 manifests rehashed, 18 frame-zero RGB24 raw payloads rehashed, six frame-zero QImage visual acceptances. The 3,990+3,990 PNG byte streams are not included in the checkout export. Color closure remains 116 PASS / 2 PENDING; source color space/primaries/transfer are undeclared. No yuvj420p/pc → yuv420p/tv normalization is approved. The next Loop work is the color/resampler/profile adjudication and final Option C → encode → native family music → mux → FFprobe → visual/audio review route, without recapture.

## Drill (6 rows)

| Existing source | Current CLI / contract | Actual scope | Why it is not the Smoke18 Drill final-delivery executor |
|---|---|---|---|
| `tools/c11d/d9/c11e_e4c_drill_execution.py` | `--request` required; `--project-root`, `--origin GUI|CLI`, optional `--ffmpeg`, `--ffprobe`, `--python` | One canonical D9.9 request through E1, visual composition consumer, native family music, FFmpeg mux and FFprobe; creates one E4C A/V qualification run. | Single-request entrypoint; E4C output uses historical selector/tier copy, not the E6 Drill fixture. There is no six-row E6 batch or E6 editorial consumer/recomposition acceptance. |

Six E4C receipt JSON files, six row receipt hashes, 91 source pins per row and 1,680 historical checks have been verified. The actual source MP4/WAV binary payloads are absent from this checkout export, so the binary components cannot yet be rehashed live. The E4C finals are not E6 final outputs. Reuse gameplay/music only after the actual source MP4/WAV paths are revalidated; do not rerender or regenerate music solely because the E6 text needs recomposition.

## Common coordinator contract still required

The production runner needs to bind exact, source-pinned values for:

1. Per-row executable paths, file hashes, versions and runtime dependencies.
2. Full `argv` allowlists, cwd, environment allowlist and process count/concurrency.
3. Per-row input roots and hashes (including live binary rehash for Drill).
4. Per-row output roots, exact expected file list/counts and overwrite/idempotency policy.
5. Source and delivery timebase, codec, frame count, pixel format and color metadata.
6. Timeout, stop-on-first-failure, cleanup and partial-evidence preservation semantics.
7. A/B/C seed isolation per row and proof that C changes music only.
8. Receipts, sidecars, FFprobe, visual QA, audio QA and per-row operator acceptance.

No final G4 policy or execution manifest can be pinned until these values are known and immutable. Policy and manifest approvals remain separate operator actions. This document and the PLAN_ONLY runner do not authorize media production.

## Source pins

| Source | Bytes | SHA-256 |
|---|---:|---|
| `c11e_e4a6_challenge_live_editorial_envelope.py` | 14,855 | `9ea0219f681a912760de3bcdf2469f8a3812a7afe7fb3f5ac569664f354ac18e` |
| `c11e_e4a_challenge_av_review.py` | 30,235 | `a31083dcad457b2621610ae68d180a9797cdeb12537a300150e53ec880ee06de` |
| `c11e_e3_audio_pipeline.py` | 39,483 | `46b087683a3dcb460601c925373b84e390999d44d73141328285e6c8a633ba5d` |
| `c11e_e6_l4_loop_six_selector_executor_v1.py` | 26,967 | `4c9c0aa552e48af49c957f63106d2f6987ca2175975ba9409b4d39aba7af4249` |
| `c11e_e6_loop_option_c_frame_compositor_v3.py` | 7,795 | `2c91a5539b02e492620ffd0ec5b45fbbf7953f4627ed060fe4cf7e46501e8093` |
| `c11e_e4c_drill_execution.py` | 53,851 | `b7cbf7bd97f76f4c2e339840fc694d3f5b0e50186ba2456e45ff00e585751abe` |
| `c11e_production_cli.py` | 4,867 | `3e530e535accc31455207d1e8e3253140c95b390348b4ee252ec8b5ee140869a` |
| `universal_producer_cli.py` | 3,480 | `c648a3722299b4700a9b74d1cabc6cac1fa48ad6275497ae8073bc07f442bb54` |
| `C11EChallengeLiveEditorialConsumer.gd` | 26,627 | `c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc` |

## Disposition

This is a current-code contract inspection. No Godot, FFmpeg, FFprobe, renderer, audio, mux, dispatch or production process was executed. G4 remains blocked; G5 remains unauthorized; E6 acceptance remains 0/18.
