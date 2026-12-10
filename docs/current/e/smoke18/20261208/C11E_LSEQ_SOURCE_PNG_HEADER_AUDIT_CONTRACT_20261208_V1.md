# LSEQ source PNG header audit contract V1

## Scope

Read the six canonical source-frame manifests from run `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` and inspect the referenced 3,990 source PNGs in the active checkout.

| Row | Frames | Duration | Manifest SHA-256 |
|---|---:|---:|---|
| E6-L-01 | 660 | 22 s | `d297a88ef6c597d0a9e669f45758749706843925c7666c7398354445a27bb1de` |
| E6-L-02 | 690 | 23 s | `975e937d9c7d0135dc57c128a185b4ff71b1746d21cae1e2b1db179c4afbc29f` |
| E6-L-03 | 660 | 22 s | `f3df2393debd56db156770f25ffaa98c6f0556d65d98d2c176f7b6a897ca39eb` |
| E6-L-04 | 600 | 20 s | `61f29ac1dc4ad6ee21ca9b4cf49a16f5fcf6830d9ae229243f71ac6e3a0ab43b` |
| E6-L-05 | 690 | 23 s | `562c30d1ad543915b2dbafe44e729ddfbc7dce84940f039922278ae186041541` |
| E6-L-06 | 690 | 23 s | `2de87a4409800c13b4c9015422c325fb1636eb36c780b2e58136e595ffbb628f` |

## Checks per frame

- Exact sequential `frame_index`, `pts=index*512`, `duration_ticks=512`, `time_base=1/15360`.
- Expected relative path `source_frames/frame_XXXXXXXX.png`, contained inside the row source folder, with reparse points/junctions rejected.
- PNG signature; first chunk is 13-byte IHDR; 720×1280; 8-bit RGB or RGBA; valid IHDR CRC; IDAT present; valid terminal IEND and no trailing bytes.
- Record file size and header facts for all 3,990 files.

## Explicit non-checks

The audit seeks over IDAT data. It does not decode pixels, read compressed pixel payloads, compute full PNG SHA-256, or recompute `source_rgb24_sha256`. The per-frame RGB24 hashes remain manifest-originated values, not independently revalidated in V5. No `QImage`, `Image`, Godot, renderer, text draw, frame composition or media output is used.

**PASS criterion:** all six manifest hashes and cardinalities match, all 3,990 expected paths exist inside their row roots, and all 3,990 PNG headers satisfy the rules above. Otherwise the audit is blocked and preserves a failure report.
