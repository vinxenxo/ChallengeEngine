# C11DE E1B1 coordinated E1 + Producer GUI + CLI integration audit V1

**Status:** `CANDIDATE_ONLY_NOT_INSTALLED_NOT_AUTHORIZED_FOR_SOURCE_REPLACEMENT`  
**Baseline:** `ChallengeEngineV01_STATELESS_AI_WORK_20261223_121114_506_b6aea467.zip`  
**Baseline SHA-256:** `e90db9a72e655711c0902a35888e8c1fc5e84dfcb41921c53744ab61974fb0fc`  
**Preflight evidence:** E1 binding V1 Windows Python 3.13.14 21/21, PS5.1 AST PASS, project pins 12/12; H4 protected pin supplement 25/25.

## Decision

This successor coordinates exactly three existing source replacements: E1 production service, Producer GUI `main.py`, and E1 CLI. It adds the existing declarative helper V1 as an ADD_ONLY file and adds static integration tests. It does not modify H2 V1, the three family adapter sources, C11-C freeze files, D4.8 policy, or Matrix V5.

E1 remains sole owner of the production-intent lifecycle. The E1 service loads the hash-pinned binding helper, builds and validates the adjacent binding after sealing the E1 intent, and returns both together. The signed field `intent.family_adapter.status` remains `NOT_CONNECTED_E1`; the binding is not inserted into or used to mutate the intent.

The GUI and CLI both call the pinned E1 service directly. The GUI receives its own E1 binding and asks the E1 service to validate semantic parity with the CLI binding. H2 V1 remains unchanged as historical PREPARE_ONLY evidence, but is no longer loaded by the current GUI/CLI E1 request path. This avoids H2 V1's immutable historical pin to the predecessor E1 service.

## Drill A/V gate

The existing GUI could enable a Drill A/V execution button after planning, and the CLI exposed `--execute-drill-av`. In this candidate both entrypoints are hard-held by `E4C_AV_EXECUTION_AUTHORIZED = False`. The GUI button stays disabled and its handler returns before creating a QProcess. The CLI flag is retained as a compatibility surface but returns a fail-closed error before loading or importing the A/V executor. Reopening this path requires a separate SHA-bound one-shot authorization and successor review. No audio, mux, FFmpeg or media process is run by this package.

## Tests and limits

The helper's 21 unit tests are included, together with static AST integration tests for E1 ownership, helper source pinning, binding return, GUI/CLI consumption, semantic parity call, H2 removal from the live path, and Drill A/V hard hold. Tests compile sources and inspect syntax/static call structure. They do not execute the Producer GUI, E1 request preparation, CLI requests, any family adapter, Qt, Godot, FFmpeg, FFprobe, audio, mux or media.

## Install governance

The package includes no apply installer. Three replacements are `REPLACE_ONLY_AFTER_SEPARATE_OPERATOR_AUTHORIZATION`; helper and tests are `ADD_ONLY`. First run the read-only preflight in Windows to prove original source pins still match, package hashes match, add-only destinations are absent or identical, protected pins are intact, and the H4 supplement receipt is available. A later one-shot installation must name this exact package SHA and all three replacement SHA-256 values.

`CONTINUE.md` is not a project file and is out of scope. No Git/HEAD/status/branch operation is required or permitted.
