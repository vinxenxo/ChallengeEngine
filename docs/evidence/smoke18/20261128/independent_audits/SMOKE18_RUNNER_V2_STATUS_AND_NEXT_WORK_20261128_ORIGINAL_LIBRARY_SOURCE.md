# C11-E Smoke18 — Reconciliation and PLAN_ONLY Runner V2

**Date:** 2026-11-28  
**Working basis:** user-supplied `ChallengeEngineV01_STATELESS.zip`  
**Snapshot SHA-256:** `0e8e6f76499031912b2b85c3b74dacf98ee649d2310530015811a014bf6e6675`  
**Disposition:** `PASS_READ_ONLY_EVIDENCE_RECONCILED_PLAN_ONLY_GOVERNANCE_HELD`

## Executive result

The existing terminal evidence for Challenge, Loop, Drill, G0 and G3 has been reconciled against the user-supplied checkout export. A new read-only PLAN_ONLY coordinator passed **268/268 checks in two separate CLI processes**. Its 9-test contract suite passed **9/9 in two independent test processes**.

This is not an E6 production pass. The runner is deliberately limited to evidence verification and planning. It invokes no external process and generates no media. It leaves the matrix unfrozen, E6 acceptance at 0/18, G4 blocked and G5 unauthorized.

## Reconciled terminal evidence

| Family / gate | Terminal run | Evidence reconciled | Current meaning |
|---|---|---|---|
| G0 | `G0A3_20261127T164951Z_CE264929` | Receipt SHA `a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4` | 94/94 checks; closed; do not repeat |
| Challenge G2 | `E6CHALLENGERB_20261126T162227Z_8A803EE5` | Receipt SHA `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94`; report SHA `010304359ad609f73142c773c9cc8e9bf3e6ec6f820e723dec1947e5a9916bd5` | 18/18 nested probes, 19 Godot processes including editor import, 38 logs rehashed; PASS_TEST_ONLY, no media; do not repeat |
| Loop LSEQ | `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` | Receipt SHA `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`; report SHA `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6` | Six selectors; 3,990 source + 3,990 QImage manifest records; 12 JSONL manifests verified; do not repeat |
| Loop frame-zero visual evidence | `QIMGRECOVV6_20261124T182653Z_60D13154` | Operator record scope is exactly six frame-zero QImage composites; 18 raw RGB24 source/copy/composite payloads rehashed | 6/6 frame-zero QImage visual acceptances; not full-sequence visual acceptance |
| Drill readback | `E6CDREADBACK_20261125T191800Z_FCEBD2BB` | Receipt SHA `04ea287ac6043a12de7aa2e0b7d0dee5847ed0dd69e3ebd534fe15b289f52867`; report SHA checked by runner | Six E4C receipts, 91 source pins, 1,680 historical checks; E4C evidence, not E6 final delivery |
| G3 CLI | `G3CLI_20261127T205708Z_1D456212` | Receipt SHA `f34b9b7fbd9fc822e686e82f0567b4a2d0e30bd1dd3ad76a8a1b55e08b488e9e` | Three-family CLI preparation readback; 11 source pins before/after equal; no production roots/media |

## Matrix candidate V4

- 18 top-level rows: six Challenge, six Loop, six Drill.
- All 18 row identity hashes were recalculated and preserved.
- D4.8 pin corrected to the exact 64-character immutable SHA-256: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`.
- Matrix identity SHA-256: `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`.
- Matrix file SHA-256: `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1c582d549b7`.
- Candidate is rebound to the supplied ZIP SHA above. Equivalence to the previous snapshot (`dd050012...`) is explicitly **NOT CLAIMED**. This prevents silently treating two archives as byte-equivalent.
- It remains an unfrozen candidate. Operator freeze/acceptance is not encoded.

## Runner V2 checks

The runner is `tools/c11d/d9/c11e_e6_smoke18_plan_runner_v2.py`.

It performs:

1. Matrix schema, cardinality, all 18 row hashes and root identity.
2. Immutable C11-C/D4.8 anchors and current supplied snapshot binding.
3. 22 source-code/profile pins and five terminal receipts.
4. G3 linkage files plus the actual 11-pin before/after index (the G3 summary receipt itself only stores three grouped pin records).
5. Challenge G2 terminal receipt/report, 18 nested rows, A/B/C distribution, 19 process records and 38 stdout/stderr logs.
6. Loop six-selector result, 12 JSONL manifests, 3,990+3,990 frame records, timing/index continuity, frame-zero acceptance record and 18 RGB24 payload hashes.
7. Drill six E4C receipt hashes, source-pin pre/pre-renderer/post equality, 91 unique pins and 1,680 historical checks.
8. Governance boundary and missing family work.

The original Nov-19 Challenge static auditor is left unchanged. It pins the older D consumer SHA `eba81fff...`; the current source pin is `c0fb83b...`. The new runner documents this historical auditor mismatch and validates terminal G2 directly from its own receipt, report and logs. It does not rewrite the old audit or historical evidence.

## Independent execution results

### PLAN_ONLY CLI — two independent processes

| Run | Checks | Receipt SHA-256 |
|---|---:|---|
| `E6SMK18PLANV2_20261128T091114Z_AF988A87` | 268/268 | `bace4d46c4a76bb80eb8451533a058420aa8c03a9de39ff93852709f24809c89` |
| `E6SMK18PLANV2_20261128T091115Z_A66AB383` | 268/268 | `533db1cb3f95f1d670ab83cee3ccb3803e1744422663796216d039906770895c` |

Both receipts include sidecars matching their SHA-256. Both report:

- Source pins: 22/22
- Historical terminal receipts: 5/5
- Challenge G2 nested probes: 18/18
- Loop source/composite sequence manifest records: 3,990 + 3,990
- Loop frame-zero RGB24 payloads: 18/18
- Drill E4C receipts: 6/6
- Drill source pins: 91/91
- Drill historical nested checks: 1,680/1,680
- Limitations: 6 (listed below)
- External processes: 0; media: 0; dispatch: false

### Contract tests — two independent processes

The new test file `tests/c11d/d9/test_c11e_e6_smoke18_plan_runner_v2.py` passed **9/9** in each process. The suite validates SHA parsing, path traversal protection, matrix integrity, snapshot provenance, historical evidence links, terminal Challenge/Loop/Drill verification, PLAN_ONLY boundary and output receipt sidecars.

Environment: Python 3.13.5 on Linux. No Windows PowerShell AST, Godot, FFmpeg or FFprobe verification was performed in this environment.

## Explicit limitations — six

1. The legacy Challenge static auditor still has a Nov-19 consumer pin. It is historical and has not been rewritten; terminal G2 has a dedicated verifier.
2. The QImage report does not have a separate sidecar in the supplied export; the report itself is rehashed against the operator acceptance record.
3. The 3,990 source and 3,990 composite PNG byte streams are absent from this checkout export. Their 12 manifests and recorded hashes are checked. The six frame-zero composites have explicit visual acceptance and 18 raw RGB24 payloads rehashed.
4. Loop colorimetry remains open: source closure is 116 PASS / 2 PENDING; color space, primaries and transfer are not declared. No yuvj420p/pc to yuv420p/tv normalization is authorized.
5. Drill MP4/WAV binary media are absent from this export. Six receipt JSON files and 91 source pins are verified; binary component reuse still requires live-path rehash.
6. Drill historical E4C final MP4s use different copy from the E6 fixture. They cannot be treated as final E6 outputs. Implement the E6 editorial consumer/recomposition; do not rerender gameplay or regenerate music without an explicit need/gate.

## Current executor contract inspection

A second code-level review has been recorded in `SMOKE18_FAMILY_EXECUTOR_GAP_MATRIX_20261128.md`. It pins the current source hashes, CLI flags and actual selector scope for Challenge, Loop and Drill. The key distinction is concrete: Challenge's available audiovisual review runner and envelope are both CH004-only; the audio pilot is CH001/R4-only; Loop's L4 entrypoint composes one frame per selector and its Option C compositor is a pure one-frame function; Drill's E4C entrypoint consumes one canonical request and emits E4C qualification, not E6 editorial delivery. The gap matrix records exact source SHA-256 values and does not treat the current entrypoints as a generic 18-row producer.

## Next implementation work toward the actual Smoke18 production runner

1. **Challenge:** implement a family-owned six-selector A/V batch seam consuming the six canonical Challenge definitions, D live editorial consumer, D3 V5 per-duration audio, seed relationship A/B/C, renderer, encode/mux and per-row FFprobe/receipt/review.
2. **Loop:** close the 2 colorimetry/resampler blockers and qualify delivery profile/color metadata; connect LSEQ/QImage source material to Option C composition and final encode/mux/FFprobe/review without recapturing 3,990 frames.
3. **Drill:** implement E6 fixture readback and six-row D recomposition/final encode/mux/review; reuse prior gameplay/music only after binary rehash of actual live files.
4. **Common coordinator:** bind immutable live tool paths/version/hash, argv allowlists, input/output roots, counts, concurrency, timeout/stop-on-first-failure, idempotency, receipt and review structure. Only once these values are exact may G4 policy and execution manifest be finalized and submitted separately for operator approval.
5. After G4 approval, reserve and authorize a distinct one-shot G5 run. This PLAN_ONLY run is not that authorization.

## Governance boundary

`matrix_frozen=false`; `e6_accepted=0`; `release_authority=NONE`; renderer/audio/mux/dispatch remain off; G4 is blocked; G5 is not authorized. The PLAN_ONLY runner cannot run production mode: its only accepted CLI mode is `PLAN_ONLY`.
