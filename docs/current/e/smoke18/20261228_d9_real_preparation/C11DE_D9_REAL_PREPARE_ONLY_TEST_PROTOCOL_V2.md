# C11DE D9 Real Loop/Drill PREPARE_ONLY — Protocol V2

## Objective

Replace the sealed Loop/Drill fixtures used by the earlier E1B1 dynamic check with the actual E1-to-D9 preparation chain, while keeping the result strictly PREPARE_ONLY and blocking side effects.

## Accepted live static evidence

`C11DE_D9_REAL_PREPARATION_STATIC_AUDIT.zip` SHA-256 `5a2c77aa909198d10cc34f3866205574cb12d48750e3b24fabe8a168d1e964aa`; embedded receipt SHA-256 `f332ed271ddafaaf98e3df22b47e04012219fb89d10c57e438e6332658be6ff5`; result `PASS_LIVE_STATIC_SOURCE_RECONCILIATION`; 123/123 source path matches; AST 30/30; call graph 6/6.

## Call graph

### Loop

`prepare_c11e_production_intent` → `_prepare_loop_family_boundary` → `build_bridge_planning_record` → `prepare_d_only_adapter_envelope` → `build_loop_family_stage_contract` → `validate_loop_family_stage_contract`.

The D-only envelope constructor is a plan-only D9.10 step, not a family adapter. The test does not import L4/LSEQ, QImage or a family visual executor.

### Drill

`prepare_c11e_production_intent` → `_prepare_drill_family_boundary` → D9 V2 `_load_contract_for_mode` → `_build_canonical_chain` → `_godot_input`.

`_build_canonical_chain` includes D9.9 request resolution, D9.10 bridge/envelope, request-scoped source binding and the renderer-neutral composition, frame-program, temporal, delivery-timebase and editorial-review planning/validators. `_godot_input` only returns an in-memory preview. Payload materialization is not run.

The D9 V2 binder imports `subprocess`, but the audited canonical preparation functions do not call `_invoke_godot`, `_run_one` or standard subprocess methods. The runner patches process APIs and installs audit hooks before the E1 import. It also disables Python bytecode writes.

## Cases and input contract

| Family | Selector | Request ID | Origins |
|---|---|---|---|
| Loop | `c11c_geometric_waves_v1 / harmonic_membrane` | `C11DE-D9P-LOOP-20261228` | GUI, CLI |
| Drill | `tracking / tier-2` | `C11DE-D9P-DRILL-20261228` | GUI, CLI |

Inputs: mode REVIEW; seed 12345; music_seed 840001; delivery REVIEW_720; presentation social_default_v1; variation 0; `audio_enabled=false`; personalization enabled. Same request ID within each pair enables E1 semantic parity comparison.

## Acceptance criteria

- Four real E1/D9 dynamic calls; no fixture substitution.
- Four `validate_c11e_production_intent` passes.
- Two `validate_c11e_family_adapter_binding_gui_cli_parity` passes.
- E1 state `PREPARED_E1_NOT_DISPATCHED` and adjacent binding state `FAMILY_ADAPTER_BOUND_PREPARE_ONLY_NOT_DISPATCHED`.
- Family adapter remains `NOT_CONNECTED_E1`.
- Loop: 20 E1 intent pins, 5 family binding pins.
- Drill: 91 E1 intent pins, 2 family binding pins.
- Drill `request_payload_manifest` remains `NOT_MATERIALIZED_BY_E1_REQUIRES_REAL_GODOT_V2_EXECUTION`.
- 123 source paths rehashed before and after; identical.
- Zero project write attempts, process attempts, output roots, audio, mux, capture, renderer or media.
- D4.8 BLOCKED; release authority NONE.

## Execution boundary

The operator runner is `C11DE_D9_REAL_PREPARE_ONLY_RUNNER_20261228_V1.zip`, SHA-256 `5c1a06238a79d403e5d1ad9d104b3913524af6ab32d80f4e8a8443577bfabd02`. It is external to the checkout and does not install code. It refuses to run without the exact live static receipt and explicit one-shot `--authorize-d9-prepare-only` flag. The live Windows run has not yet been performed.

Not included: GUI/CLI entrypoints, physical family adapters, H2 dispatcher, launcher, mixed A/V Drill executor, Drill readback, Loop L4/LSEQ, QImage runtime, Godot, FFmpeg/FFprobe, D3, audio, mux, capture, render, media, G5 or release.
