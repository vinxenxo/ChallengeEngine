# Smoke18 — editor, layout, music preflight and G5 gate — V1 — 18-12-2026

## Goal

Close the next E6 work package without reopening G4: consume approved editorial data and layout, generate/validate the approved Challenge music variants with the pinned D3 V5 engine, then produce a controlled audiovisual G5 test set. CHVIS205 is **prepare-only**. Its preflight is read-only; it does not invoke D3, Qt, Godot, FFmpeg or FFprobe.

## Gate A — static baseline and accepted visual review

Source pins rechecked by the new Python tool:
- C11-C freeze and D4.8 V2 anchors;
- Matrix V5 and root identity;
- D9.10, P08, Output Contract V2 and Policy V6;
- D-only compositor V3 and CHVIS204 runner;
- G4 global receipt, final manifest, P14 receipt and P14 binding;
- all 18 row receipts;
- D3 V5 engine, spec, Challenge 8-bit style profile, E1 music contract and parameter register.

Expected markers:
- `CHVIS205_BASELINE_RECONCILIATION=PASS`
- `G4_RECEIPT=PASS`
- `ROW_RECEIPTS=18/18`
- `HUMAN_REVIEW=OPERATOR_ATTESTED_306_PNG`
- `EDITOR_LAYOUT_BASELINE=PASS`

The tool checks hashes/contract invariants. It does not open, rerender or re-review individual PNGs.

## Gate B — editorial and layout contract

### Challenge
Preserve the frozen Challenge selector set and 18 A/B/C envelope instances; canonical editorial values and hashes are immutable. Verify title/subtitle/CTA field presence, visibility windows, suppress rules, layout bounds, and that data readback does not change game input, gameplay seed, timeline or visual source. Existing Challenge captures remain evidence and are not regenerated.

### Loop
- Six Loop rows, 3.990 total frames.
- LSEQ direct capture is canonical and exclusive.
- 720×1280 9:16 canvas; 504×896 source at (108,192); header and footer bands 720×192.
- Uniform contain scale 0.7, QImage SmoothTransformation; no crop, stretching or frame reordering.
- Title/subtitle top band full sequence; CTA bottom band full sequence.
- Colourimetry and text colour remain undeclared. No inferred transform or palette.

### Drill
- Six Drill rows, 4.380 frames.
- Full native frame preservation; 720×1280 canvas; header/body/footer bands 720×192 / 720×896 / 720×192.
- PRE_ROLL: D title only within reserved mask (184,64,352,102).
- GAME: additive D title/subtitle/CTA; no native header/footer crop or mask.
- END_CTA: full native frame passthrough; DONE: no frame.
- Palette resolved from native frame via approved R6 contract; if palette matching is not unique or overlay obscures C11-C content, fail closed.
- Do not change D9.10 mapping or the protected compositor; any genuine defect gets a new versioned consumer, tests and pins.

**Important distinction:** These are approved contracts and pinned source mappings. G4 confirms composition/capture under its specific visual scope; the new G5 deliverable must separately record actual end-to-end field consumption and layout readback. A static contract alone is not proof of G5 editorial consumption.

## Gate C — Challenge music decision

Current pinned state:
- Engine: D3 V5, `challenge_8bit_v1`, 22.050 Hz stereo PCM16 output.
- Six selectors; source frame rates 60 fps.
- Gameplay seeds and A/B/C music seeds are retained from the current register.
- For each selector: A and B_REPEAT use music seed 840001; C uses 840002; gameplay seed is shared across the triplet.
- CH001 540 frames/9 s; CH002 600/10 s; CH004 900/15 s; CH005 420/7 s; CH006 540/9 s; CH007 600/10 s.
- CH004 disposition is `REUSE_CONDITIONAL_ANCHOR_ONLY`; it is not automatically reusable without exact source/consumer/readback qualification. The other five are marked `FRESH_REQUIRED`.

Unresolved:
1. BPM (global or explicitly per selector).
2. Music duration policy: explicitly match the source duration, specify per-selector seconds, or state another precise rule.
3. Confirm variation index (proposal 0; not silently elevated to authority).
4. Separate D3 TEST_ONLY one-shot approval bound to a final manifest.

The values 104 BPM / 4 seconds shown as CLI defaults are implementation defaults only. An earlier six-selector proposal mentioned a historical 104 BPM pilot, but the current decision register and E1 contract leave tempo/duration unresolved. Do not use the historical pilot, profile name, source duration or CLI defaults as implicit approval.

## Gate D — G5 prepare-only manifest

After operator decisions:
- preserve the source register V1; create a new decision record;
- construct 18 Challenge requests (six selectors × A/B_REPEAT/C_CHANGED_MUSIC_SEED);
- exact same per-selector tempo/duration and all non-seed parameters across A/B/C; only dedicated music seed changes for C;
- prove A/B WAV byte/hash identity and C hash difference; prove dedicated music seed isolation from gameplay/structural RNG;
- record existing Loop and Drill audio source hashes and preserve WAV bytes;
- bind editorial envelope, layout input/output and visual source hashes;
- pin D3, FFmpeg and FFprobe executable version, path, SHA and exact argv where invoked;
- predeclare output allowlist, timeouts, concurrency 1, STOP_FIRST_FAILURE and no same-run retry;
- ensure all output paths are absent and within the project root;
- no production/dispatch/release scope.

## Gate E — separate G5 manifest preflight

The final G5 manifest must be validated by a dedicated read-only preflight tool, separate from both CHVIS205 baseline reconciliation and the G5 runtime runner. It must:
- verify the completed operator decision record and all 18 A/B/C requests;
- re-hash all source inputs, editorial envelopes, layout contracts, native audio and video inputs;
- validate every output path against the exact allowlist and confirm outputs are absent;
- validate executable path/version/SHA, exact argv, timeout, concurrency and STOP_FIRST_FAILURE;
- verify that no G5 runtime marker already exists and that this preflight itself creates no marker, media or project writes;
- return `G5_PREFLIGHT_PASS_AWAITING_OPERATOR_ONE_SHOT` or BLOCKED.

It must not invoke D3, FFmpeg or FFprobe. A passing baseline preflight in CHVIS205 does not replace this later G5 manifest preflight.

## Gate F — G5 approval and execution

A passing G5 manifest preflight is not a launch command. Before G5:
1. Create a final G5 manifest and calculate its SHA-256.
2. Show the exact scope, all planned writes, inputs/outputs and side effects.
3. Obtain explicit operator approval for one one-shot run bound to that exact manifest hash.
4. Execute once under STOP_FIRST_FAILURE.
5. Preserve every log/receipt/hash on failure; never retry the same consumed run.
6. Independently validate WAV properties, mux/stream mapping, sync, video/audio stream identities, output geometry, frame counts, bitrate/codec policy, loudness/clipping and A/B/C reproducibility.
7. Obtain separate human audiovisual review before closing E6.

No G5 launch occurs in CHVIS205. The G5 manifest preflight is a distinct, future read-only gate; G5 execution remains a separately approved one-shot.
