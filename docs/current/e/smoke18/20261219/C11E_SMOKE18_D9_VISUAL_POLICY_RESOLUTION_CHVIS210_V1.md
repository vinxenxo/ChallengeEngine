# C11-E Smoke18 — CHVIS210 E6 D9 visual-policy resolution candidate — 19-12-2026

## Decision status

`DRAFT_PENDING_EXPLICIT_OPERATOR_AND_GOVERNANCE_APPROVAL_NOT_AUTHORIZED`

This is a bounded **policy candidate**, not an execution authorization. It is the next governance step after CHVIS209 passed `PASS_ALL_18_SOURCES_PINNED`. It does not execute or invoke any media tool.

## Why a separate resolution is mandatory

D4.8 R1V V2 remains protected at SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. Its authorized scope is limited to ten silent C11-C source-qualification invocations; it explicitly forbids Smoke18/Matrix99, D3/music/PCM and FFmpeg filters/mux. Historical E6 authority records require a separate Smoke18 TEST_ONLY policy to resolve that conflict. A new D9 plan or preflight PASS does not override D4.8.

Historical governance note: `C11E_E6_SMOKE18_TEST_ONLY_AUTHORIZATION_PROPOSAL_20261116_V2.md`, section “D4.8 conflict”. Preparation of a bounded successor/exception is a documentation step only; the candidate remains pending formal approval and leaves D4.8 V2 byte-identical.

## Proposed scope if separately approved

- 18 top-level rows: six Challenge, six Loop and six Drill.
- 18 new silent videos / 10,170 output frames, one visual file per row shared by A/B/C.
- Challenge: six fresh D9 captures (including CHALLENGE_004); no historical anchor reuse.
- Loop: six LSEQ_DIRECT_CAPTURE source-frame sequences only; all 3,990 QImage-composed frames must match the pinned G4 RGBA8888 ledgers.
- Drill: six exact E4C native MP4 inputs decoded video-only; all 4,380 QImage-composed frames must match the pinned G4 ledgers. No Media Foundation.
- Final video contract: one H.264 High stream, 720×1280, 30/1 fps, yuv420p, TV range, and zero audio streams.
- Existing 306 PNG review files remain byte-identical and are not regenerated. Human review remains `PENDING_0/18`.

## Challenge 60→30 candidate mapping

The E4A.6 CHALLENGE_004 plan documents 60 fps / 900 source frames to 30 fps / 450 delivery frames and eight boundary mappings: `0→0`, `89→178`, `90→180`, `299→598`, `300→600`, `389→778`, `390→780`, `449→898`. Those pairs are consistent with zero-based `source_frame_index = 2 * output_frame_index` (historical source: `C11E_E4A6_LIVE_ROOT_PIXEL_CAPTURE_PLAN_20261105_V2.md`).

CHVIS210 records that rule as a candidate only. It is not automatically generalized from CHALLENGE_004 to the other five selectors. The future PREPARE_ONLY adapter must bind the rule explicitly for all six, prove frame cardinality and phase boundaries, and submit it for approval before any capture or encode.

## Toolchain and execution state

CHVIS209 pinned Godot 4.7.1, FFmpeg 9.0 and FFprobe 9.0 by exact path/bytes/SHA. CHVIS210 carries those pins forward as candidates; it does not invent an FFmpeg filter or command line. Exact argv, invocation counts, timeout, concurrency, output/log allowance, and stop-first-failure behavior remain unbound until a tested PREPARE_ONLY D9 adapter emits the final execution manifest.

**No invocation is permitted at this stage:** Godot 0; FFmpeg 0; FFprobe 0; D3 0; audio 0; mux 0; dispatch 0. No BatchId is reserved or consumed.

## Explicit prohibitions remain

No D3, music generation, PCM/WAV/AAC read or write, audio decode, mux, G5, dispatch, production renderer, production media, release or promotion. Do not change C11-C, gameplay definitions, RNG, binders, D9.10, the D-only compositor, D4.8 V2, or any accepted evidence. Do not rerun G4 or regenerate/review the 306 PNG again.

## Required next sequence

1. Install CHVIS210 ADD_ONLY and run its read-only preflight/tests.
2. Implement the PREPARE_ONLY D9 execution adapter and exact process/argv manifest; test it without any external process launch.
3. Close the Challenge frame-mapping, Challenge selector command, FFmpeg decode/encode and FFprobe QA contracts.
4. Obtain explicit operator/governance approval of the narrow E6 visual-only policy resolution candidate.
5. Create a separate exact SHA-bound D9 one-shot authorization. Until then, every media/runtime operation stays blocked.

The machine-readable candidate is `definitions/c11d/test_only/C11E_SMOKE18_D9_VISUAL_POLICY_RESOLUTION_CANDIDATE_CHVIS210_V1.json`. The gap register is `definitions/c11d/test_only/C11E_SMOKE18_D9_EXECUTION_AUTHORIZATION_GAPS_CHVIS210_V1.json`.
