# D+E harness compliance — CHVIS192 APPLY V4 unified installer and active-checkout test

**Date:** 15 December 2026. **Iteration:** `C11E-CHVIS192-APPLY-V4-20261215`. **Status:** `PACKAGE_V4_BUILD_TESTED_TARGET_PS51_AND_ACTIVE_CHECKOUT_PENDING`.

## A. Mandatory process gate

The D+E Baseline Engineering Harness is `ACTIVE_PROCESS_GATE`, not an automatic CI/pre-commit hook. This build follows the applicable PowerShell, overlay, hash/path/evidence, testing/runtime and incident requirements; compliance record is explicit and target-host evidence remains pending.

Harness identity retained from the verified baseline record: manifest SHA `71b18845426009eaeb07ad2360b1bd4ecedcb68d86fecd76ac7b0d980bcceefbc0e`; 13 files (12 declared content + manifest); 12/12 content hashes + self-hash PASS. Required sections: `00_START_HERE`, contract, mandatory iteration gate, PS5.1 rules, overlay/installer standard, hash/path/evidence rules, code/testing/runtime governance, incident lessons, 07 compliance template, 08 overlay template and manifest. Relevant incident discipline includes durable evidence, no false PASS after failure, native PS5.1 AST and exact owned-postimage rollback.

## B. Baseline, mission and immutable scope

Active implementation checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Snapshot is context only; never extract to checkout. No Git, clone, full checkout mirror or staging checkout. Operator explicitly requires both installer Apply passes directly against the active checkout, as in branch C.

C11-C freeze anchor `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 policy anchor `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` are preflight pinned and not package destinations. `AGENTS.md` and `.continue/rules/CONTINUE.md` are not pins. No C11-C, D4.8, audio core, timeline, RNG, canonical-seed or WAV modification.

## C. Defects and root causes

1. APPLY V1: signed Int32 `ExternalAttributes=-2119958528` direct UInt32 cast overflow; stopped before writes.
2. APPLY V2: the first fix was correct, but temporary path was formed by appending `.tmp` to the full journal sidecar (`.json.sha256.tmp`), producing 222 characters. The 220-character gate correctly rejected it. Failure occurred in read-only preflight before directory creation/journal/payload writes. No V2 Apply occurred.
3. APPLY V3: its read-only preflight stopped at `PROTECTED_ANCHOR_PIN_IDENTITY_INVALID`. Its manifest and build test both copied the 65-character historical `superseded_transcription` field rather than the 64-character `verified_sha256`. Therefore the V3 35/35 build tests were internally self-consistent but not independent against the authoritative reconciliation source. No V3 Apply or checkout write occurred. The D4.8 source value is now read from the V5 reconciliation JSON, cross-checked to both protected-anchor rows, and validated for 64 lowercase hex characters / 12,996 bytes.

## D. V4 transaction contract and independent anchor reconciliation

- ZIP central-directory type bits are converted by preserving the signed Int32 byte pattern; symlink type `0xA000` remains rejected.
- Six control temp paths are explicit, short and same-directory: `.c192ctl_001.tmp`–`.c192ctl_004.tmp`, `.c192_123.tmp`, `.c192_124.tmp`. The same precomputed path variables are checked in preflight and used by writers.
- Every final payload path, payload temp path, control path and control temp path must be <=220 chars; relative payload paths <=200; target paths remain under the exact checkout; all existing ancestors are checked for reparse points.
- 122 payloads have exact archive member, byte count and SHA checks. Existing destination is accepted only if regular, not reparse and byte-identical; divergent collision aborts before the first write.
- ADD_ONLY uses `CreateNew`, `Flush(true)`, temp rehash and no-overwrite same-directory atomic move. Durable journal precedes the first payload mutation.
- Failure rollback removes only exact transaction-owned postimages/temps by size+SHA; divergent or ambiguous objects are preserved; directories are retained.
- Pass 2 verifies the committed receipt, journal SHA/sidecars, identity/state/cardinality and all 122 installed payloads; it must report 0 new / 122 identical and perform no payload writes.

## E. Tests executed in this build environment

- V2 source ZIP: exact archive/member/payload integrity re-read before V4 transformation.
- V4 package ZIP: CRC, exact 125-member set, embedded manifest sidecar and 122 payload hashes/sizes: PASS.
- Independent D4.8 oracle: V5 reconciliation source SHA, `authority_pin_correction.verified_sha256`, protected-anchor path, `source_rebind_verification` expected/actual values, 64-hex format and 12,996-byte identity cross-checked against manifest + installer + installed-state test: PASS. The 65-character `superseded_transcription` is explicitly rejected.
- Path-budget model: every payload destination and same-directory payload temp <=220; all six control temp paths <=220: PASS. Long `.json.sha256.tmp` names are absent from V4.
- Signed ZIP attribute vectors: regular file and directory not blocked; symlink `0xA000` blocked: PASS.
- Existing CHVIS192 version-identity tests: 12/12 PASS.
- Independent V4 archive + D4.8 source-oracle audit: **30/30 PASS**. It independently loads the exact V5 reconciliation JSON, hashes its raw bytes, validates the path/byte count/64-character `verified_sha256`, checks the source-rebind expected/actual fields, rejects the 65-character superseded transcription, and cross-checks the final ZIP, manifest, installer and 21-test installed-state audit.
- CHVIS192 version-identity suite rerun against the final V4 source tree: **12/12 PASS**. Python compile: **4/4 PASS**.
- Target installed-state suite: 21 tests included; not executed because it requires the actual active-checkout install receipt, journal and 122 postimages.
- Native Windows PowerShell 5.1 AST: NOT RUN in build host.
- Active-checkout `-ValidateOnly`, Apply pass 1, Apply pass 2 and installed-state audit: PENDING operator Windows result.
- No Godot/GDScript runtime, QImage, FFmpeg, FFprobe, audio, mux, encode or media work.

## F. Active checkout operator evidence — not prefilled

| Gate | State |
|---|---|
| ZIP/installer external SHA sidecars | PENDING operator verification |
| Native PS5.1 AST + `-ValidateOnly` | PENDING |
| Active checkout Apply pass 1 | PENDING |
| Active checkout Apply pass 2 | PENDING |
| Installed-state audit | PENDING |
| CHVIS192 version identity suite on target | PENDING |
| Read-only P13 preflight | PENDING |
| Fresh P13 approval | NOT CREATED |
| Fresh P14 / G4 authorization | NOT CREATED |

## G. Disposition and next gate

Package state: `BUILT_AND_BUILD_TESTED_TARGET_VALIDATION_PENDING`. It is not a target install PASS. `E6_ACCEPTED=0/18`; CHVIS191 remains consumed failure; CHVIS192 pending 18/18 P13 candidates; P14 absent; G4 not authorized; G5 not authorized; release authority NONE. After V4 two passes and audit, perform CHVIS192 version tests + read-only P13 preflight, review 18 candidates, then proceed through fresh P13, independently audited G4 manifest and bound P14. Maintain E6 → E7 Matrix101 → E8 full regression → separate cutover.
