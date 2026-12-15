# C11-E E6 Smoke18 evidence ledger — V25

| Evidence / artifact | ID or SHA | State | Interpretation |
|---|---|---|---|
| Matrix V5 | `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f` | Frozen | Root identity `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`. |
| P12 V1.2 | 291/291 | Operator-reported PASS | Active-checkout read-only preflight. |
| D-only semantic V3 | 196/196 package; 84/84 source chain | Installed | Keep; do not rebuild or repeat. |
| D-only semantic V3 tests | 17/17 | Operator-reported PASS | Twelve D9.10 semantic requests: six Loop + six Drill. |
| P13 CHVIS191 | 18/18 | Approved, consumed attempt context | Exact CHVIS191 candidates only; not transferable. |
| CHVIS191 G4 P14 manifest | `d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b` | Bound, consumed | G4 one-shot started once; no same-run retry. |
| CHVIS191 first process | `GODOT_EXIT_NONZERO:1:2` | Failed before runtime | Version string was compared to banner including abbreviated Git hash. |
| CHVIS191 log | `artifacts/tests/c11e/e6_g4_smoke18_visual_v6/PROCESS_LOGS/CHALLENGE/001_INVOCATION_001.log` | Preserve | `GODOT_VERSION_AUTHORIZATION_MISMATCH`; no capture. |
| CHVIS191 runtime authorization | old run `.../AUTHORIZATION_REQUEST_001.json` | Preserve | Created before first Godot launch; retain its sidecar. |
| CHVIS192 plan | `4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970` | Prepared | Run `CH192_F1A69E6DDED9204903F32E07DCB8DE43`; binding `48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3`. |
| CHVIS192 controller | `6cda6aefb2a47c9491d64789aa3e007de49d7e6fd4126f9d4c7aca26db0e502d` | Prepared | Separates version `string`, Git `hash` prefix and full executable SHA. |
| CHVIS192 scene | `be9f35033915c5fc6b844cffc028a0003dc5b3ad7479f86b2aefab5f70189516` | Prepared | Exact CHVIS192 scene included directly in candidate argv. |
| CHVIS192 candidates | 18 | Pending | Fresh P13 approval required; zero approved. |
| APPLY V1 | signed value `-2119958528` | Failed read-only gate | UInt32 overflow before writes. |
| APPLY V2 | `CONTROL_PATH_BUDGET_EXCEEDED` | Failed read-only gate | `.json.sha256.tmp` path measured 222 chars; before directory creation/journal/Apply. No V2 Apply. |
| APPLY V4 build | exact package report/sidecars | Built and independently verified | Independent package/source audit 30/30; CHVIS192 identity 12/12; py_compile 4/4; 122 payloads; short control-temp map; 220-char path budget. Target PS5.1 and active passes pending. |
| V4 ValidateOnly | pending | Read-only target gate | Require 125 members, 122 payloads, 32 pins, 2 anchors, all path budgets and zero writes. |
| V4 active Apply pass 1 | pending | Actual first pass | Expect 122 payloads + journal + install receipt. |
| V4 active Apply pass 2 | pending | Idempotence | Expect 0 new, 122 identical, no payload writes. |
| V4 installed-state test | pending | Target audit | Rechecks archive, receipt, journal, all payloads, source/anchor pins and incident evidence. |
| Drill visual full-frame | `DRILLE6FULLFRAME_20261201T213314Z_349D64B4` | PASS | 4,380/4,380 QImages; preserve. |
| Drill audio readback | `DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463` | PASS/operator-approved | Existing WAV evidence only; no new G4 audio processing. |
| Loop source | `LSEQ_DIRECT_CAPTURE` | Approved | Six rows, 3,990 compositions; QImage SmoothTransformation; colorimetry UNDECLARED. |

## Evidence boundary

V1, V2 and V3 did not reach Apply; each stopped in read-only validation before checkout mutation. V3's 35/35 build tests were invalid as an independent anchor oracle because the build test repeated the same wrong 65-character transcription as its manifest; V4 now loads the verified source field and rejects that transcription explicitly. V4 is only build-tested in the current environment. No claim is made for native PS5.1 AST, live ValidateOnly, Apply pass 1, Apply pass 2 or installed-state test until the operator reports those results. `E6_ACCEPTED=0/18`; fresh CHVIS192 P13=0/18; P14 absent; G4 not authorized; G5 not authorized; release authority NONE.
