# C11-E Next Window Prompt — Smoke18 completion hardening V3.1 — 2026-12-08

## Authority and invariants

Continue only from the active checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Never extract a ZIP over the checkout; never stage/copy the checkout. Use Windows PowerShell 5.1 native `Parser.ParseFile`, Python 3.13.14, Git checks skipped, operator-managed commits, SHA pins enforced. The only required project anchors are the frozen C11-C manifest `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 policy `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. Do not require `AGENTS.md` or `.continue/rules/CONTINUE.md`.

## Current execution result to preserve

- V2 core audit was blocked by six `.pyc` cache files created by Python imports during unittest. V3.1 fixes the invalid 67-character base-harness SHA literal from V3; it also excludes only files under `__pycache__` ending `.pyc`/`.pyo`; all unexpected non-cache physical files remain a hard integrity failure.
- The first pasted PowerShell version guard failed; do not continue command-by-command after a failed guard. Invoke the `.cmd` entrypoint once; it launches native Windows PowerShell 5.1 itself and stops on first hard failure.
- L06 path inventory `L06WAVPATHINV_20261208T135524Z_DF91CE41` passed with 57,676 files, 5,108 directories, 951 WAVs, 310 broad candidate paths, zero WAV payload reads and two anchors pre/post. Its ZIP is embedded and hash-pinned.
- Two likely LOOP22 R02 geometric delivery-PCM WAV outputs are identified by path/size only (4,416,078 bytes each). V3.1 will hash both and read RIFF header metadata by seeking past sample payload; it does not decode or play audio. Even an identical A/B hash does NOT prove original generator source or seed. Do not admit as family_music input until LOOP22 run-manifest linkage is proven.

## Do not repeat

G0/G1 source decisions, the Loop V3 LSEQ branch choice, source revalidation, mapping preflight, Loop D plans, editorial/music PLAN_ONLY, composition PLAN_ONLY, Drill E4C/readbacks/full-frame test-only, Challenge G2, or CHVIS192 PREPARE_ONLY. Do not launch Godot or any media tool.

## V3.1 corrected one-shot

Do not rerun V3. Download/extract the corrected V3.1 package into a new Downloads folder. Run only `scripts\RUN_SMOKE18_COMPLETION_HARDENING_V3.cmd` once from a shell. It verifies the bundle, disables bytecode caches, runs focused tests/self-checks, rechecks ten historical WAV candidates, checks L06 R02 delivery-PCM A/B path identity/header and the two anchors, then applies the additive Smoke18 harness/documentation supplement and current status/roadmap/master-handover deltas with strict ADD_ONLY semantics. It writes versioned receipts under checkout artifacts and run evidence under Downloads. On any hard failure preserve outputs and stop; no patch-in-place, no rerun of installers or prior gates.

## Next after V3.1 result

1. Review L06 PCM candidate hashes and RIFF header. Retrieve the exact LOOP22 R02 run manifest/receipt or a pinned report linking `delivery_pcm/geometric/{A,B}/...R02...wav` to the input `family_music` path, `CIRCUIT_PULSE` and seed 500002. The delivery PCM is output evidence, not automatically the original source WAV.
2. Reconcile all 18 row-reuse predicates and confirm per-row receipts, nested media SHA, source pre/post pins and exact profile/timebase.
3. Loop: preserve existing LSEQ direct capture, QImage `SmoothTransformation`, 3,990 source frames and approved 720×1280/504×896 layout geometry; implement/admit the D-only editorial consumer only after ownership and collision rules are proven. Current ownership HOLD and renderer fields zero.
4. Challenge: keep CHVIS192 in PREPARE_ONLY until exact process manifest and separate scoped authorization exist.
5. Drill: reuse accepted E4C/readback evidence; do not regenerate or replay prior reviews. Remaining final E6 composition/sync/QA is separate.
6. Freeze candidate 6/6/6 matrix only when identities and re-use evidence are reconciled. G4 successor policy/manifest/allowlist and G5 visual-first/A-V test-only runtime require separate exact one-shot approval. Do not treat general continuation approval as runtime authorization.

## Global state

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. No renderer, Godot, QImage, FFmpeg, FFprobe, audio decode/playback/generation, AAC extraction, mux, media or dispatch is authorized by this package.


## V3 failed preflight evidence

Run `SMOKE18HARDENINGV3_20261208T155415Z_CBCF3772` completed native Windows PowerShell 5.1 `Parser.ParseFile`, Python 3.13.14 and the focused tests, then stopped at `BASE_HARNESS_MANIFEST_SHA_MISMATCH`. V3 contained a 67-character expected digest. Correct baseline SHA-256: `71b18845426009eaeb07ad2360b1bd4ecedcb68d86fecd76b0d980bcceefbc0e`. Receipt `committed=false`; no installer transaction or source audit started. V3.1 adds a regression test to prevent recurrence.
