# C11-E Smoke18 Drill Audio Source Readback Contract V3 — 2026-12-01

## Purpose

A read-only audit of the 18 existing Drill A/B/C family WAVs. It follows the accepted six-plan PLAN_ONLY and sampled 18-QImage visual fixture readback. It does not play, regenerate, modify or mux audio.

## Canonical source identity

The source-binding manifest uses repository-relative POSIX paths; the D adapter component report can store absolute Windows paths. These are allowed representations of one source only if both safely resolve under the exact active checkout and resolve to the same canonical file identity. Raw-string equality is not required. Exact file length and SHA-256 equality remain mandatory. Paths outside the checkout, traversal, missing files, reparse points, and duplicate canonical targets fail closed.

V1.2.0 incorrectly compared the raw strings and stopped before WAV inspection. V1.2.1 corrects this path identity comparison and includes 14 regression tests. The V1.2.1 readback code passed static validation but its installer Verify failed separately because its manifest schema and inherited installer expected different contract schema names. V1.2.2 fixes that installation contract mismatch; the WAV reader remains the V1.2.1 script.

## Required audit

- Six Drill rows and 18 existing A/B/C WAV files.
- Exact size and SHA for each source.
- PCM signed 16-bit little-endian, stereo, 44.1 kHz.
- Duration/frame count according to the family plan contract.
- Peak/RMS within the frozen source bounds.
- A/B same seed and audio identity; C changed music seed and changed content.
- Revalidate all 30 native components before and after.
- Revalidate all 11 source authority anchors before and after.
- Report/receipt JSON and SHA sidecars only.

## Installer contract

V1.2.2 adds 15 ADD_ONLY files directly to `{ACTIVE}` after native PowerShell 5.1 AST and direct Verify. The installer/manifest schema is `C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_2`. It checks root binding, preflight receipt requirements, read-only preflight flags, counts of nine pins and 15 destinations, and all no-copy/no-stage/no-clone/no-robocopy controls. Apply uses a separate exact token bound to archive SHA, root and receipt SHA.

## Boundaries

No audio playback, generation, modification, FFmpeg, FFprobe, Godot, encode, mux, media creation, dispatch, batch ID or release. This source audit is not human listening QA, mix QA, A/V sync, full visual rendering or E6 acceptance. Global state remains `E6_ACCEPTED=0/18`, G4 blocked, G5 not authorized and release authority none.
