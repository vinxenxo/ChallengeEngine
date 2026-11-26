# C11-E E6 CLI Vertical Slice to Smoke18 — V1 — 2026-11-26

## Purpose and order

The operator's delivery order is CLI first. Complete and qualify the D+E request-to-consumer path for Challenge, Visual Loop and Visual Drill through CLI before building the new production GUI. This is the same historical engineering principle recorded in `C11E_CURRENT_AUTHORITY_20261103_V28.md` and `C11D_TO_C11E_FULL_FAMILY_ROADMAP_20261103_V16.md`: implement the reusable service/worker through CLI first; keep the GUI as a thin dispatcher and defer the future new GUI until D+E replaces C. The current E6 Smoke18 gate does not require a GUI-origin request.

## Existing CLI route — do not create another one

Historical E4B/CLI parity source-pin records identify these existing entry points:

- `c11c-suite/c11c-producer/c11e_production_cli.py` — E1 production CLI adapter.
- `c11c-suite/c11c-producer/c11e_production_service.py` — shared E1 service.
- `tools/c11d/d9/universal_producer_cli.py` — D9.9 CLI request/resolution entry point.
- `tools/c11d/d9/universal_producer.py` — canonical D9.9 producer/resolver.
- `tools/c11d/d9/universal_editorial_model.py` and `tools/c11d/d9/editorial_render_bridge.py` — editorial model/consumer bridge.
- `tools/c11d/d9/d_render_adapter.py` — D9.10 prepare-only adapter; no production promotion implied.

Historical E4B pins (not presumed current): E1 CLI `e7272231dca2eb730506308b092fce9b3644f7f8cfd9f2c2bbbbd1b695e82fc4`; D9 CLI `c648a3722299b4700a9b74d1cabc6cac1fa48ad6275497ae8073bc07f442bb54`; E1 service `348997e575d985fe153a4f433f089c5f205be5d4d8f3853baf07be917a134951`; D9 producer `9ad2adbf54946f2225ae2ed36b88abfc5717387f2ff03bbed684aa8bd32d87d1`. G3 must recalculate all active pins in the live checkout and compare with the accepted lineage before invoking anything. Any unexpected drift is a stop-and-reconcile condition, not permission to update expected hashes blindly.

## Exact G3 proof — three CLI plan/readbacks, no media

Use the supported existing command syntax discovered from each live CLI's `--help`/contract and source, not invented flags. Prepare one representative canonical request for each family and run only the existing plan/readback mode through E1/D9:

1. Challenge: preserve the accepted Challenge editorial schema and explicit empty canonical values; reference its existing selector, layout/profile, binder/timeline and family-native music route/profile.
2. Loop: preserve Loop's distinct grammar, selector, timebase, binder/timeline and existing native Loop music route/profile.
3. Drill: preserve Drill's phase sequence, END/CTA precedence, selector, timebase, binder/timeline and existing native Drill music route/profile.

For each family receipt require: request origin `CLI`; request/schema identity; explicit editorial fields and blank/null semantics; layout/profile identity; family/selector/binder/timeline identity; native music route/profile; gameplay seed and music seed domains separately; E1 intent/plan hashes; D9 handoff/consumer readback hashes; zero renderer/media/audio/mux/dispatch side effects. A successful plan/readback proves contract consumption only. It is not audiovisual acceptance.

Do not replay Challenge 18/18, LSEQ six-selector capture or Drill E4C A/V. Reuse their existing evidence and reconcile source/receipt identity only.

## Exit and next gates

G0 remains the independent A.3 active-lineage rehash; the compact exporter is optional support, not G0. G1 Loop 6/6 and G2 Challenge 18/18 are already complete and must not be repeated. G3 closes when six Drill receipts/pins/checks are linked to six E6 rows and the three CLI plan/readbacks pass. Then freeze exactly 18 rows (6 Challenge + 6 Loop + 6 Drill), with nested Challenge A/B/C probes staying inside their six parent rows.

G4 creates a separate Smoke18 A/V successor policy, manifest, process/input/output allowlist and fresh one-shot approval; D4.8 V2 remains immutable/BLOCKED. G5 runs the frozen 18 rows through CLI: visual first; then each family's own music/audio; authorized mux; FFprobe/audio QA; immutable per-row receipts; human visual/listening review. No GUI execution is required.

## Future GUI — after the CLI branch closes

Only after E6 Smoke18, E7 Matrix101 and E8 historical C→E regression, independent acceptance and immutable freeze are complete, and D+E cutover is separately approved, build the new GUI as a thin dispatcher over the already-qualified shared CLI/service implementation. Keep the CLI for CI and compatibility. Do not start this GUI work during E6.

## Governance

C11-C frozen and D4.8 V2 immutable/BLOCKED. E1 remains PREPARE_ONLY until its distinct governance gates close. Renderer/dispatch/media OFF outside exact Smoke18 TEST_ONLY authorization. No production media or baseline promotion from a G3 plan/readback. `E6_ACCEPTED=0/18`; `RELEASE_AUTHORITY=NONE`.

## Current source-lineage pins from accepted evidence

- Shared E1 service current SHA: `e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87`; accepted in `E6_RUNTIME_DEPENDENCY_PIN_ACCEPTANCE_RECEIPT_V1.json` SHA `41c62276465803dfb289a91b8a7f74c9b57c213dbad64c1323d6f626e3b2edd0`.
- D9.8 editorial resolver current observed SHA: `dac95fb698b52f96432a517d8ec3196a397e5e6bd3c025300350dd55ddce3afd`; observed in Nov18 hydration report SHA `11f0eeba941f4740759132b3ba984eecf80c68a69aad27fe605a81a4ff8f5a77`. The historical CH004 divergence remains unresolved/no-auto-waiver; this current hash pin does not accept CH004 reuse.
- Rehash the active CLI entrypoints themselves as part of G3. Their E4B hashes are historical references until the new active checkout capture establishes current values.


## CLI pin handling after V3 incident

The E4B CLI SHA-256 values remain historical references. G3 must capture the live SHA-256 values of `c11e_production_cli.py`, `universal_producer_cli.py` and `universal_producer.py` from the active checkout, record them in the G3 source manifest and validate them again at the execution boundary. The docs-overlay preflight only confirms those entrypoints are present and reports their observed hashes; it does not promote the historical E4B values to current pins.
