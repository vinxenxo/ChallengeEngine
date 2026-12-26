# C11E Master Handover V84 — E1B1 coordinated integration candidate

Date: 2026-12-26  
Status: source candidate only; not installed.

## Completed evidence

- H4 sink: 13/13 synthetic tests on Windows Python 3.13.14.
- H4 protected pins: 25/25 combined evidence; C11C and D4.8 files match the Dec 23 reference snapshot. V1 runner defect was two malformed 63-character expected constants, corrected only in supplemental evidence; protected files untouched.
- E1 binding V1: 21/21 tests on Windows Python 3.13.14; PS5.1 AST PASS; 12/12 source pins PASS; zero checkout writes/process/media.

## Current work

A coordinated E1B1 source candidate has been constructed from the verified Dec 23 snapshot. It contains three source replacements (E1 service, Producer GUI, CLI), one helper ADD_ONLY module and static tests. The E1 service now owns binding creation. GUI and CLI call the same pinned service and return/consume the adjacent binding. GUI asks E1 to validate semantic binding parity.

H2 V1 is not changed. Its old E1 source pin makes it unsuitable as the live path after the E1 source successor, so GUI and CLI no longer call H2 V1. Historical H2 receipts are preserved as historical records.

The Drill A/V GUI button and CLI switch are hard-held in this candidate pending a separate authorization. This prevents a PREPARE_ONLY binding from enabling A/V execution.

## Next operator step

Run the read-only E1B1 candidate preflight from an extraction outside the checkout. Do not install yet. The preflight requires exact original hashes of three replacement targets, the 12 source pins, C11C/D4.8/Matrix V5 protected pins, H4 supplement receipt hash, and exact package payload hashes. On success it will emit a receipt only under Downloads.

A subsequent installation requires explicit one-shot approval for the exact ZIP SHA and replacement hashes. Apply is not included in this package.

## No-go boundaries

No adapter invocation, QProcess, subprocess execution from GUI, E1 request run, CLI plan run, Godot, FFmpeg, FFprobe, audio, mux, capture, encode, D9, G5, D4.8, release promotion or changes to `CONTINUE.md`. No C++, no second factory, no second process owner. Release remains NONE and E6 remains 0/18.
