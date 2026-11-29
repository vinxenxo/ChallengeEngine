# Challenge readback auditor — isolated pin repair experiment

**Purpose:** determine whether the fresh 9-pass / 1-fail Challenge audit suite could be repaired by updating only the source consumer SHA pin.

## Procedure

- Used only the extracted read-only checkout snapshot at `/mnt/data/smoke18_forensic_worktree`.
- Saved the original `tools/c11d/d9/c11e_e6_challenge_drill_readback_audit_v1.py` outside the tree.
- Temporarily changed `CHALLENGE_CONSUMER_SHA` from the obsolete `eba81fff...` to the current source hash `c0fb83b9...`.
- Ran only `tests/c11d/d9/test_c11e_e6_challenge_drill_readback_audit_v1.py` in the isolated snapshot.
- Restored the original audit file byte-for-byte; restored file SHA-256 is `bab22a8d9876ad4cf68c909b7a549f5899984788cfa158483abe73659f665579` and matches the saved original.

## Result

`2 failed, 8 passed`.

Both remaining failures are `CHALLENGE_CONSUMER_PIN_IN_PLAN_MISMATCH`. The auditor also validates the historical `E6CHEDITORIALBIND_20261119T074340Z_361029B4` plan, whose own embedded `consumer_source_pins.consumer_sha256` remains the old `eba81fff...` value. Updating only the auditor constant is therefore insufficient and would make the auditor compare incompatible generations.

## Correct engineering response

Do not mutate the historical binding plan or rewrite its receipt. Preserve that plan as historical evidence. Implement a separate, explicitly versioned audit contract that consumes the terminal Challenge G2 runtime-readback execution manifest/report (which pins the current consumer SHA `c0fb83b9...`), or make the legacy auditor explicitly version-aware and keep its historical pin immutable. The new audit must test both provenance chains separately.

## Safety

No user checkout writes. No source change retained in the extracted snapshot. No Godot, media, FFmpeg or FFprobe invoked. This experiment is diagnostic only and is not an accepted fix.
