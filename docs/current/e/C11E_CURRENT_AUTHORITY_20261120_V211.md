# C11-E Current Authority — V211 (2026-11-20)

## Active checkout and workflow
- Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- Active checkout is the sole implementation authority. ZIPs are package/evidence only; never extract over checkout.
- `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`.

## Closed predecessor evidence — do not repeat
- Loop Source Closure V2: 116/2/0 PASS.
- L2 V5: one QImage composition receipt `192182958c08bf5c00b4756181481ebfea974eea06f9fe88af3cd9597e0fd340`; `SmoothTransformation` accepted by operator, decision SHA `f2aee8bf32e0c5931ffaa95609bca8434d00d15d8129bc70ddb43681d5ee655a`.
- L3 technical V1: 65/65 tests, 9/9 negative controls, PNG/RGB24 identity 2/2; source immutability PASS. L3 visual review remains separately pending.
- L4 selector readiness V1.1: six selectors, six R1P rows, 30 transitive source pins.
- L4 manifest preparation V1.1: 43/43 tests and 15/15 read-only audit; receipt SHA `a4b94fe2a40d400c8c7e2fb34ebf38b957d7712eab7ffc2ac4e1ee7ee123e587`; report SHA `942a03614d8de5198dc010d409f006c5a4cd6f5a41402d911c1f5d70a9a97e5e`.

The V203 text is superseded for the resampler decision by the later V204/V208 authority and accepted decision record. Do not reopen that decision or repeat L2/L3/readiness/manifest preparation.

## V1.5 launch incident
The operator's V1.5 attempt stopped at PowerShell parameter binding: the launcher declared `GodotExe` mandatory despite the preparation auditor accepting it as optional. No launcher body/AST, package extraction, installer, test run or checkout write was reached. A missing Godot path is valid for this preparation-only gate because the auditor records `NOT_PROBED_NO_GODOT_PROCESS_IN_PREPARATION` and continues without a Godot process.

## Current candidate — V1.6
- 24 strict `ADD_ONLY` destinations; 14 pinned predecessors; 31 ZIP members (24 payloads + 5 control files + 2 manifests).
- 134 focused tests; one-shot launcher verifies own/package sidecars and SHA, safe-preflights/extracts the archive, then installs → tests → read-only preparation audit.
- `GodotExe` is optional. When supplied, its binary is hashed only; when absent, the preparation auditor records the not-probed state. Neither path launches Godot. No QImage composition.
- Installer and launcher self-AST must pass in native Windows PowerShell 5.1 before checkout writes. Builder has not executed native Windows PowerShell 5.1.

## Governance
C11-C frozen manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 V2 immutable/BLOCKED SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. Successor policy remains unapproved; exact execution manifest `DRAFT_UNARMED`. No Godot/QImage capture, FFmpeg, FFprobe, audio, mux, dispatch, BatchId, Smoke18 or production media. `E6_ACCEPTED=0`; `RELEASE_AUTHORITY=NONE`.
