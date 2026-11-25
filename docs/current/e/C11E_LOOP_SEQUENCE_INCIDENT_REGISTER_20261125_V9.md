# C11-E Loop Sequence Incident Register — V9 — 2026-11-25

## Resolved runtime incident

The 24 Nov run `LSEQFULLTIMEBASEV1_20261124T212607Z_F998EB70` passed import but failed GDScript parse at `source_rgb24` type inference; zero frames were produced. Its one-shot authorization was consumed and archived; never reuse.

LSEQV8 installer was repaired for two malformed embedded 62-character SHA literals, with package self-pins/manifest/sidecar refreshed. Windows PowerShell 5.1 AST passed; package 29 payload/2 root/33 members; six anchors; 9/9 preimages; 20 ADD_ONLY destinations; 13/13 new regressions; 6/6 atomic I/O; full destination preflight; install PASS (9 replacements, 20 additions, archive 12, receipt PASS). No Godot ran during installation.

New exact approvals were created for policy SHA `cca01ed86870badca9b4ea5e7c5fd00953a5257f87e002bae3a07b9e67a948b9` and manifest SHA `8e5fe1e36eb4ca7085885c8537d85282cb7353cb82fe09efae08401db3865cc4`. New one-shot auth SHA `69ea855b0205aec33b0e3f6601ab31cf1b406d228846b473c080903608776650` was consumed by the successful 25 Nov run.

## Successful full-timebase run

`LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF`: import exit 0; GDScript `--check-only` exit 0; capture exit 0; 6/6 selectors; 3,990 source PNG + 3,990 QImage composites; 3 Godot processes; no failure; temp project cleanup PASS. Report SHA `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`; receipt SHA `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`.

Operator confirms full-sequence visual review PASS 6/6. Do not rerun LSEQ or request another full visual review.

## Evidence limitation / residuals

Uploaded evidence intentionally omits 2GB `source` and `composited` folders. Metadata-only exporter V1 copies no PNGs and reconciles six selector receipts, manifests, per-frame RGB24 hashes/byte counts, PTS/order, metadata and PNG existence. Its compact output ZIP is required for independent evidence linkage.

Source Closure V2 remains historical 116 PASS / 2 PENDING / 0 FAIL. Do not mutate it. Source colorimetry remains UNDECLARED; no BT.709 assumption or color transform. The synthetic resampler gate remains distinct and pending; operator approval of actual sequences does not rewrite that separate preview decision. LSEQ is PNG-only and not Smoke18 A/V acceptance.
