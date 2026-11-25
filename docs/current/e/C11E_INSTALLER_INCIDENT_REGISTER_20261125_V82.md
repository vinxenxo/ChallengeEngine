# C11-E Installer Incident Register — V82 — 2026-11-25

## LSEQV8 repair and successful installation

LSEQV8 contained two identical malformed 62-character manifest SHA literals in its installer (authorization scope check and archive preimage map). The active authorization/manifest were correct. A TEMP-only repair corrected exactly two occurrences, refreshed the installer root-file self-pin and package manifest/sidecar, and ran the existing installer. Windows PS5.1 AST PASS; 29 payload/2 root/33 members; protected anchors 6/6; preimages 9/9; ADD_ONLY 20/20; consumed authorization/evidence lineage PASS; tests 43–55 13/13; atomic I/O 6/6; destination preflight PASS; 9 replacements + 20 additions; archive 12; receipt PASS. Checkout was not touched by the repair helper; installer source mutation remained none outside its declared add/replace payload.

## LSEQ runtime outcome

The successor authorization passed exact policy/manifest hashes and was consumed once. Godot import, GDScript parse-only and capture exited 0; all six selectors and 3,990 source + 3,990 QImage PNG frames completed. Preserve report/receipt/log hashes in current authority and evidence ledger. Do not repeat accepted tests or the capture.

## Preventive installer contract

The next overlay must validate SHA width and value for every manifest field; exact package member/root/payload counts; every replacement preimage and absent ADD_ONLY target; all protected anchors; evidence and archive/receipt destinations; PowerShell 5.1 AST; Python 3.13.14 focused tests; and all postimages. Run tests before first project write. No Git. No media execution in a documentation/evidence-export installer.
