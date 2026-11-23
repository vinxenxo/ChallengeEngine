# Gate V2 — withdrawal and static defect review

**Disposition:** `WITHDRAWN_BEFORE_OPERATOR_EXECUTION`; do not run or install the previous Gate V2 bootstrap.

The V2 bootstrap and inner package were available for exact static review against the supplied LATEST snapshot and `C11E_POWERSHELL_RUNNER_STYLE_GUIDE_20261119_V38.md`.

Findings:

1. V2 called the ADD_ONLY installer before running the staged Python contract tests. The required order is package validation, staged `py_compile`, full staged tests, then installer. A failing test must not leave newly installed payloads behind.
2. The `Start-Process` invocations read stdout/stderr before assigning the actual `.ExitCode`; V38 requires immediate `[int]$process.ExitCode` capture directly after the process call.
3. V2 combined `-NoNewWindow` with stdout/stderr redirection without a target-verified parameter contract.
4. Some payloads targeted new subdirectories (`docs/history/c11e/overlays/L4_OPERATOR_GATE_V2_20261122` and `tests/c11e/e6_l4_operator_gate_v2`) absent from the supplied snapshot. Its installer created destination directories during the transaction. V34/V37/V38 require destination-parent preflight and no directory creation in an ADD_ONLY write loop.
5. V2 did not verify the final installation receipt/sidecar and every payload postimage in the bootstrap before success.
6. The delivered V2 documentation did not update the current Master Handover and First Prompt, despite the standing continuity requirement.

The operator never executed V2. No V2 checkout writes or runtime outcomes are claimed. This withdrawal is a build/governance correction, not a user-side failure.

V3 addresses each item: tests-before-write in TEMP, native AST for every PS1, immediate child ExitCode capture, separate real logs without `-NoNewWindow`, all destination parents present, no new checkout directories, aggregate collision preflight, one pre-commit plan/journal and verified final receipt/postimages, plus current handover and all three prompt layers.
