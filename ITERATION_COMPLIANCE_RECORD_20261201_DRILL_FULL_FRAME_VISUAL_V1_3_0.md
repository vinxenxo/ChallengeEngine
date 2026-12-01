# Iteration Compliance Record — Drill Full-Frame Visual Readback V1.3.0

Date: 2026-12-01

## Scope delivered

- New D-owned TEST_ONLY full-frame visual readback helper and 26 focused unit tests.
- Direct active-checkout ADD_ONLY installer with native PowerShell 5.1 AST validation.
- Updated authority V249, roadmap V167, index V180, ledger V58, family gap matrix V4, visual consumption contract, machine receipt schema, install contract, README and all three continuity prompts.
- All documentation and prompts are members of the overlay ZIP; nothing is intended for loose Library upload.

## Technical behavior

- Uses only the three previously operator-confirmed Drill evidence chains: PLAN_ONLY, sampled QImage and 18-WAV source readback.
- Verifies their exact report/receipt SHA-256 values, sidecars, status, counts and cross-links.
- Verifies the pinned D E6 adapter, E4C consumer and 11 authority/source pins.
- Rehashes all 30 existing Drill components before and after.
- Decodes each of the six existing MP4s to an RGB24 stdout pipe and composes all 4,380 frames through the existing QImage consumer, one frame at a time.
- Validates PRE_ROLL title/native body/footer, GAME title/subtitle/CTA/native body and END_CTA native passthrough.
- Writes only JSON report/receipt and SHA-256 sidecars. No PNG/MP4/WAV or other media.

## Validation performed in build environment

- Python syntax compilation: PASS.
- Unit tests: 26/26 PASS.
- ZIP member SHA-256 and CRC: verified during package build.
- Manifest/payload/member cardinality, exact protected-pin list, destination uniqueness and operational temp path budget: verified during package build.
- Direct installer source derived from the previously operator-proven V1.2.2 direct-checkout installer; changed only for V1.3.0 schema and approval-token identity. It retains the one-checkout-only, no-copy/no-clone/no-stage/no-robocopy design.

## Not claimed as complete

- Native Windows PowerShell 5.1 AST has not been executed in this build environment.
- Target V1.3.0 Verify and Apply have not yet been run by the operator.
- The 4,380-frame target readback has not been executed; no target MP4/QImage result is claimed.
- No A/V playback, listening, mix, sync, final render, encode, mux, FFprobe, Godot or dispatch occurred.
- `E6_ACCEPTED=0/18`; G4 blocked; G5 not authorized; release authority none.

## No-repeat and scope protection

Challenge G2, Loop LSEQ, G0/G1/E4C/G3 and the 37 Option C tests remain closed. The new V1.3.0 gate is only full-frame Drill visual consumption; it does not rerun or relabel those passes.
