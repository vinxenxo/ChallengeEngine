# C11-D to C11-E Full-Family Roadmap V164 — 12 December 2026

**Supersedes:** V163 only for the Smoke18 Drill acquisition method correction and latest live evidence. Retain all other historical decisions and accepted evidence from V161–V163.

## Product objective

Replace the production C11-C video branch with the D+E factory only after E6 Smoke18, E7 Matrix101, E8 complete historical C→D+E regression, independent acceptance/freeze and separately authorized cutover. C11-C stays immutable and remains production authority until cutover.

## Architecture invariants

- CLI-first. One shared production service/business logic. Existing Producer GUI is a thin QProcess dispatcher during development; CLI/GUI semantic parity must be proven.
- No parallel Producer, binder, renderer or business service. No changes to C11-C mechanics, generators, RNG, timelines, seeds, core audio, E1/shared service or binders.
- Active Windows checkout sole source authority. Never extract ZIPs over checkout; no full checkout copy/clone, Git checks or dependency changes. Operator manages commits.

## Accepted evidence — preserve, never repeat

- G0 PASS; G1 LSEQ terminal six-selector sequence (3,990 source + 3,990 composite manifest records and six frame-zero visual reviews); G2 Challenge 18/18 nested no-media tests; G3 CLI PREPARE_ONLY receipt.
- Drill predecessor `DRILLE6FULLFRAME_20261201T213314Z_349D64B4`: 4,380/4,380 in-memory QImage compositions, PRE/GAME/END 540/3300/540, six FFmpeg decode-only invocations; report `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`, receipt `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`. It proves the established decode/composition seam but is not current Matrix V5 E6 fixture acceptance.
- 12-Dec active Drill MP4 source identity preflight 6/6 PASS. Existing 18 WAV sources and native family music are reuse-only.
- Matrix V5 SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`, root `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`; operator freeze and active combined 9/9 preflight PASS. D9.10 22/22 and five source pins; D9.11 33/33; Challenge 114/114. Do not repeat absent source drift.
- P10 V1 `c7e1644068d916a2bbf97ea6885eea50814abe9ff4b66fb834961887c9f869de` and P11 V5 `28198f9b25bed1c0f092dced8c8c44054a6dcdf0062986fb8ce4096c9127be57` approved by exact hash; preserve unchanged.

## E6 Smoke18: exactly 18 top-level rows

| Family | Work |
|---|---|
| Challenge | 6 rows; 18 sequential A/B_REPEAT/C_CHANGED_MUSIC_SEED Godot visual invocations; 117 sample pairs; 234 PNG captures; six row receipts. Existing G2 is not repeated. The 18 individual runtime authorization records remain pending. |
| Loop | 6 rows; 3,990 LSEQ `source_frames`; D-only QImage composition; 18 review PNGs and six receipts. `QImage_SmoothTransformation`; 720×1280 canvas; 504×896 viewport at (108,192); top/bottom bands 192px. Historical MP4/composited_frames are reference-only. Loop text color/style remains undeclared; no text pixels until its Loop-specific hash-pinned authority is approved. |
| Drill | 6 rows; 4,380 native MP4 frames; existing FFmpeg decode-only RGB24 stdout/pipe path to in-memory PySide6/QImage; six row receipts and 54 review PNGs. Reuse MP4/WAV; no gameplay capture or music generation. PRE_ROLL reserved title mask; GAME additive full native frame; END_CTA native passthrough. |

Total G4 plan: 306 review PNGs, 18 row receipts and one global receipt. Hash every composed frame in memory as 720×1280 `QImage::Format_RGBA8888`; hash tightly packed row-major RGBA bytes excluding stride padding. No full-sequence PNG persistence.

## Drill route correction — V6/V2 required

The operator rejected the newly introduced Foundation/Media Foundation route and explicitly restored the historical Godot/FFmpeg testing workflow. Do not continue Phase B V1–V5 or create additional Foundation helpers. Preserve their failure evidence as an engineering incident only.

Policy V5 and Output Contract V1 explicitly disallow FFmpeg; both are already exact-hash-approved and must remain unchanged. Draft Policy V6 and Output Contract V2 therefore amend only Drill G4 input acquisition to permit the established FFmpeg CLI video-only decode-to-RGB24 stdout/pipe path. Exact FFmpeg executable/version/SHA/argv must be recovered from the accepted runner and pinned in the final G4 manifest. FFprobe, encoding, AAC, audio decode/playback/generation, mux, dispatch and G5 remain outside G4. V6/V2 require new exact-hash approval.

## Shared editorial/layout/composition rules

- Use existing R6 fonts/palette and approved row-specific D-only mapping. Empty/UNKNOWN values suppressed visually but preserved in canonical provenance; `language` metadata-only; no truncation/ellipsis.
- Drill PRE_ROLL: D family title replaces only the reserved native title mask, preserving countdown, native body and footer. GAME: additive D title/subtitle/CTA over full native frame, preserving native body. END_CTA: full native passthrough, D disabled.
- Loop: full source contained uniformly in 504×896 viewport, no crop/stretch/time remap; visible text must wait for a Loop-specific authoritative style/color source. Do not borrow Drill R6 role colors.
- One D-only QImage consumer shared by CLI and existing GUI service seam. Do not mutate E4C consumer; use an E6-owned adapter around its pinned `compose_frame()` API.

## Ordered work to close E6

1. Recover and pin the exact established FFmpeg decode-only runner/executable/argv; reuse the accepted 4,380-frame predecessor evidence and 6/6 MP4 hash preflight; no Media Foundation.
2. Complete E6 Drill six-row adapter/derived-plan bridge and QImage frame-stream assertions with focused tests (690/810 dynamic counts, phase boundaries, native body identity, no source mutation). Then run the current Matrix V5 fixture visual composition under final G4 authorization.
3. In parallel, build the Loop full-duration QImage seam and resolve/pin Loop text color/style authority; no draw while unresolved.
4. In parallel, close Challenge individual invocation authorization/linkage and final windowed Godot capture manifest; no G2 rerun.
5. Complete one D-only QImage consumer and negative controls for both Loop/Drill.
6. Reconcile all 18 row sources, freshness/reuse, seed domains, timing, style, source preservation, output cardinality and review receipts; close G3b.
7. Obtain exact-hash approval of Policy V6 and Output Contract V2; prepare final G4 manifest with exact binary paths/hashes/argv, process bounds, outputs and receipts; obtain separate G4 one-shot approval.
8. Execute G4 visual once; adjudicate all 18 rows individually and review 306 samples.
9. G5 separate: reuse existing family-native WAVs, execute authorized audio binding/mux/FFprobe/sync QA and human A/V review. No audio regeneration for Loop/Drill.
10. Accept E6 only at 18/18.

## Downstream roadmap

- **E7 Matrix101:** 54 Challenge + 27 Loop + 20 Drill. CH_008/009 remain held pending reconciliation of the declared 11s versus 12s summed phases; 99 is provisional executable.
- **E8:** full historical C11-C→D+E visual/audio/layout/editorial/GUI/CLI regression, independent acceptance/freeze and separately approved production cutover.

## Governance

`E6_ACCEPTED=0/18`; `G3b=NOT_COMPLETE`; `G4=BLOCKED_PENDING_V6_V2_APPROVAL_COMPOSITOR_AND_FINAL_MANIFEST`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
