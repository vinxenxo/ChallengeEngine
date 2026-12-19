# C11-E Master Handover — V73 — 19-12-2026

## Objective and active checkout

Complete Smoke18 18/18 through D9 visual materialization, final human visual review, and later separately governed D3/music/audio/mux G5. Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Work only in active checkout; ADD_ONLY overlays; never extract ZIPs over checkout; no Git/HEAD/status/branch checks; commits operator-managed.

## Protected governance

- C11-C freeze SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` remains byte-identical.
- D4.8 R1V V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` remains byte-identical, binding and not superseded.
- D9.10 contract and D-only compositor V3 remain read-only protected pins.
- No Godot, FFmpeg, FFprobe, D3, audio, PCM, mux, G5, dispatch, production renderer, BatchId, release or promotion without separate exact authorization.

## Latest operator evidence

- CHVIS210: PowerShell 5.1 AST PASS; ADD_ONLY 11/11 installed and idempotent; 17/17 tests; protected pins 3/3. Preflight remained policy-candidate-only, not authorized.
- CHVIS211: PowerShell 5.1 AST PASS; installer ValidateOnly PASS 12 missing/0 writes; Apply added 12; second Apply 12/12 identical; 26/26 tests PASS. Adapter `ValidateOnly` and `PrepareOnly` both stopped at `CHVIS209_PLAN_IDENTITY_MISMATCH`. No metadata/media was written and no runtime was invoked.

## CHVIS211 defect and exact root cause

The CHVIS209 plan file SHA-256 is `5dc06fdfb073506dd71795bd604967ddb529526ba1c4ce13c5e60dfadf4553c5`. Its embedded canonical `record_sha256` is `df007c77430033f6ca6736807855da34e2b1123d5fbbe6a060df98d38fc694c2`. CHVIS211 compared the latter to the former even though they are different hash domains. This was a false adapter identity mismatch; the on-disk plan file hash pin itself was correct.

## CHVIS212 — current phase

CHVIS212 is the ADD_ONLY correction. It keeps whole-file `PLAN_SHA` and embedded `PLAN_RECORD_SHA` separate, pins the exact predecessor values above, and includes the exact CHVIS209 plan as a regression fixture. Tests prove: real plan passes; modified content fails the self-hash; a different but self-consistent plan fails the expected identity. No C11-C/D4.8/D9.10/Matrix V5/CHVIS210 authority pin is modified.

Install CHVIS212, verify PS5.1 AST, run its 29 tests, then run adapter `ValidateOnly`. Run `PrepareOnly` only if ValidateOnly succeeds. Stop immediately on any nonzero exit; do not continue to downstream commands after a failed gate.

## Media/authorization blockers remain unchanged

- E4A.6 Movie Maker raw AVI unexpectedly contains PCM S16LE 48 kHz stereo despite disabled audio export; route remains prohibited under CHVIS210 no-PCM proposal. New raw PCM-free Challenge capture mechanism not proven.
- Challenge source_index=2*k remains arithmetic proposal, not adopted.
- Loop colorimetry undeclared. Exact encode/decode/FFprobe argv, process counts, timeouts and concurrency unbound.
- CHVIS210 policy draft/unapproved; D4.8 V2 unchanged. No D9 one-shot, no execution authority.
- Human review `PENDING_0/18`; preserve 306 PNGs, do not repeat G2/G4 or accepted review.

**State:** E6 accepted 0/18; D9 media not authorized; G5 not authorized; release authority NONE.
