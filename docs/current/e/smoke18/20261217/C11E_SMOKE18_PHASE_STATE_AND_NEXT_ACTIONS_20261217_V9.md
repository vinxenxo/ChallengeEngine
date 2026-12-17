# Smoke18 phase state and next actions — 17 December 2026

## Current gate

CHVIS194 is prepared with new P13 bindings and a fresh P14 final manifest binding. CHVIS193 remains a consumed failed one-shot caused by a confirmed path-separator mismatch and is preserved as incident evidence. No successful Challenge, Loop or Drill G4 outputs exist from CHVIS193.

## Preserved accepted work

G0 PASS; G1 LSEQ; G2 Challenge; Drill E4C; G3 CLI; D-only semantic preparation V3; CHVIS193 preparation/install two-pass (180/180); CHVIS193 P13 and P14 prep verifications; Godot typed identity probe PASS. Do not repeat these accepted audits.

## CHVIS194 gate

1. Apply the CHVIS194 ADD_ONLY package on the active checkout in two direct passes.
2. Run the new runner `--preflight-only`. This rechecks the final manifest, P13/ P14 bindings, existing source pins and toolchain required for the one-shot.
3. If exact preflight markers pass, launch `--execute` once. STOP_FIRST_FAILURE, no retries.
4. On G4 PASS, review 306 PNGs and record human visual decisions. E6 acceptance remains pending review until then.
5. G5 music/audio follows review and a separate authorization. G4 performs no audio generation/decode/playback/mux/encode/FFprobe/dispatch/release.
