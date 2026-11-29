# C11-E Master Handover — 2026-11-26 V37

## Mission

Continue E6 toward Smoke18 by completing the Challenge runtime readback. Keep all prior accepted E4A/E4B/E4C/E5 evidence closed and reused. Do not create a new audit loop.

## Current blocker

Artifact scan exclusion V1 installed PASS on the operator host. The next PREPARE_ONLY failed before Godot launch with `GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS:tests\C10CPreparePhysicalFixtures.gd`. The sole match was a legacy test-fixture output directory constant. Its operator-confirmed SHA is `A91DAA362D03108B21D9F7C6C1C3A127253B1E86E61F998F3A563DDFFABA57F7`.

## Fix and next action

Install the V1 fixture-output-literal overlay, which grants a single fail-closed exception bound to that exact path, full file hash and sole exact `OUTPUT_DIR` line. It does not change the fixture, `.gdignore`, gate, executor, envelopes or runtime scope. Then run the preparation runner once. If preparation passes, inspect its newly emitted policy and manifest hashes; only then issue fresh approvals and one one-shot authorization, followed by one runtime invocation.

## Non-negotiable rules

No Git checks; operator-managed commits; SHA-256 pins. Use PS 5.1 and Python 3.13.14. Keep Godot timeout 300 seconds, stderr-zero requirement and max concurrency 1. Stop on first failure. Never reuse the retired authorization. No FFmpeg/FFprobe/audio/mux/media/renderer/dispatch in this gate. `E6_ACCEPTED=0`, `RELEASE_AUTHORITY=NONE`.
