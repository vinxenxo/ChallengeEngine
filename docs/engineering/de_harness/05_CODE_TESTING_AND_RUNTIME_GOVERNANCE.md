# Code Change, Testing and Runtime Governance (V1)

## 1. Engineering change discipline

- Inspect the current implementation, consumers, tests, contracts and actual source pins before changing code.
- Write an exact change plan and file allowlist before editing.
- Do not create a parallel service, duplicate business logic, alternate renderer, or new workflow surface when the architecture calls for the existing shared service.
- Do not mutate shared Python/runtime foundations as an incidental fix. A shared-core change requires an explicit impact review and relevant dependency/readback pins.
- Prefer the smallest coherent change with a direct regression test. Avoid broad text replacements, source regeneration, or refactoring outside the declared scope.
- Tests must validate observable behavior and stable contracts, not unnecessarily freeze a source-code layout or duplicate implementation marker that can move during a valid refactor.
- Keep documentation/prompts, package manifest, tests, runner constants, schemas and expected filenames synchronized.

## 2. Test order

1. Static inspection and source-pin validation.
2. Syntax/compile checks in the intended environment.
3. Focused tests for the changed contract.
4. Relevant integration/consumer tests.
5. Isolated installer/package rehearsal (before active checkout mutation).
6. Read-only checkout readiness/audit.
7. Runtime/physical operation only when independently authorized.
8. Human review and phase acceptance as separate gates.

Do not jump from a lower layer to a higher-layer claim. For example, compile PASS is not test PASS; test PASS is not runtime PASS; runtime PASS is not human acceptance; Smoke18 readiness is not Smoke18 acceptance; installer PASS is not product acceptance.

## 3. Reuse accepted work

- Never rerun accepted tests, previously accepted family execution, or consumed one-shot authorization unless there is a specific code/input regression or a separately approved requalification gate.
- If an auditor/readback fails while the underlying accepted runtime evidence remains valid, inspect whether the auditor's schema/path/postcondition is wrong before rerunning the runtime.
- Preserve old failed attempts and consumed request IDs as evidence. Never reuse IDs or renew a consumed one-shot token.
- A second execution after failure is not automatically a retry; it can consume authorization or create new evidence. Stop and reconcile first.

## 4. Runtime, media and authorization boundaries

- No Godot, renderer, FFmpeg, FFprobe, audio generation, mux, video export, dispatch, or media creation during documentation, static coding, package build or read-only preflight unless the current gate explicitly requires it and the operator authorized it.
- Smoke18 remains CLI-first. Do not create a GUI dependency for its G3/G5 work; GUI comes after the CLI path is proven and separately governed.
- Preserve media source inputs and accepted historical runs. Do not normalize/convert colorimetry, resampling, audio levels, seeds, timelines or output metadata by assumption.
- Keep TEST_ONLY, PREPARE_ONLY, runtime execution, human review, E6 acceptance, matrix freeze and release authority distinct.
- Current governance must be read from the latest live authority. A historical document or this harness does not itself authorize execution.

## 5. Pass/fail semantics

A PASS requires all conditions declared by that gate, including:

- process actually started;
- actual process exit code is zero;
- required logs and receipt exist;
- exact expected test count/summary/status is present;
- source pins and row/selector counts match;
- expected output files exist with correct hashes and metadata;
- postconditions and governance fields match;
- no subsequent failure or rollback invalidates it.

If any item is missing, status is `FAIL`, `BLOCKED`, or `NOT_RUN`, not PASS. A PASS marker is printed only after the accepting predicate is fully evaluated. Never print a PASS from an unconditional trailing command.

## 6. PowerShell operator instructions

- Give complete, pasteable command blocks only; for compound logic, deliver a standalone script and have it invoked with `-File`.
- Never ask the operator to paste `elseif`, `else`, `catch`, or a closing block fragment separately.
- Capture child ExitCode immediately and stop at the first failed step. Do not continue with dependent checks or manually proceed after `throw`.
- Separate commands into one phase per invocation (preflight, install, tests, runtime). Do not combine unrelated phases into a giant opaque block.
- Never ask the operator to rerun an accepted test just to gather a new log.

## 7. Governance defaults

`GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`  
`C11C_FREEZE=IMMUTABLE`  
`D4_8_V2=PROTECTED`  
`RELEASE_AUTHORITY=NONE` unless the active current authority and separate approval explicitly say otherwise.
