# C11-E Continuation Master Prompt — V67 — 19-12-2026

Continue from CHVIS212 in `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Active checkout only; ADD_ONLY; never unzip over checkout; PowerShell 5.1; Python 3.13.14; no Git/HEAD/status/branch checks.

Operator ran CHVIS211 correctly: AST PASS, 12/12 ADD_ONLY installed/idempotent, 26/26 tests. Its adapter preflight exposed a defect: CHVIS211 compared CHVIS209's embedded canonical record hash `df007c77430033f6ca6736807855da34e2b1123d5fbbe6a060df98d38fc694c2` to the whole-file SHA `5dc06fdfb073506dd71795bd604967ddb529526ba1c4ce13c5e60dfadf4553c5`. These are different hash domains. CHVIS211 stopped before writes; runtime invocations and metadata writes were zero.

CHVIS212 separates `PLAN_SHA` (whole-file digest) from `PLAN_RECORD_SHA` (embedded canonical record digest), includes the exact CHVIS209 JSON fixture, and tests pass/fail behavior for actual, tampered, and foreign canonical records. Install CHVIS212 ADD_ONLY, parse installer with PS5.1 AST, run 29 tests, adapter ValidateOnly; only then run PrepareOnly. Stop on first failure and never chain into later commands after a nonzero `$LASTEXITCODE`.

E4A.6 Movie Maker raw AVI PCM S16LE stereo leak remains a hard Challenge capture blocker. No replacement PCM-free route is proven. Timebase 2*k remains proposal-only; Loop colorimetry undeclared; exact ffmpeg/ffprobe argv and bounds unbound. CHVIS210 policy remains draft/unapproved. D4.8 V2 and C11-C freeze immutable. No runtime, D3/audio/PCM/mux/G5/dispatch/release. Preserve 306 PNG; human review 0/18 pending.
