# C11E Master Handover V87 — E1B1 bundle pin correction

Date: 2026-12-26. Baseline checkout and protected files are unchanged.

## Current accepted evidence

- H4 protected pin supplement: combined 25/25, no checkout writes or process invocations.
- E1 family adapter binding candidate: Windows Python 3.13.14 tests 21/21 and read-only preflight 12/12.
- E1B1 V1: Windows Python tests 36/36, PS5.1 AST PASS, 12 stable pins initially 11/12 due a truncated D4.8 expected constant; preserved as historical evidence.
- E1B1 V1.1: Windows Python tests 37/37, PS5.1 AST PASS, 12/12 stable pins, 3/3 replacement prestate, 3/3 ADD_ONLY and H4 receipt PASS, but `BUNDLE_FILES=5/6`.

## V1.1 defect analysis

All six entries existed in the ZIP. Five hashes matched; one was stale: `tests/test_c11de_e1_coordinated_integration_v1.py`. The runner expected `ab2b8f2836236de13364b2e053854128f5639063189d0387784cd8b124ecfc87`, while the ZIP member's actual SHA was `306239771e3deb264e54059e57ae34eaa5df06a6a34ab5403abb4243069de1c6`. The test file had been updated after the runner's expected bundle hash was authored. This is package-internal hash drift, not project drift.

## V1.2 correction

- Update the runner's expected SHA for the final test-file bytes.
- Add a test that parses all six `$ExpectedBundleFiles` entries, requires exactly six, verifies every referenced file exists, and recomputes each payload hash.
- Add runner diagnostics `BUNDLE_FILE_FAILURE=...` including path/expected/actual.
- Keep runtime candidates and helper bytes unchanged relative to V1.1.
- Keep replacements coordinated; helper and tests ADD_ONLY.

## Validation status

Construction validation: 38/38 tests PASS in Python 3.13.5; package CRC, member count, payload hashes, test-to-runner bundle pins and 12 protected-pin lengths independently checked. Windows Python 3.13.14, PS5.1 AST and read-only live preflight remain pending. No installer is included.

## No authority change

No install, replacement, adapter dispatch, runtime, capture, multimedia or release authority. E6 0/18; D9 not executed; G5 not authorized; release authority NONE. Do not edit CONTINUE.md.
