# Next-window start prompt — Smoke18 LSEQ source and editorial windows V5.1

Continue from the active checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`, the V4 accepted operator evidence and the newly supplied baseline snapshot. The snapshot is reference-only, not a complete checkout/media mirror. Never extract it over the checkout.

V4 terminal run `SMOKE18VISUALEDITMUSICV4_20261208T221917Z_7F09D631` passed. It established R1V music rows L01–L05 and separate L06 native WAV lineage/identity 2/2, plus six LSEQ manifest and seven font/D-policy pins.

V5 attempt `SMOKE18LSEQEDITORIALV5_20261209T153405Z_3AFED837` failed closed before installation because PowerShell 5.1 treated Python unittest's intentional stderr progress as terminating under global `ErrorActionPreference=Stop`. This was a process-capture defect, not a failing test. No documents were committed (`documentation_committed=false`, `added=0`). V5.1 fixes the capture preference locally and records the incident.

Run V5.1 only after SHA sidecar validation and extraction into a fresh Downloads folder. One-shot entry:

`scripts\RUN_SMOKE18_LSEQ_SOURCE_AND_EDITORIAL_WINDOW_V5_1.cmd`

Expected package suite: 42 focused tests plus two self-checks. The runner must write the entire merged stdout/stderr test log and show the final unittest summary and process exit code. Do not treat stderr text by itself as failure; the child process exit code is authoritative.

After package tests:

1. Verify the base harness, two protected anchors, V4 15 ADD_ONLY postimages and V4 install receipt.
2. Add 18 V5.1 documents ADD_ONLY (the original 17 V5 destinations plus the V5 stderr-capture incident record).
3. Rehash six ordered LSEQ source manifests and check all 3,990 PNG paths, signature/IHDR and required chunk framing without reading IDAT or decoding pixels.
4. Rehash 14 D/editorial/bridge/font/region-policy source pins pre/post.
5. Run the existing D9.11 field-window contract tests.

Keep field ownership `HOLD_UNCHANGED`, the field-window policy `PROPOSED_NOT_APPROVED`, and renderer/binder off. No Godot, QImage, pixel decode, text draw, audio processing, FFmpeg/FFprobe, mux, dispatch, G4/G5 or release promotion.

Governance remains `E6_ACCEPTED=0/18`, `Matrix_V4=CANDIDATE_NOT_FROZEN`, `G3b=NOT_COMPLETE`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, `release_authority=NONE`. Do not repeat V4 music/source audits or previously accepted Challenge/Drill evidence.
