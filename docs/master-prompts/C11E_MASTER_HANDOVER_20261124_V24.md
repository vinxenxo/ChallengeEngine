# C11-E Master Handover — V24 — 2026-11-24

## Active phase and goal

Active phase: E6 Smoke18. Immediate engineering task is the LSEQV5 controlled repair/install, then exact-hash reapproval and six Loop full-timebase PNG sequences. Next complete Challenge and Drill row evidence, freeze the 18-row matrix, and execute A/V only under a separate Smoke18 TEST_ONLY authorization. Product goal: replace C11-C as video factory with D+E only after E6/E7/E8 and explicit cutover; that goal is not yet achieved.

## Accepted evidence — do not repeat

- L4 frame-zero QImage visual review accepted six compositions 6/6; L4 closeout installer PASS 22/22 add-only.
- LSEQV3 Windows PowerShell 5.1 AST PASS, 39/39 Python 3.13.14 tests PASS, 16 added, zero replaced.
- Godot executable verified 179,589,128 bytes; SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`.
- Old LSEQ one-shot auth SHA `f9758af2554b5d7e2abe805e81004c2c7f5302cf49a44d68cd9180a797071656` created, but not consumed. V5 archives and invalidates it; do not reuse.

## Current LSEQ incident sequence

1. Runner V1 failed before auth verification/consumption, run-root creation and Godot/QImage: `KeyError:'capture_script_sha256'`. Manifest uses nested `capture_script.sha256/bytes`; V4 runner corrected it; test 40 covers the resolver.
2. LSEQV4 installer failed before destination preflight or writes with `QIMAGE:SHA256_MISMATCH`. The installer itself had the wrong hash character `...5558ec...` instead of canonical `...5550ec...`; canonical QImage is 6,483 bytes / SHA `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`.
3. Static pre-release review found two further latent V4 package defects: null `File.Replace` backup and omission of two test fixtures read by test class setup. These were not reached in the user's V4 run.
4. LSEQV5 fixes all known defects: canonical installer QImage pin; non-null unique sibling swap backup and verification; two package-only test fixtures not copied into checkout; tests 40–42; six-check disposable atomic I/O probe before checkout writes. Build host tests 40–42 PASS. Windows installation remains pending operator execution.

V5 contains four exact replacements, eight new docs/prompts, six preimages/auth objects archived, and a unique repair receipt. It verifies the unconsumed old authorization and removes it only after its exact bytes/sidecar are archived. Fresh exact-hash approval is required after V5.

## Loop target once repair is installed and authorized

Six selectors E6-L-01…06; durations 22/23/22/20/23/23s; 3,990 total frames at 30fps; timebase 1/15360; PTS step 512. Outputs: 3,990 original direct-scene PNGs plus 3,990 QImage composites, six selector receipts. Maximum two Godot processes; 32 GiB storage preflight. Excludes MP4 decode, FFmpeg, FFprobe, audio, mux, dispatch, BatchId and Smoke18 acceptance. Human review of all six full sequences mandatory.

## Smoke18 row status

- Challenge: 18 static A/B/C envelopes and 117 vectors exist; runtime/editorial readback absent; five fresh A/V groups remain; CH004 conditional; CH003 excluded due seed collision; CH008/009 held by 11s declared vs 12s phase sum.
- Loop: L4 visuals accepted 6/6 at frame zero; full-timebase sequences not yet captured; no Loop Smoke18 A/V accepted.
- Drill: six historic closeouts are reuse candidates only; six runtime/editorial readbacks and row receipts remain.
- Matrix: not frozen; `E6_ACCEPTED=0`.

## Roadmap and production replacement

E4A/E4B/E4C accepted within declared scopes. E5 `PASS_CLOSED_TEST_ONLY` but E1 remains PREPARE_ONLY and family adapters remain `NOT_CONNECTED_E1`. D4.8 V2 remains BLOCKED; renderer/dispatch/media OFF; D10 blocked; release authority NONE.

E6 needs all 18 row predicates, exact source/output hashes, native family profiles/timebases/seeds/music, D editorial/layout, A/V QA, FFprobe/audio QA and human visual/listening review under separate TEST_ONLY governance. E7 Matrix101 is 54+27+20=101; CH008/009 remain held, 99 provisional. E8 requires full historical C-to-E regressions and independent acceptance. Only then, with an explicit governance decision, can D+E become immutable production authority and replace C11-C.

Cutover additionally needs one E1 shared GUI/CLI service connected to exactly the existing three family adapters; D visual/editorial composition at established seams; correct Challenge/Loop/Drill family music; deterministic separate gameplay/music seed domains; full production A/V, authorized mux/FFprobe, receipts, failure recovery, operational dispatch, release gates and independent acceptance. No parallel Producer/binder/family adapter; no changes to frozen C11-C mechanics or core audio.

## Invariants and working rules

C11-C frozen manifest `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` unchanged. D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` immutable/BLOCKED. Active checkout is sole authority; evidence ZIPs are references. `GIT_CHECKS=SKIPPED`; `COMMITS=OPERATOR_MANAGED`; `SOURCE_FILE_PINS=ENFORCED`. Review logs/evidence until phase closure; do not repeat accepted tests; consult current/history docs and roadmap before decisions; every overlay carries installer, authority, incident register, roadmap and all continuity prompts.
