# E1B1 V1.2 — bundle hash reconciliation addendum

V1.1's runner expected a stale SHA for `tests/test_c11de_e1_coordinated_integration_v1.py`. The ZIP contained the updated test but the runner still expected its earlier hash, so the read-only preflight counted one SHA_MISMATCH as `BUNDLE_FILES=5/6`.

V1.2 corrects the expected hash to the final payload bytes, adds `test_preflight_runner_bundle_sha_literals_match_all_six_payloads`, and emits explicit `BUNDLE_FILE_FAILURE` diagnostics. This prevents a future test update from silently shipping an out-of-sync runner pin.

No runtime code, project file, protected pin or replacement prestate is changed by this correction. The three runtime candidate files and the binding helper must remain hash-identical to V1.1. Windows preflight remains a required gate.
