# C11-E Current Authority V246 — 2026-12-01

## 1. Sole implementation authority and hard constraints

The only implementation checkout is:

`C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

All code/document installation is direct ADD_ONLY into that checkout. Do not copy, clone, mirror, stage, or recursively duplicate the checkout. Never use `robocopy` for this workflow. ZIPs are packages/evidence only; do not extract a project snapshot over the checkout. No Git/HEAD/status/branch checks: `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`.

PowerShell 5.1 AST is mandatory for installers. User runtime baseline is Python 3.13.14 / PySide6 6.11.2. The CLI remains the primary execution path; GUI work is deferred.

## 2. Immutable anchors

- C11-C freeze manifest: 796,318 bytes; SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 V2 policy: 12,996 bytes; SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`.
- `AGENTS.md`: 4,181 bytes; SHA-256 `3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5`.
- `.continue/rules/CONTINUE.md`: 2,176 bytes; SHA-256 `09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728`.
- E4C visual consumer: 79,200 bytes; SHA-256 `d5cd8e24c0cfdd83ec035b006c76468ed637d6babf5f0a9fcca8a93817ba1aa8`.
- E4C execution module: 53,851 bytes; SHA-256 `b7cbf7bd97f76f4c2e339840fc694d3f5b0e50186ba2456e45ff00e585751abe`.
- E4C historical requalifier V2: 39,252 bytes; SHA-256 `91399fc9341d01e10e1bbe7cdcf093e19ad4074afbf9fca2ec47c20492babebb`.
- E6 family fixture: 8,128 bytes; SHA-256 `a63aeb9b97be29c716d6ab8a1f303ef66843a5eb9fb4f972a4ac6cd89f0a78aa`.
- Matrix V4 candidate: 151,984 bytes; SHA-256 `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7`; root identity `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`.
- V3 reconciliation ledger: 191,408 bytes; SHA-256 `ecad8349a82d754e5a7fe47aba19900da8e95c1395f7730e416ab1ad7fc8cdb9`.
- Drill source bindings: 24,209 bytes; SHA-256 `915209820af9acce89afeecb9c17f7625b36c156f966e84dece454a9e25923fe`.

The D-owned adapter verifies 11 source anchors at execution time. The direct installer verifies the nine protected anchors it declares before any write.

## 3. Current Smoke18 governance state

Exactly 18 top-level rows: six Challenge + six Visual Loop + six Visual Drill. A/B/B_REPEAT/C remain nested Challenge probes, not additional rows.

- `E6_ACCEPTED=0/18`.
- Matrix V4: `CANDIDATE_NOT_FROZEN`.
- `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`.
- `release_authority=NONE`.
- No E6 production media, mux, dispatch, or batch ID has been authorized.

D9 configuration and C6 effective-seed readback are auxiliary evidence only and remain outside the Smoke18 critical path. Do not add a D9→C6 integration.

## 4. New operator evidence — Drill E6

The operator installed direct-checkout overlay V1.1.3:

- Archive SHA `d216114578a581eb0a563f00e0ecd0660587d87527978da9ef1aaf0fad33a591`.
- `INSTALLER_ADDED=21`; `INSTALLER_IDEMPOTENT=0`.
- `INSTALLER_TARGET=PRIMARY_CHECKOUT_ONLY`.
- `INSTALLER_FULL_CHECKOUT_COPY=NOT_PERFORMED`; `INSTALLER_STAGED_CHECKOUT=NOT_CREATED`.
- `INSTALLER_APPLY=PASS_ADD_ONLY_DIRECT_ACTIVE_CHECKOUT`.

Drill PLAN_ONLY run `DRILLE6PLAN_20261201T194427Z_6E0D0E1D`:

- Report SHA `07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4`.
- Receipt SHA `6d00285750ed98787a1268899eecb7fe25cab2026801973194e716fcf0a46152`.
- Six derived plans / six rows / 4,380 declared frames.
- 30 source components rehashed pre and post; 11 source anchors.
- PLAN_ONLY; no renderer, Godot, FFmpeg, FFprobe, audio, mux, media, dispatch, or batch ID.

Drill visual fixture readback run `DRILLE6VISUALTEST_20261201T195905Z_AB887645`:

- Report SHA `87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699`.
- Receipt SHA `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a`.
- Six rows; 18 in-memory QImage compositions (PRE_ROLL, mid-GAME, END_CTA sample per row); 30 source components rehashed pre/post; 11 source anchors pre/post.
- FFmpeg was used for frame decoding only; no encoding, FFprobe, Godot, audio read/generation, mux, or media files.

This is sampled fixture consumption, not a 4,380-frame full E6 render and not final A/V output or acceptance.

## 5. Fonts warning disposition

The Qt warning about `PySide6/lib/fonts` refers to that optional Qt package directory, not the project's font assets. The pinned project visual consumer loads and verifies `assets/fonts/Inter-Bold.otf` and `assets/fonts/NotoSansMono-Regular.ttf`, then checks the resolved QFont/QRawFont families and glyph coverage. The successful 18-QImage readback is valid evidence for its tested paths. Do not install DejaVu, copy fonts into PySide6, or change project font configuration unless a new source-level font validation fails.

## 6. Family dispositions and next work

### Challenge — six rows

- CH001/002/005/006/007: `FRESH_REQUIRED` for E6 audiovisual output.
- CH004: `REUSE_CONDITIONAL_ANCHOR_ONLY`; preserve the old 1,801/1,803 history. Human audio listening and E6 fixture consumption are still open.
- G2 no-media nested tests are closed. Do not rerun them. A D-owned six-selector execution/receipt seam is still required; no new media now.

### Visual Loop — six rows

- All six remain `BLOCKED` for final E6. Preserve LSEQ as accepted TEST_ONLY evidence (3,990 source + 3,990 QImage sequence); do not rerun or treat it as final outputs.
- The historical MP4 source branch decision is limited to the first source-binding test, not final E6 reuse/acceptance.
- Resolve operator source-branch selection, source lineage, color range/primaries/transfer/matrix, and resampler qualification before implementing production color conversion or final Loop rendering. Do not silently normalize `yuvj420p`/`pc`, and do not assume a production resampler from LSEQ.

### Visual Drill — six rows

- Reuse only the 30 existing native components (six E4C receipts, six gameplay MP4s, 18 family WAV A/B/C); do not regenerate gameplay or music.
- E6 plans and sampled visual fixture consumption now pass as stated above.
- Next read-only gate: audit the 18 existing WAVs for exact source binding/hash, PCM16 stereo 44.1 kHz, duration, non-silence/peak bounds, A/B exact repeat identity, and C changed-seed/content distinction. The V1.2.0 readback script writes only its JSON report/receipt under the test evidence directory.
- This WAV readback is not audio playback, mix review, mux, full A/V execution, or acceptance. A future E6 family executor and G4/G5 remain separate.

## 7. Direct-checkout overlay policy

Every future overlay must package its README, authority/roadmap/ledger/index, contracts, compliance record, and continuity prompts inside the ZIP, alongside its versioned installer and executable/test payloads. Do not upload project docs as separate Library items.

The V1.2.0 installer is direct-checkout only. It opens the ZIP and validates all entries/hashes without extracting payloads. `Verify` is read-only against the one active checkout and writes only an external receipt. `Apply` writes only declared new ADD_ONLY destinations into that same checkout after a receipt-bound operator approval. No full checkout copy, clone, mirror, stage, `robocopy`, `Copy-Item` of the checkout, or project snapshot extraction is allowed. Do not run Apply until the exact package has passed native PowerShell 5.1 AST and direct Verify and the operator has reviewed the receipt.

## 8. Separate authorities

D4.8 V2 R1V qualification authority is narrowly scoped to its exact named qualification invocations; it does not authorize Smoke18 production. Smoke18 remains under its own future G4 successor policy and independent one-shot G5 authorization. Do not repurpose the R1V policy or unrelated audio approvals for E6.

## 9. Stop conditions

Stop on any changed pin, hash/sidecar mismatch, missing evidence, unexpected destination collision, reparse point, path over 220 characters, PowerShell AST failure, or attempted copy/staging. No code path may bypass these checks. Preserve all closed gates; no repetition without a concrete regression.
