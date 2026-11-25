# C11-E Installer Incident Register — V81 — 2026-11-25

| Incident | Failure | Effect | Disposition |
|---|---|---|---|
| LSEQV1 | PowerShell 5.1 native stderr promoted to terminating error | Tests stopped despite Python test process exit 0 | LSEQV2 handled stderr; subsequent test parser issue then corrected |
| LSEQV2 | Test summary parser did not accept actual unittest summary | 37 tests were all `ok`, `Ran 37 tests`, `OK`, exit 0 but installer rejected | LSEQV3 parser fixed; do not repeat accepted tests 1–39 |
| LSEQV3 gate | Absolute parent path joined to ProjectRoot again | New-Item invalid path after all approval input | One-line path correction `$ParentPath = $Parent`; approval later created |
| LSEQV4 | QImage hash had one incorrect hex digit | Preflight stopped before write | LSEQV5 corrected QImage SHA; do not repeat L4 |
| LSEQV6 | One package preimage SHA string had only 62 hex characters | Preimage preflight stopped before write | LSEQV8 rejects every SHA not exactly 64 lowercase hex before preimage checks |
| LSEQV7 candidate | Manifest payload/replacement/add/root/member/test counts disagreed; runbook test token mismatch | Candidate not installed; no checkout effect | LSEQV8 adds 3 package cardinality regressions and uses 29 payload / 9 replace / 20 add / 2 root / 33 total / 13 new tests |

## V8 preventive contract

Before write: self-AST; manifest sidecar; exact package member inventory; SHA format and bytes for all 29 payloads/2 roots; exact 6 protected anchors; 9 exact preimages; 20 absent ADD_ONLY destinations; exact failed-run evidence; auth/marker lineage; policy/manifest/template/runner/GDScript link; Python 3.13.14; tests 43–55 13/13; atomic I/O 6/6; archive/receipt/add-only destination preflight. Then archive, replace/add and verify every postimage. No Git. No media execution. Target Windows PS5.1 result remains operator-side.
