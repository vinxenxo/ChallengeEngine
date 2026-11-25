# L4OK V2 installer failure and V3 correction — 2026-11-24

## Operator result: V2 stopped before writes

The operator run of `L4OK_V2.zip` produced:

- `POWERSHELL_5_1_AST_PARSE=PASS/I`
- `PACKAGE_PAYLOAD=PASS/20`
- `PACKAGE_MEMBERS=PASS/25`
- `PROTECTED_ANCHORS=PASS/C11C_AND_D4_8_UNCHANGED`
- `QIMAGE_MODULE_PIN=PASS`
- PowerShell StrictMode exception: `No se encuentra la propiedad 'source_immutable' en este objeto`.

The exception occurred during the six-selector evidence rehash, before destination preflight and before the first payload copy. V2 therefore installed zero payload files and made no checkout changes; no rollback is needed.

## Exact schema mismatch

The actual V6 `selector_receipt.json` schema stores `source_immutable` at the **receipt root**, not inside `source`:

- Correct: `$selectorReceipt.source_immutable`
- Incorrect V2 lookup: `$selectorReceipt.source.source_immutable`

The `source` object contains `rgb24_sha256`, `png_sha256`, `metadata_sha256` and `bytes`.

A second latent mismatch was corrected at the same time. `qimage_compositions_total` is a cumulative run counter, so the six receipts contain values `1, 2, 3, 4, 5, 6` in selector order. V2 incorrectly expected `1` in every receipt. V3 checks the exact cumulative value for each selector.

## V3 correction and strengthened binding

V3 validates the actual receipt schema/status, top-level immutability flag, exact family/grammar/seeds/duration/FPS/R1P receipt binding, source capture root and source hashes, composite hashes/geometry/color declarations, zero Godot processes, and cumulative QImage counters `1..6`. All checks still occur before destination preflight and any copy.

An independent build-container audit of the archived evidence passed: run receipt/report; all six selector receipts; 18 source metadata/PNG/RGB24 lineage comparisons; 12 composite PNG/RGB24 hashes; PNG dimensions; RGB24 byte counts; and the actual receipt schema/counter locations.

V3 remains ADD_ONLY. It changes no C11-C, D4.8, QImage module, source capture, QImage output, renderer or authorization. It does not run Godot, QImage, FFmpeg, FFprobe, audio, mux, dispatch or Smoke18. Windows PowerShell 5.1 execution remains pending; do not claim installation PASS until the operator output confirms it.
