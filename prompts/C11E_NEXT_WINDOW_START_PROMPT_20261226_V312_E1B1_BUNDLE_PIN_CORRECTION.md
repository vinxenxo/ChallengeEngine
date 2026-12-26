# Next Window Start Prompt V312 — E1B1 V1.2

Objective: validate E1B1 coordinated candidate V1.2 only.

Known: V1.1 user Windows tests 37/37; AST PASS; stable project pins 12/12; 3/3 replacement prestate; 3/3 ADD_ONLY; H4 receipt PASS; bundle file hashes 5/6. Root cause: stale expected SHA literal for `tests/test_c11de_e1_coordinated_integration_v1.py`; actual member exists and hash differs.

V1.2 corrects the pin and tests all six bundle pins against actual bytes. Run only from fresh isolated Downloads extraction. Validate ZIP SHA + sidecar, 38 tests with pinned Python 3.13.14, PS5.1 AST and runner SHA, then read-only preflight. Stop before installation.

No runtime or media, no writes, no dispatch, no C++, no D9 or G5. E6 0/18; release NONE.
