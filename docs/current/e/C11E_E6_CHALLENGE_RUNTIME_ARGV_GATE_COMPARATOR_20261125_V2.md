# E6 Challenge argv gate comparator correction — V2 — 2026-11-25

## Incident and state

The approval gate again stopped at `INVOCATION_ARGV_NOT_EXACT:1`, before asking for approvals. No authorization record was created and Godot remained unrun. The observed line number/signature corresponds to the original exact joined-string comparator; the V1 patched comparator would emit a token-index suffix. The V1 repair therefore was not active for that invocation, or the shell was invoking a different gate path. This V2 installer accepts only the known original gate SHA or the known V1 patch SHA and writes one canonical V2 postimage.

## Minimal correction

The manifest builder constructs absolute Windows paths with Python `ntpath`; PowerShell/.NET may serialize the same Windows path with different slash/case forms. V2 keeps strict 8-token argv cardinality, exact switch/order, and exact selector config/envelope file identity after `GetFullPath` canonicalization with Windows case-insensitive path comparison. It rejects relative paths, drive/root escapes, dot segments and parent segments. Existing canonical JSON SHA/byte checks, sidecars, 12 source dependency pins, selector order, forbidden media tokens and 19-process limit remain mandatory.

## Execution sequence

1. Install V2 exact gate replacement; the installer validates the current gate against one of the two known SHA preimages, tests staged V2, and checks C11-C, D4.8 and protected files.
2. Run the existing read-only preparation runner once to refresh the support pin and create a fresh run-specific policy/manifest. Do not approve the preceding manifest.
3. Run the exact approval gate on that fresh pair. It must reach interactive approvals and create only a one-shot record; no process is launched by the gate.
4. Execute one import + 18 sequential probes only after approved hashes, governance token and final consent.

No media, audio, FFmpeg/FFprobe, mux, BatchId, Smoke18 acceptance or production dispatch. C11-C and D4.8 remain immutable.
