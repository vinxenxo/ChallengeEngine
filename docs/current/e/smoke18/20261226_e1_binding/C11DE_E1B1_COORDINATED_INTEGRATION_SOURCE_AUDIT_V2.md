# C11DE E1B1 coordinated E1 + Producer GUI + CLI integration audit V2

Date: 2026-12-26  
State: candidate only; read-only preflight not yet run on Windows.

## Provenance and source pins

The three replacement candidates are derived from the exact root entries in the verified 2026-12-23 snapshot, not from historical staged copies:

| Source | Baseline SHA-256 | Candidate SHA-256 |
|---|---|---|
| `c11c-suite/c11c-producer/c11e_production_service.py` | `e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87` | `9a104d03e8d1fc62240430f080d73815330bee0d7bc001d367cc1879c2f6cfa7` |
| `c11c-suite/c11c-producer/main.py` | `b92abb4f37a805a3760addc316d6063c9f8c8ce37b38d669940fd6be041a03b4` | `05bbd97d5c5d4f7830d1a1681b655a277437b7618012ef00f50688248a777a49` |
| `c11c-suite/c11c-producer/c11e_production_cli.py` | `5a43a1173f11c7e61c687d0d86b77b9646130cf300240d051d5517de97f1ed64` | `07905c8616db53d8f74b402cf9ca0f145174033e971e38072f1b5c844c06fb40` |

The baseline hashes above were re-derived from the snapshot's exact root entries and match the pinned original values. Each candidate source differs from its respective baseline. Stable source and protected pins remain in the read-only runner.

## Service integration

E1 is the only owner of binding creation and validation. After creating and sealing the production intent, `prepare_c11e_production_intent()` loads the helper by safe project-relative path and pinned SHA, builds the family binding, validates it, and returns it adjacent to the existing `intent` and `resolver_result` fields. The signed `intent.family_adapter.status` remains `NOT_CONNECTED_E1` and its self-hash is not mutated.

The service exposes `validate_c11e_family_adapter_binding_gui_cli_parity()` so the GUI uses E1 as the single parity authority. The new service version is `0.5.0-E1B1`; the binding helper remains an ADD_ONLY file.

## GUI and CLI integration

Both frontends load the exact candidate E1 service by SHA-256 and no longer load/call H2 V1 in this live E1 preparation route. The CLI returns the adjacent binding and validation. The GUI consumes its own E1 binding, obtains the CLI binding through the existing CLI parity path, then asks E1 to validate semantic binding parity. H2 V1 is not changed; historical H2 evidence is retained.

The source changes are coordinated: replacing only E1 would leave the old GUI/CLI H2 callers pinned to a different E1 hash, so all three replacements must be authorized and applied as one unit.

## Drill A/V hard hold

The GUI's legacy Drill A/V button remains disabled and its handler returns before QProcess creation when `E4C_AV_EXECUTION_AUTHORIZED=False`. The CLI preserves `--execute-drill-av` as a compatibility surface but fails closed before reading the request or importing the A/V executor. This is scoped to the GUI and E1 CLI entrypoints; the standalone legacy executor is not deleted or globally disabled, and must not be invoked without separate authorization.

## Test evidence and limitations

The package test suite contains 21 binding unit tests plus 15 coordinated integration tests, 36 total. All 36 passed in the construction container using Python 3.13.5. Tests include source compilation, AST/static integration checks, helper loading against a temporary project root with hash pinning, and an in-memory CLI legacy-flag fail-closed check. The user must repeat all 36 under pinned Windows Python 3.13.14.

These tests do not launch the Producer GUI, Qt, a real E1 request, any family adapter, any external process, Godot, FFmpeg or FFprobe. No audio, mux, capture or media has been produced. The Windows preflight runner still needs PowerShell 5.1 AST validation and a live read-only run against the active checkout.

## Authorization boundary

The package includes no installer. Three replacements are `REPLACE_ONLY_AFTER_SEPARATE_OPERATOR_AUTHORIZATION`; helper and tests are `ADD_ONLY`. The next operator step is read-only preflight only. Installation requires a separate exact one-shot approval identifying the final ZIP SHA and the three replacement hashes.
