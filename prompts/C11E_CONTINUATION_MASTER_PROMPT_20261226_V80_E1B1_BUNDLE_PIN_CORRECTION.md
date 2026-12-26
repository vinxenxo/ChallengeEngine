# Continuation Master Prompt V80 — E1B1 V1.2

Continue ChallengeEngine C11E Smoke18 from E1B1 V1.2. Preserve active checkout direct two-pass, no Git/HEAD/status/branch checks, no ZIP extraction over checkout, PowerShell 5.1 AST before runners, ADD_ONLY and receipt discipline, no CONTINUE.md edits, protected pins immutable.

H4 evidence is 25/25. E1 family binding Windows candidate passed 21/21 and preflight 12/12. E1B1 V1 Windows tests 36/36; preflight 11/12 due bad D4.8 constant. E1B1 V1.1 Windows tests 37/37 and stable pins 12/12, but bundle preflight 5/6 because the expected SHA for `tests/test_c11de_e1_coordinated_integration_v1.py` was stale while the six files all existed.

V1.2 corrects the bundle SHA, adds a regression test computing all six bundle pins against bytes, and outputs a per-file `BUNDLE_FILE_FAILURE` diagnostic. It preserves all three runtime candidate hashes and the binding helper from V1.1. Validate exact ZIP hash, 38 tests on Python 3.13.14, runner hash and PowerShell 5.1 AST, then read-only preflight with the exact H4 receipt. Do not install.

No project writes, no external process, no adapter invocation, no multimedia, no D9/G5. E6 0/18; release NONE.
