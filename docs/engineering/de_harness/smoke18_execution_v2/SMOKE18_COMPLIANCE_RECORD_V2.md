# D+E Harness compliance record — Smoke18 visual/editorial/music/layout V4

**Iteration ID:** `C11E-SMOKE18-VISUAL-EDITORIAL-MUSIC-LAYOUT-V4-20261208`  
**Task type:** `AUDIT_AND_DOCUMENTATION_ADD_ONLY; SOURCE_READ_ONLY`  
**Checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`  
**Baseline:** snapshot ZIP SHA-256 `f57a254965fcff649ed9362b60142f1d3f23641ca597fd28f91b915beda90b6f` (72,051,380 bytes).  
**Supplemental source archive:** `geometric.zip`, SHA-256 `bf445b3cf0fb50c5dd424b70fe968ab72844d4c8ac4fcdd00f6a1e132cdad694` (70,156,610 bytes).

## Evidence available before V4 execution

- Latest checkout snapshot CRC, ZIP reopen, entry rehash and sidecar: PASS; 29,905 included payloads, 44,456 source files scanned; representative media mode; full media inventory 8,679 entries.
- `geometric.zip`: 104 payload files, 107 ZIP members, CRC PASS, 96 metadata files byte-identical to the new snapshot; eight MP4 payloads are omitted from the representative snapshot by design.
- Previous operator run `SMOKE18HARDENINGV3_1_20261208T160646Z_5AA630E5`: native PowerShell 5.1 `Parser.ParseFile=PASS`, Python 3.13.14, V3.1 harness supplement installed ADD_ONLY (10 files), protected anchors 2/2 pre/post PASS; R1V asset audit 10/10 WAVs and 5/5 A/B pairs.
- Previous L06 metadata scanner was bounded such that the 992,067-byte AV report was not read; it therefore returned no explicit source-WAV candidates. V4 includes a larger, pinned report in its static lineage evidence and resolves the exact A/B source paths.

## V4 static lineage reconciliation

The exact `L22_191801_27ABF3` run manifest, AV report and process receipt cross-link by run ID and SHA-256. The R02 A/B jobs both carry family `c11c_geometric_waves_v1`, grammar `interference_plane`, gameplay seed 100002, `CIRCUIT_PULSE`, music seed 500002, and the exact `C11CSafeAmbient.py` native WAV output path. Their authoring and manifest JSON files in `geometric.zip` corroborate the family, grammar, seed, `FAMILY_MUSIC_V4` mode, 44.1-kHz stereo format and profile binding. The snapshot inventory independently records the two native WAV files at 4,057,244 bytes each and SHA-256 `8f3c5276ad21cc6fb28f75cdab14fbc2877262b841348496a792eb900df6f874`.

The V4 operator runner rehashes the two actual native WAV files in the active checkout. It does not decode or play samples. The static package result is `PASS_METADATA_LINEAGE`; the active payload result remains pending until this one-shot executes.

## V4 static visual/editorial/layout preparation

- Six LSEQ source manifests: 3,990 source frames in total, 133 seconds at 30 fps; all six remain `LSEQ_DIRECT_CAPTURE`.
- Geometry candidate: canvas 720×1280; native viewport 504×896 at (108,192); top/bottom D-only bands 720×192; no overlap, crop, nonuniform stretch or C11-C native visual mutation.
- Exact Inter Bold and Noto Sans Mono font assets are pinned to the snapshot. Pillow 12.3.0/FreeType RAQM advance-width and glyph coverage evidence passes for the three test strings: title 168.96875 px, subtitle 235.67188 px, CTA 115 px, each within a 648-px candidate box. No pixel image or render was created.
- These are static font advances, not Godot font shaping, final raster bounds, visual readability or human acceptance.
- All six rows retain `field_ownership=HOLD_UNCHANGED`, visibility `NOT_APPROVED_NOT_BOUND`, renderer fields 0, text draw false.

## V4 installation and live audit results

To be populated by the one-shot operator run using `RUN_SUMMARY_V1.json`, `INSTALL_RECEIPT_V1.json`, `L06_NATIVE_WAV_LINEAGE/REPORT_V1.json` and `LOOP_VISUAL_STATIC_SOURCE_AUDIT/REPORT_V1.json`. The package does not claim Windows target execution before those receipts exist.

## Non-actions / authority

No source code edits, C11-C generator/audio-core/timeline/RNG/seed changes, Godot, renderer, QImage, pixel composition, PNG decode, FFmpeg/FFprobe, audio decode/playback/generation, AAC extraction, resampling, mux, media creation, dispatch or release authority. Global state remains `E6_ACCEPTED=0/18`, Matrix V4 candidate/not frozen, `G3b=NOT_COMPLETE`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, `release_authority=NONE`.
