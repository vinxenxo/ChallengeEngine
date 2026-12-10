# C11-E Smoke18 status delta V3.1 — 2026-12-08

## Global ledger

- Smoke18 scope: 18 top-level rows (6 Challenge + 6 Visual Loop + 6 Visual Drill).
- `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
- Accepted predecessor evidence remains reused, not repeated: G0/G1/G2, Drill E4C, G3 CLI PREPARE_ONLY, Loop source/mapping/PLAN_ONLY/composition PLAN_ONLY.
- No production renderer, media, dispatch, or release authority.

## Corrective finding: V2 Python package inventory

The operator's 49-test run on the 2026-12-08 V2 package produced 48 PASS, one FAIL and one SKIP. The single failure is `BUNDLE_PHYSICAL_MEMBER_INVENTORY_MISMATCH`. The operator transcript reports a PowerShell 5.1 version-guard failure, then continued by pasting subsequent commands manually; that attempt is not a native-PS5.1 execution certification. The unittest run produced the physical inventory error. V3 therefore forces the explicit native PowerShell 5.1 executable from one `.cmd` entrypoint and uses `ParseFile` before subsequent work. Python imports during unittest can produce `.pyc` files under `scripts/__pycache__` and `tests/__pycache__`; V3/V3.1 uses `-B`/`PYTHONDONTWRITEBYTECODE=1` and narrowly excludes only `.pyc`/`.pyo` inside `__pycache__`. All 114 declared V2 package members matched their declared bytes/SHA. This is a package test-hygiene false block, not project-source drift or WAV corruption.

V3 corrects this in two ways: the one-shot launcher sets `PYTHONDONTWRITEBYTECODE=1` and passes `-B` to every Python invocation; the bundle verifier excludes only `__pycache__`, `.pyc` and `.pyo` runtime cache artefacts and continues to reject all other undeclared files. The final package manifest is regenerated after all payloads and sidecars are fixed.

## Loop and L06

- Source branch remains `LSEQ_DIRECT_CAPTURE` for all six Loop rows. Only `source_frames` is the canonical compositor input. Historical MP4 and composite manifests are reference-only. `QImage_SmoothTransformation` remains; colorimetry `UNDECLARED`; no fallback/hybrid.
- Static layout manifest validates 6/6 rows, 3,990 frames, 133 seconds, canvas 720×1280, C11-C viewport 504×896 at (108,192), top/bottom D bands 720×192, overlap 0, renderer fields 0, text draw 0. This is a static candidate validation, not pixel or font acceptance.
- V2 core audit did not reach active source audit because package integrity failed. Preserve that run; do not retry V2.
- L06 inventory evidence uploaded as `L06WAVPATHINV_20261208T135524Z_DF91CE41.zip`: 57,676 file entries, 5,108 directories, 951 WAVs, 310 broad candidate-name/path matches, no payload reads, zero scan errors; project anchors 2/2 pre/post PASS. Report SHA `77a196bf131cffb2d0d76412b016614489111ecf86263d2b1bd6de910a93a679`; receipt SHA `1cf9381e422fc8ce635e619a448e6e2b3d240c09d3550fcf7977534eb2e0c1bd`.
- The inventory reveals two distinct geometric R02 A/B path pairs in the exact LOOP22 run: `native_audio/geometric/A|B/L22_191801_27ABF3_R02_{A,B}_native_44100.wav` at 4,057,244 bytes each, and `delivery_pcm/geometric/A|B/L22_191801_27ABF3_R02_{A,B}_delivery_48000.wav` at 4,416,078 bytes each. The native-audio pair is the strongest standalone-source candidate by location/type, but neither path nor size proves the source WAV is the exact C11C family-music input for seed 500002. V3 hashes only the two delivery-PCM output paths and reads RIFF metadata headers; it does not decode sample data. Separately, it scans only JSON metadata inside the exact LOOP22 run folder and considers a native/original WAV only when the same JSON ancestry explicitly binds `CIRCUIT_PULSE` and `music_seed=500002`; delivery-PCM outputs are excluded from original-source candidates. Pair identity still does not prove that the delivery PCM equals the original family-music generator input. The original Loop22 run manifest must resolve the input/seed linkage before admission as a source asset. The exact seed/profile-linked source reference must be present in run metadata before it can be hashed as a candidate. If no qualifying JSON reference exists, lineage remains pending; do not infer identity from the R02 filename or from the `delivery_pcm` output.
- Historical A/V/listening closeouts for R1V L01–L05 and LOOP22 L06 are already accepted; do not repeat them. E6 LSEQ final composition/audio sync and per-row review remain separate.

## V3.1 correction and operator result

- Operator run `SMOKE18HARDENINGV3_20261208T155415Z_CBCF3772` passed native Windows PowerShell 5.1 `Parser.ParseFile`, Python 3.13.14, all V3 self-checks and the focused test suite, then stopped at `BASE_HARNESS_MANIFEST_SHA_MISMATCH`.
- Root cause: V3 embedded an invalid 67-character expected SHA-256 literal for the base harness manifest. The correct 64-character SHA is `71b18845426009eaeb07ad2360b1bd4ecedcb68d86fecd76b0d980bcceefbc0e`. V3.1 corrects the literal and adds a regression test that compares it with the packaged baseline manifest bytes and all metadata references.
- Failure receipt: `committed=false`; no ADD_ONLY harness/document installation or source-specific audit began. The exact operator evidence ZIP is retained in the V3.1 package. Do not rerun the V3 package.
- V3.1 package-side verification: all focused tests and five self-checks are recorded in `compliance/TEST_RESULTS_V3.txt`; target execution of the corrected V3.1 package remains pending. Build-container Python is 3.13.5; Windows runner still enforces Python 3.13.14 and native PowerShell 5.1.

## Challenge and Drill

- Challenge CHVIS192 remains PREPARE_ONLY, 18 pending execution requests, no runtime authorization. No Godot is launched until exact executable identity, process arguments, timeout and one-shot authorization are present.
- Drill audio readback and full-frame visual test-only evidence remain accepted and preserved. No regeneration/requalification rerun. D composition/audio synchronization and row QA remain downstream.

## Harness update

V3.1 adds an append-only Smoke18 execution extension under `docs/engineering/de_harness/smoke18_execution_v1/`. It does not rewrite the original 12-file D+E harness or its manifest. One `.cmd` launcher forces native Windows PowerShell 5.1; the PowerShell orchestrator AST-parses itself with `ParseFile`, suppresses Python bytecode, checks process exit codes and stops the entire workflow on the first hard failure. Installation is ADD_ONLY, verifies the original harness manifest and all 12 files, rechecks the two project anchors before/after, rejects differing collisions and records an installation receipt.

`AGENTS.md` and `.continue/rules/CONTINUE.md` are excluded from required continuity and anchor checks.


## Immediate next action

Run only the corrected V3.1 one-shot package from a fresh extraction folder. The runner must first confirm the corrected 64-character baseline harness manifest pin and the 12 declared base-file hashes. Continue only on a terminal success or review the preserved failure receipt; do not patch in place or repeat previously accepted evidence.
