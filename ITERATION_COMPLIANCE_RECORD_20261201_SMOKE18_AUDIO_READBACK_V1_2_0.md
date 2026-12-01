# Iteration Compliance Record — Smoke18 Audio Source Readback V1.2.0 — 2026-12-01

## Objective

Advance the three-family Smoke18 programme after operator-confirmed Drill V1.1.3 direct installation, six-row PLAN_ONLY PASS and 18-QImage sampled visual fixture-consumption PASS. The overlay introduces a read-only audit of the 18 existing Drill WAVs and packages the refreshed project documentation/prompts in the same ZIP as the installer and implementation.

## Package payloads

1. `tools/c11d/d9/c11e_e6_drill_audio_source_readback_v1.py` — read-only evidence/WAV auditor.
2. `tests/c11d/d9/test_c11e_e6_drill_audio_source_readback_v1.py` — 11 focused tests.
3. Current authority V246, roadmap V164, document index V177, phase ledger V55.
4. Drill audio source readback contract and Smoke18 full-family executor gap matrix.
5. Direct-install contract Markdown + JSON.
6. README, compliance record, first prompt V20, continuation master prompt V20, next-window prompt V252.
7. Unique native PS5.1 direct-checkout installer; no generic `rehearse.ps1` filename.

All 15 payloads are ADD_ONLY destinations. The installer and manifest are package members but are not installed as payloads unless specified in the contract.

## Implementation boundary

The new Python script verifies exact PLAN_ONLY and visual readback report/receipt hashes and sidecars, cross-links all six plan wrappers, checks the 11 pinned adapter source anchors and exact source-bindings pin, rehashes the 30 existing native components before/after, and audits 18 existing WAVs. WAV format is PCM16 stereo at 44.1 kHz with exact row-bound duration; streaming peak/RMS bounds are retained from the existing E4C family music contract. It checks A/B same seed and SHA and C changed seed and SHA for each row.

The script uses Python standard-library file/JSON/SHA/wave operations. It does not import/run E4C execution, launch subprocesses, invoke FFmpeg/FFprobe/Godot, play/generate/modify audio, encode, mux, dispatch, consume batch ID or create media. It writes JSON-only test evidence under the declared test subtree.

## Validation performed in build environment

- Python compile: PASS.
- Focused unit tests: 11/11 PASS, Python 3.13.5, using synthetic WAV fixtures. Coverage includes valid PCM16 stereo 44.1 kHz, silent audio rejection, wrong sample rate/channels/sample width, source size/hash mismatch, A/B mismatch, C same-seed rejection, and duplicate variant path rejection.
- Package member/payload SHA, byte count and ZIP integrity: generated and verified in build process.
- PowerShell 5.1 AST: NOT EXECUTED in this Linux build environment; target native PS5.1 installer self-parses before any operation.
- Target-side direct Verify and Apply: NOT EXECUTED by builder; operator must verify exact package/sidecar on the single active checkout and separately approve Apply.
- Target-side 18-WAV readback: NOT EXECUTED by builder because this environment does not contain the user's live native media/evidence. It is the next operator gate after installation.

## Installer safety contract

- One active checkout only: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- No full checkout copy, clone, mirror, stage, `robocopy`, snapshot extraction or checkout-wide backup.
- ZIP opened directly; all entries and payloads hash-checked; nine protected pins checked; fifteen absent destinations/parents/path budgets checked.
- `Verify` read-only; receipt written outside checkout.
- `Apply` separate, receipt-bound, explicit approval; ADD_ONLY payloads only; exact ownership rollback.
- 220-character operational path budget retained.

## Governance and remaining work

This package does not change `E6_ACCEPTED=0/18`, Matrix V4 candidate/not-frozen, G3b incomplete, G4 blocked, G5 not authorized, or release authority none. It does not authorize final media, playback, generation, encode, mux, FFprobe, Godot, dispatch or batch ID. Challenge and Loop remain open as documented. Drill must still qualify full-frame E6 silent composition and later A/V execution under independent authority.
