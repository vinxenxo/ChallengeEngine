# Smoke18 launch gate audit — 2026-11-28

**Decision: BLOCKED for full Smoke18 media execution.** This audit inspects the supplied checkout copy and V2 development drop only. It does not modify the active user checkout or run any renderer/media process.

## Verified current state

- Smoke18 V2 runner exposes only `PLAN_ONLY`; its CLI has no execute mode.
- Two PLAN_ONLY runs each passed 268/268 checks with separate receipts.
- Candidate matrix V4 is a candidate, not frozen or accepted.
- Challenge G2 is terminal `PASS_TEST_ONLY` 18/18; do not repeat it.
- Loop LSEQ is terminal test-only evidence for six selectors and 3,990 source + 3,990 composite manifest records. 18 frame-zero RGB24 payloads are rehashed. Full PNG files are absent from the supplied snapshot.
- Drill E4C has six matching receipts and 1,680 historical checks, but the supplied snapshot contains no Drill gameplay MP4 or WAV source binary (its sole MP4 is a Challenge R4 pilot fixture); E4C finals do not satisfy the E6 editorial fixture.

## Hard blockers

1. No final AV executor exists for the six Challenge rows, six Loop rows, and six Drill rows as a unified Smoke18 pipeline.
2. The current G4 execution manifest is still draft/unarmed. Godot/FFmpeg/FFprobe argv allowlists are empty and process counts are not pinned.
3. The current successor policy remains draft-only and explicitly disables Godot, FFmpeg, FFprobe, audio, mux, media, renderer and dispatch.
4. Row-level reuse decisions, exact input hashes, fresh output roots, timeouts and QA receipts are not frozen.
5. Loop has 2 unresolved color-closure items and no accepted six-selector D pixel consumer/final delivery path.
6. Drill needs live source MP4/WAV hash verification and E6 editorial recomposition; those binaries are absent from the supplied snapshot.
7. Challenge has G2 runtime readback but still lacks the six-selector audiovisual execution path and final E6 editorial/media QA.
8. D4.8 remains blocked/immutable; no D4.8 mutation is proposed.

## Launch decision

**Do not launch full Smoke18 media execution now.** Doing so would require inventing executable arguments, process bounds, input/output locations, or bypassing the unarmed manifest. PLAN_ONLY V2 has already passed twice; repeating it would not close the phase.

## Engineering order

1. Resolve Loop visual resampler and color metadata decisions.
2. Implement/qualify the six-selector Loop D consumer and final A/V path using existing LSEQ inputs, without repeating captures.
3. Implement Drill E6 editorial recomposition and live-rehash its existing MP4/WAV source components.
4. Implement Challenge six-selector A/V route from existing G2 readback, retaining five fresh A/V rows and CH004 requalification.
5. Resolve reuse for all 13 candidates and freeze the exact 18-row matrix.
6. Pin toolchain hashes, argv, process counts, limits, output paths and receipts.
7. Submit successor policy and execution manifest separately for exact operator review and approval; then reserve and execute one bounded Smoke18 test-only batch.

## Machine-readable record

`SMOKE18_LAUNCH_GATE_AUDIT_20261128.json` is the authoritative structured record of this assessment.
