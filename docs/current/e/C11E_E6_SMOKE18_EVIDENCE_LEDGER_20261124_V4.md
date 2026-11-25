# C11-E E6 Smoke18 Evidence Ledger V4 — 2026-11-24

| Evidence group | Current disposition | Exact meaning / remaining work |
|---|---|---|
| Challenge static consumer | `PASS_STATIC` | 18 envelopes / 117 vectors; runtime readback still separate; five new A/V rows remain |
| CH004 reuse | `ELIGIBLE_CANDIDATE_NOT_ACCEPTED` | Source adjudication, semantic 7/7 and reuse requalification do not replace complete row predicates or separate human acceptance |
| Loop L4 frame-zero | `PASS_FRAME_ZERO_QIMAGE_6_OF_6_VISUALLY_ACCEPTED` | Six source frames, six QImage compositions and selector receipts; exact operator visual acceptance recorded |
| Loop Smoke18 full-timebase output | `OPEN` | Six complete D-owned per-frame outputs and row receipts still required; frame-zero proof is not a video |
| Loop A.3 lineage | `PASS_AS_ADJUDICATED_BY_V2_7; ACTIVE_LINEAGE_REHASH_REQUIRED` | Do not rerun the historical 18-check audit; perform only the bounded current-hash recheck required by the next Loop consumer handoff |
| Drill reuse/readback | `CANDIDATE_NOT_ACCEPTED` | Six row-level editorial/runtime readbacks and complete nested receipt/hash predicates remain |
| Reuse candidates | `13 CONDITIONAL CANDIDATES` | No candidate becomes E6-accepted by its historical PASS alone |
| Smoke18 matrix | `DRAFT_NOT_FROZEN` | Exactly 18 top-level rows; Challenge A/B/C are nested probes |
| L4OK install overlay | `V1_FAILED_BEFORE_WRITES; V2_FAILED_BEFORE_WRITES; V3_CORRECTED_PACKAGE_READY` | V1 had a wrong QImage module path; no project payload was installed. V3 must still pass the operator's Windows PS 5.1 run |



## Installer V2 failure and V3 correction

The operator's V2 run passed its package, protected-anchor and QImage-module checks, then stopped before destination preflight with a StrictMode property error. V2 read `source_immutable` from the wrong nested object; the actual field is at the selector receipt root. V2 also had a latent incorrect expectation that each cumulative QImage counter equalled 1; the actual selector-order values are 1 through 6. V3 corrects both and binds each receipt to the accepted selector/source/composite record. The independent evidence rehash passed. V3's Windows install remains pending until the operator reports its result.

## L4 accepted evidence identity

- Evidence ZIP: `e6_l4_attempt5_capture_namespace_alignment_v1.zip`, SHA-256 `fe3d1faa789cd4af6bfc41f5d5f67376cb7973a32502933355f19e667829b231`, 12,914,785 bytes.
- QImage run: `QIMGRECOVV6_20261124T182653Z_60D13154`.
- Receipt: `0473e929ff802cb6847dfd63fc634aa54526f066db105fb704768a3cb1dddf50`.
- Report: `7345091b3115fe32bf302108adcd0fda6d26977ba6fcf9dcd3a360f225c92fe0`.
- Operator visual acceptance: recorded 2026-11-24 and bound to all six selector, source, metadata and output hashes in `L4_VISUAL_ACCEPTANCE_V1.json`.
- QImage source pin: `tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py`, 6,483 bytes, SHA-256 `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`.

## Global status

`E6_ACCEPTED=0`; matrix not frozen; renderer/media/dispatch OFF; D4.8 V2 immutable/BLOCKED; `release_authority=NONE`.
