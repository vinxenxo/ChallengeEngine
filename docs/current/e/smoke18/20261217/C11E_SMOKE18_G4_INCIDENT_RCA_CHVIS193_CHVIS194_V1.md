# Smoke18 G4 RCA — CHVIS193 authorization-token separator mismatch; CHVIS194 correction

## Incident

- Failed run: `CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5`.
- Final G4 manifest SHA-256: `ef57318d3f2403f05a1c118098a0bdae902c2aefaea7dcd0f77f882749e2b5e4`.
- Result: `FAILED_STOP_FIRST_FAILURE_NO_RETRY`; first Challenge invocation exited non-zero before runtime capture.
- One-shot is consumed. Never clear its marker, remove its state or retry it.

## Proven root cause

The P13 candidate `authorization_text` used the Windows project root with backslashes:

`c:\users\vinxe\projects\challengeenginev01_stateless`

The controller first globalized the project root using `ProjectSettings.globalize_path("res://")`, replaced path separators with `/`, and lowercased it. It then reconstructed its expected authorization token using:

`c:/users/vinxe/projects/challengeenginev01_stateless`

The first different character is position 306. All prior token components matched: plan SHA, plan-binding SHA, invocation descriptor SHA, Godot executable SHA, ordinal and audio/media/release restrictions. The engine identity probe had already passed. This is a P13 candidate generation defect, not a Godot, graphics, cache or installation failure.

## Corrective action

CHVIS194 is a fresh run ID and output root. All 18 descriptors, candidates and P13 approvals have new hashes. The signed `authorization_text` now uses lowercase forward-slash canonical project root to match the controller's existing runtime normalization. The Windows `project_root` JSON value and `--path` argv remain unchanged. The controller/scene are versioned CHVIS194 copies with equivalent capture logic; no capture or editorial behavior changes.

## Reuse boundary

The 18 scenario definitions, selectors, variants, seeds, sample frames, config hashes, editorial envelopes, Matrix V5, all 12 D-only semantic requests, 3,990 Loop LSEQ inputs, 4,380 Drill inputs, WAV assets and accepted prior gates are preserved. No previous media audit or accepted phase is repeated by the successor preparation package.

## Authorization and execution

A new P14 ID and final manifest binding are tied by exact SHA-256. Scope remains visual-only: Challenge → Loop → Drill; 18 rows; 8,370 pixel compositions; 306 review PNGs; concurrency 1; `STOP_FIRST_FAILURE`; no retries. G5/audio, FFprobe, mux, encode, dispatch and release are prohibited in G4.
