# C11-E Current Authority — V7 — 2026-11-24

## Active checkpoint

E6 Smoke18 is the active delivery phase. L4 six frame-zero QImage compositions are visually accepted 6/6; the L4 closeout installed 22/22 add-only. LSEQV3 installed on the operator Windows host: PowerShell 5.1 AST PASS, 39/39 tests PASS on Python 3.13.14, 16 additions and zero replacements. Godot executable pin was verified: 179,589,128 bytes, SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`.

## Loop full-timebase incidents and current repair

- LSEQ runner V1 stopped before authorization verification/consumption, output-root creation, Godot or QImage: `KeyError:'capture_script_sha256'`. The manifest declares nested `capture_script.path/sha256/bytes`; runner V1 incorrectly accessed flat keys.
- LSEQV4 runner corrects that nested lookup. The user's LSEQV4 installer execution passed AST, package payload 12/12 and package root 2/2, then failed at `QIMAGE:SHA256_MISMATCH` before destination preflight or any checkout write. The package's installer had a one-character typo (`...5558ec...`) instead of canonical `...5550ec...`. Canonical QImage remains 6,483 bytes, SHA `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`.
- Static review of the unpublished repair stage found two further hazards before asking the operator to run it: (a) V4 used `[IO.File]::Replace(...,$null)` rather than a real backup path; (b) the test module's `setUpClass` required the capture GDScript and unarmed authorization-template fixtures, which were not included in the V4 package. These were latent package defects, not additional user-observed failures.
- LSEQV5 corrects the QImage anchor, uses a unique non-null sibling backup in exact replacements, adds hash-verified package-only test fixtures (never installed to checkout), runs only tests 40–42, and performs a disposable six-check atomic-I/O preflight in `%TEMP%` before any checkout write. V5 Windows installation remains pending; build-host tests 40–42 pass. Do not repeat accepted tests 1–39 or L4.

The old authorization `f9758af2554b5d7e2abe805e81004c2c7f5302cf49a44d68cd9180a797071656` is unconsumed: runner V1 stopped before authorization verification/consumption and installer V4 stopped before writes. V5 must verify/archive its exact bytes and sidecar, then invalidate it because policy/manifest hashes have changed. Never reuse it. After V5 PASS, obtain fresh explicit approval for the new exact hashes, then run the six-selector sequence runner once.

## Loop sequence contract

Six existing selectors E6-L-01…06; durations 22, 23, 22, 20, 23, 23 seconds; 3,990 frames total at 30 fps; PTS step 512; time base 1/15360. Expected outputs: 3,990 direct-scene source PNGs and 3,990 QImage-composited PNGs; selector-level receipts; exact L4 frame-zero parity; full PTS and hash lineage. Godot process cap 2; minimum 32 GiB free space. This proof excludes historical MP4 decode, FFmpeg, FFprobe, audio, mux, dispatch, BatchId, Smoke18 execution/acceptance and release. Human review of all six full sequences remains mandatory.

## Roadmap position

E4A Challenge, E4B Loop and E4C Drill are accepted only in their declared family scopes. E5 is `PASS_CLOSED_TEST_ONLY`; it proves semantic/seed-domain/GUI-CLI and visible Qt Producer behavior within PREPARE_ONLY boundaries, not a connected production factory. E1 remains `PREPARE_ONLY`; family adapters remain `NOT_CONNECTED_E1`; D4.8 V2 remains BLOCKED/immutable; renderer and production dispatch/media remain OFF; release authority NONE.

E6 Smoke18 is exactly 18 top-level A/V rows: six Challenge, six Loop, six Drill. The matrix is not frozen and E6 accepted rows remain 0. Challenge: 18 static A/B/C envelopes and 117 vectors exist, but runtime/editorial readback is outstanding; five fresh A/V groups remain; CH004 is conditional; CH003 is excluded for seed collision with CH004; CH008/009 remain held by the 11-second declaration versus 12-second phase-sum conflict. Loop: six frame-zero compositions accepted, six full-timebase sequences not yet captured, no Loop A/V row accepted. Drill: six historical closeouts are reuse candidates only; six runtime/editorial readbacks and row receipts remain.

After family row evidence: freeze the exact 18-row matrix; prepare a distinct Smoke18-only D4.8 successor and exact execution allowlist; secure separate TEST_ONLY approvals; perform authorized visual plus family-native music/audio, mux, FFprobe QA and human visual/editorial/listening review. Do not modify D4.8 V2.

E7 Matrix101 follows E6: 54 Challenge + 27 Loop + 20 Drill. CH008/009 remain held until duration reconciliation; 99 are provisional, not accepted. E8 completes full historical C-to-E regression, independent acceptance, immutable freeze and separately governed production transition.

## C11-C to D+E factory cutover blockers

C11-C remains the only production authority. Cutover requires all of the following, not merely Smoke18: (1) E1 shared GUI/CLI production service moves beyond PREPARE_ONLY; (2) the single service connects the three family-specific adapters without a parallel Producer/binder; (3) D owns verified family visual/presentation/editorial composition while each family retains its grammar, binder, timeline and correct native music route; (4) gameplay/music seed domains remain isolated and deterministic; (5) production A/V generation, authorized mux, FFprobe/audio QA, receipts, failure recovery and operational dispatch are proven; (6) E6 Smoke18, E7 Matrix101, E8 historical regression and independent acceptance close; (7) separate governance authorizes the production cutover and immutable D+E baseline. Until then C11-C 2.19.12 remains the factory.

## Protected invariants

C11-C frozen manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` (796,318 bytes) unchanged. D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` (12,996 bytes) remains immutable/BLOCKED. No protected C11-C generator/mechanics/core-audio/manifest changes; no sixth module, parallel Producer, binder or family adapter. Active checkout only; evidence ZIPs never extracted over it. `GIT_CHECKS=SKIPPED`; `COMMITS=OPERATOR_MANAGED`; `SOURCE_FILE_PINS=ENFORCED`. Windows PowerShell 5.1; Python 3.13.14; PySide6 6.11.2.
