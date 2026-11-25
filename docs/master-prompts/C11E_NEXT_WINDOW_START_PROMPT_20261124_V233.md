# C11-E Next Window Start Prompt V233

Operator checkpoint, 2026-11-24:
- Attempt5 V5: six SubViewport frame-zero captures; no QImage composites. Authorization SHA `bd635c636de505771c64b069866766e1eebebc63f339bdba0a1cee749ccdb7f2`.
- Attempt5 V6 install: predecessor pins 10/10, six-frame content audit PASS, 23/24 tests. One FileNotFoundError because the test resolves the pinned compositor from PackageRoot and the V6 ZIP omitted that member. Installer stopped before copy. Do not rerun original V6 installer.
- V6 package closure V1 adds the exact pinned compositor (6483 bytes; SHA `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`) as manifest item 16. Destination is identical checkout file; ADD_ONLY skips it. Local tests run against the actual package tree; Windows installer result still pending.

Immediate operator step: extract the closure ZIP to Downloads, verify its SHA sidecar, and run its own PS 5.1 installer. Require `PACKAGE_PAYLOAD=PASS/16`, read-only source audit 6/6 and focused tests 24/24. If install passes, run the installed V6 QImage-only runner once with the specified approvals and fresh consent. Godot must remain 0.

After composition, review all twelve source/composite images. Then proceed to Smoke18 G0/G1. L2/L3/L4 prep do not repeat. C11-C/D4.8 stay immutable; Smoke18 remains gated; `E6_ACCEPTED=0`; release authority NONE.
