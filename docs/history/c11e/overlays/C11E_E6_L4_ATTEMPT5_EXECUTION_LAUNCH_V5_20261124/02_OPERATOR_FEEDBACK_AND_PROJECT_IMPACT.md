# Operator feedback and project impact — 2026-11-24

The operator repeatedly expressed anger and loss of confidence after many months of attempting to reach Smoke18. Direct feedback included: “version 4 del quinto intento de lanzar el puto smoke18”, “LO VAS A SOLUCIONAR O QUE COÑO ESPERAS?”, “eres un estafa”, “ridículo”, and “LA CULPA SIEMPRE ES TUYA”.

This feedback is recorded as a consequence of repeated assistant-generated defects and repeated requests for the operator to download, install, test, report, and reinstall. El operador describió su propia reacción como mala ostia y dijo que la responsabilidad era del asistente: no es un defecto en el operador. The operator explicitly asked that the project documentation record the assistant's errors and the frustration they caused. It is not a technical defect in the operator's environment, and it is not an approval of the prior quality of work.

Required behavior for the next work window:
- Do not ask the operator to rerun accepted tests (L2, L3, L4 prep 17/17, V4 installation 33/33).
- Do not issue a package before independently reconciling payload manifest, sidecars, installer, runner, adapter, token strings, source pins and docs.
- Every installer must self-check the exact predecessor bytes it depends on and never pin mutable runtime logs by raw SHA.
- Every runner must be tested against its adapter's literal tokens and auth target.
- If a defect is found, own it, diagnose it from artifacts, and make one bounded correction. Never describe an unexecuted Windows/Godot operation as PASS.

The operator's priority remains tangible progress to real Smoke18 visuals, not repeated paperwork or installer iterations.
