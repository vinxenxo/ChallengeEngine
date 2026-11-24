# C11-E E6 Smoke18 Evidence Ledger — V2 — 2026-11-23

| Area | Evidence / state | Qualification |
|---|---|---|
| L2 V5 | Receipt `192182958c08bf5c00b4756181481ebfea974eea06f9fe88af3cd9597e0fd340` | Technical PASS; one 720x1280 RGB24 composition; visual review/resampler decision is separate |
| L3 | Receipt `da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52` | 65/65 PASS; nine negative controls rejected as expected |
| L4 Attempt 2 prep | Report `bece95c6e12ebb3f482d58dda6d3c52c82b0c88f64e1554702db3c11a1062958`; receipt `4de40f95a0eaa98a23ed5f64da10997a83086031f78f91f7102540fd077c9c5e` | 17/17; 6 selectors; source pins 30+20; closure 49 |
| L4 Attempt 2 auth | `f8c1f2e0932f38072a0fe09be035125cd5db5203e11cfd93d91a6e906b1769e7` | Created; execution attempted; retain as historical authorization, do not reuse |
| L4 Attempt 2 capture | `GODOT_CAPTURE_TIMEOUT_AFTER_180S` | Failed before QImage; capture was launched `--headless`; no selector outputs accepted |
| L4 Attempt 3 | Add-only live renderer overlay prepared | Await installation, fresh authorization and one bounded capture |
| Loop rows 6 | Six evidence reuse candidates | None accepted by Smoke18; require G0/G1 and per-row receipts |
| Challenge rows 6 | Five fresh A/V groups + one conditional CH004 reuse candidate; A/B/C nested probes | Candidate only; CH004 not accepted |
| Drill rows 6 | Six reuse candidate receipts | Candidate only; requalify all six row identities |

Smoke18 matrix remains draft/unfrozen, with 18 top-level candidate rows, 13 historical reuse candidates and five fresh Challenge A/V groups. CH003 excluded from current sample due duplicate seed; CH008/009 held on 11s/12s duration conflict. `E6_ACCEPTED=0`.

Evidence gates remain G0 lineage reconciliation, G1 D-owned Loop consumer, G2 Challenge readback, G3 Drill readback, G4 matrix freeze + separate Smoke18 policy/manifest/approvals, G5 bounded visual/A/V execution. L4 Attempt 3 does not authorize Smoke18. C11-C and D4.8 V2 are immutable; release authority NONE.
