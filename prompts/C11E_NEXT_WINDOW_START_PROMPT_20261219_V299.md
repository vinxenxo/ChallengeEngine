# C11-E Next Window Start Prompt — V299 — 19-12-2026

Resume from `docs/current/e/smoke18/20261219/C11E_SMOKE18_D9_EXECUTION_ADAPTER_PREPARE_ONLY_CHVIS212_V1.md` in `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

CHVIS211 installed successfully (12/12, idempotent) and its 26 tests passed, but preflight stopped before writes because of a hash-domain comparison bug. CHVIS209 whole-file SHA is `5dc06fdfb073506dd71795bd604967ddb529526ba1c4ce13c5e60dfadf4553c5`; embedded canonical `record_sha256` is `df007c77430033f6ca6736807855da34e2b1123d5fbbe6a060df98d38fc694c2`. CHVIS212 validates them independently and includes the exact plan fixture regression tests.

Install CHVIS212 with ValidateOnly, Apply, Apply; run PS5.1 AST and the 29-test suite; run adapter ValidateOnly. Execute PrepareOnly only after ValidateOnly PASS. Check `$LASTEXITCODE` immediately after each Python command and stop at first nonzero exit. No media/runtime execution is in scope.

Keep PCM-free Challenge route, exact FFmpeg/FFprobe bounds, governance exception and exact D9 one-shot open. D4.8 V2/C11-C freeze immutable; preserve 306 PNG; review 0/18; no G5/release.
