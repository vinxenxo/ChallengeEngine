# C11DE E1B1 coordinated integration contract V1

Date: 2026-12-26. Candidate only, not installed.

## Ownership and signature

- E1 is the sole lifecycle/process owner and the only component that creates and validates the family adapter binding.
- The sealed E1 intent is immutable. `intent.family_adapter.status` stays `NOT_CONNECTED_E1`.
- The binding is an adjacent source-pinned declaration, status `FAMILY_ADAPTER_BOUND_PREPARE_ONLY_NOT_DISPATCHED`.
- GUI and CLI call the same SHA-pinned E1 service. GUI asks E1 to compare the GUI/CLI binding semantics.
- H2 V1 remains unchanged, but is no longer used on the live E1 path in the coordinated GUI/CLI candidates. Its old E1 hash pin is not revised.

## Family-specific binding

- Challenge selector: `variant_id`, target gate E2; H1 V2 factory + editorial envelope sources.
- Loop selector: `family_id`, target gate E4; Loop preparation V1.8/V1.7 lineage, timebase, selector executor and P09 QImage compositor sources.
- Drill selector: `family_id`, target gate E4; visual readback V1.3.0 and P09 visual composition references. Excludes the full mixed A/V executor.

## Fail-closed governance

The binding is preparation-only. Dispatch, adapter invocation, renderer input, Godot, FFmpeg, FFprobe, D3, audio, mux and media remain false. `d4_8=BLOCKED`; `release_authority=NONE`.

The existing GUI Drill A/V button and CLI `--execute-drill-av` are explicitly held by `E4C_AV_EXECUTION_AUTHORIZED=False` in these candidate entrypoints. This does not claim that the standalone legacy executor is deleted or globally blocked. Any invocation requires separate authorization and review.

## Coordinated source changes

The E1 service, Producer GUI and E1 CLI must be replaced as one coordinated set. E1's service hash is pinned by both frontends. A partial replacement would leave a frontend calling an incompatible E1 source through old H2.

Helper and tests are ADD_ONLY. H2 V1, C11C freeze, D4.8 V2, Matrix V5, family source pins and historical evidence are immutable.

## Gates

1. Run 36 tests under Windows Python 3.13.14.
2. Verify runner SHA and PowerShell 5.1 AST before execution.
3. Run read-only preflight: exact source hashes, protected pins, H4 receipt, replacement pre-state and ADD_ONLY destinations.
4. Review the receipt.
5. Obtain separate one-shot authorization for the exact package SHA and all three replacement SHA values before any write.
6. Post-install static validation only; runtime/media gates remain separate.
