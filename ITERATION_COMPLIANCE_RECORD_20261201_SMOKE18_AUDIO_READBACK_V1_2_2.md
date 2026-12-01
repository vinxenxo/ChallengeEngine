# Iteration Compliance Record — Smoke18 Audio Readback V1.2.2 — 2026-12-01

## Scope

Correct the V1.2.1 installer/manifest contract-schema mismatch. V1.2.1 installer Verify stopped at line 113 because the manifest declared `C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_1` while the inherited installer required `C11E-DRILL-DIRECT-ACTIVE-INSTALL-CONTRACT-V1`. This occurred before direct destination preflight or any checkout mutation.

V1.2.2 sets the manifest and installer to the same exact schema `C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_2`. The installer also validates exact checkout root, approval/receipt requirements, read-only preflight write flags, 9 pin/15 destination counts, and false flags for full copy, staging, clone and robocopy.

## Retained readback code

The included audio readback remains the corrected V1.2.1 implementation: source-binding relative POSIX and component-report absolute Windows paths are resolved safely beneath the sole active checkout and compared by canonical file identity. Exact bytes/SHA are unchanged. Static readback tests remain 14/14 and `py_compile` PASS.

## Packaging validation

- Installer-to-manifest exact schema contract: PASS.
- Direct-only and preflight safety-field consistency: PASS.
- 15 ADD_ONLY payloads, 9 protected source pins and 220-character limit: PASS.
- ZIP member SHA-256, CRC, unique member names, payload binding and manifest cross-check: PASS.
- Installer source has no checkout-copy, `robocopy`, clone, mirror or staging operations: PASS.
- Native Windows PowerShell 5.1 AST: NOT_EXECUTED in build environment; mandatory on operator Windows before Verify/Apply.
- Target direct Verify and Apply: NOT_EXECUTED; await operator results.

## Boundary

No WAV source, MP4, plan, report, receipt or project checkout is modified by build. No audio playback/generation, FFmpeg, FFprobe, Godot, encode, mux, media, dispatch, batch ID or release. `E6_ACCEPTED=0/18`; G4 blocked; G5 not authorized; release authority none.
