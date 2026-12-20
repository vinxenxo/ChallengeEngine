# Smoke18 continuity index — V3.4 (20 December 2026)

## Current confirmed stage

- V3.3: AST PASS; 15 protected pins; seven docs ADD_ONLY; H2 exit 0; H3 ValidateOnly exit 0; H4 `PASS_READ_ONLY_SOURCE_INVENTORY`.
- Historical tests: 98 total, 20 obsolete R4; 78 current-scope tests passed. Never repeat the 78 or the obsolete 20 as part of this continuation.
- V3.3 PrepareOnly was skipped because the script treated the L4 parent output folder as a completed run and coupled H3 to the L4 guard. Receipt showed `L4=True;H3=0`, with PrepareOnly codes 97. No H3 or L4 preparer ran in V3.3.

## V3.4 scope

- Reuse the V3.3 H2/H3 ValidateOnly/H4 receipts; do not rerun those preflights.
- Read-only audit of all L4 V1.8 run folders under `artifacts/tests/c11e/e6_l4_loop_six_selector_capture_preparation_v1`.
- If no L4 run folder exists, one L4 V1.8 PrepareOnly run; if complete run exists, reuse; if partial/invalid, stop.
- Independent H3 Challenge PrepareOnly for CH001/002/005/006/007; 14 metadata files each. CH004 is not prepared again; R4.2 canary remains reused by scope.
- No media/runtime/authorization.

## Next after V3.4

1. Confirm H3 five request receipts and L4 existing/new preparation evidence.
2. Reconcile any H4 active source findings requiring explicit binding or hashes.
3. Build the separately governed Smoke18 visual materialization plan, using the accepted 18-row matrix and G4 evidence without repeating G4 or the 306-image review.
4. Exact silent video generation and D-composition remain a later separate runtime gate. Do not infer completion from PrepareOnly.
5. Only after all 18 silent visual rows are verified should G5 music/audio/mux proceed under its final manifest SHA and independent one-shot authorization.

## Governance anchors

C11-C frozen SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. Release authority remains NONE. No Git/HEAD/branch/status checks. ADD_ONLY only; no replacements; <=220 path budget; no AGENTS.md/CONTINUE.md/PYC.
