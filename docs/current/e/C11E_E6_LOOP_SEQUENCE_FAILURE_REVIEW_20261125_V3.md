# LSEQ Failure Review — V3 — 2026-11-25

## Incident A — runtime parse failure

Run `LSEQFULLTIMEBASEV1_20261124T212607Z_F998EB70`: import exit 0; capture exit 1; GDScript could not infer `source_rgb24` at line 260; 0 source PNG; 0 QImage. Godot 4.7.1 Mono and the Windows GL Compatibility startup reached runtime, so the failure was a GDScript static typing error, not a graphics-driver diagnosis. The script now declares the duplicated `Image` and its data as explicit `Image` / `PackedByteArray`, checks null/empty before access, and is preflighted with a separate non-consuming `--check-only` process before authorization consumption.

## Incident B — package preimage mismatch

LSEQV6 installer package manifest had a malformed 62-character digest for the execution manifest. The real file is 12,539 bytes and SHA `834cf1608d3709ae3492b26a7c43f7fde888804504a0a0c4bd5a9ec0a76ae9e0`. User-supplied baseline `ChallengeEngineV01_STATELESS_CHECKOUT_25112026.zip` is 85,143,015 bytes, SHA `0575704d199e3fe4a1ce917e8521fc649c504565b62bf2c72cf4662196757cbc`. All nine LSEQV8 replacement preimages reconcile exactly against that baseline. The installer validates all SHA strings as 64 lowercase hex before comparing any preimage.

## Incident C — rejected V7 package construction

V7 was not installed. Its manifest had 29 payload entries (9 replacements +20 ADD_ONLY) but the installer expected 28/19 and 32 package members; its root fixture list duplicated two files already present under payload; its receipt/test summary said 9/10 tests; one runbook consent test expected the English token `consent` while the Spanish runbook says `consentimiento`. LSEQV8 corrects these to 29 payload, 9 replacements, 20 ADD_ONLY, 2 root files, 33 total members, and 13 new tests (43–55). The tests explicitly assert these cardinalities and installer strings before package delivery.

## LSEQV8 validation scope

The V8 package has been tested with Python 3.13.5 in the build environment and simulated against an isolated extraction of the exact 25/11/2026 baseline. The simulation verifies all preimages, anchors, ADD_ONLY absences, archive inputs, postimages, receipt/sidecar and preservation of protected files. This is not a Windows PowerShell 5.1 execution; its self-AST check still runs on target Windows before any write. No Godot, QImage, media or Smoke18 acceptance is claimed by this repair.
