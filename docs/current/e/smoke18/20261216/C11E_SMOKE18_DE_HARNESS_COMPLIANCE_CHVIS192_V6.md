# D+E harness compliance — CHVIS192 G4 authorized APPLY V2 corrective installer and active-checkout test

**Date:** 16 December 2026. **Iteration:** `C11E-CHVIS192-G4-AUTHORIZED-APPLY-V2-20261216`. **Status:** `PACKAGE_V5_BUILD_TESTED_TARGET_PS51_AND_ACTIVE_CHECKOUT_PENDING`.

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

## D. V5 transaction contract and independent anchor reconciliation

- ZIP central-directory type bits are converted by preserving the signed Int32 byte pattern; symlink type `0xA000` remains rejected.
- Six control temp paths are explicit, short and same-directory: `.c192ctl_001.tmp`–`.c192ctl_004.tmp`, `.c192_123.tmp`, `.c192_124.tmp`. The same precomputed path variables are checked in preflight and used by writers.
- Every final payload path, payload temp path, control path and control temp path must be <=220 chars; relative payload paths <=200; target paths remain under the exact checkout; all existing ancestors are checked for reparse points.
- 122 payloads have exact archive member, byte count and SHA checks. Existing destination is accepted only if regular, not reparse and byte-identical; divergent collision aborts before the first write.
- ADD_ONLY uses `CreateNew`, `Flush(true)`, temp rehash and no-overwrite same-directory atomic move. Durable journal precedes the first payload mutation.
- Failure rollback removes only exact transaction-owned postimages/temps by size+SHA; divergent or ambiguous objects are preserved; directories are retained.
- Pass 2 verifies the committed receipt, journal SHA/sidecars, identity/state/cardinality and all 122 installed payloads; it must report 0 new / 122 identical and perform no payload writes.

## E. Tests executed in this build environment

- V2 source ZIP: exact archive/member/payload integrity re-read before V5 transformation.
- V5 package ZIP: CRC, exact 125-member set, embedded manifest sidecar and 122 payload hashes/sizes: PASS.
- Independent D4.8 oracle: V5 reconciliation source SHA, `authority_pin_correction.verified_sha256`, protected-anchor path, `source_rebind_verification` expected/actual values, 64-hex format and 12,996-byte identity cross-checked against manifest + installer + installed-state test: PASS. The 65-character `superseded_transcription` is explicitly rejected.
- Path-budget model: every payload destination and same-directory payload temp <=220; all six control temp paths <=220: PASS. Long `.json.sha256.tmp` names are absent from V5.
- Signed ZIP attribute vectors: regular file and directory not blocked; symlink `0xA000` blocked: PASS.
- Existing CHVIS192 version-identity tests: 12/12 PASS.
- Independent V5 archive + D4.8 source-oracle audit: **30/30 PASS**. It independently loads the exact V5 reconciliation JSON, hashes its raw bytes, validates the path/byte count/64-character `verified_sha256`, checks the source-rebind expected/actual fields, rejects the 65-character superseded transcription, and cross-checks the final ZIP, manifest, installer and 21-test installed-state audit.
- CHVIS192 version-identity suite rerun against the final V5 source tree: **12/12 PASS**. Python compile: **4/4 PASS**.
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

Package state: `BUILT_AND_BUILD_TESTED_TARGET_VALIDATION_PENDING`. It is not a target install PASS. `E6_ACCEPTED=0/18`; CHVIS191 remains consumed failure; CHVIS192 pending 18/18 P13 candidates; P14 absent; G4 not authorized; G5 not authorized; release authority NONE. After V5 two passes and audit, perform CHVIS192 version tests + read-only P13 preflight, review 18 candidates, then proceed through fresh P13, independently audited G4 manifest and bound P14. Maintain E6 → E7 Matrix101 → E8 full regression → separate cutover.


## Registro de cierre V4 / activación G4 CHVIS192

**Aplicación V4 en el target:** operador confirma SHA de ZIP/installer/sidecars; `POWERSHELL_51_AST_PARSE=PASS`; package 125/125, payloads 122/122, live pins 32/32, immutable anchors 2/2; `ValidateOnly` sin escrituras. Pass 1 sobre el checkout activo: 122 nuevos, journal durable precommit, CREATE_NEW + flush + atomic move, recibo committed. Pass 2 sobre el mismo checkout: 0 nuevos, 122 idénticos sin escrituras. Tests target: 21/21, 12/12 y P13 read-only PASS.

**D+E profile:** `ACTIVE_CHECKOUT_DIRECT_TWO_PASS`. No clone, no staging copy, no checkout mirror. `ValidateOnly` separada de los dos pases. No se repitió auditoría global aceptada.

**Fresh authority:** el mensaje explícito del operador `ya tenemos el pass verde, tienes aproved para continuar y lanzar smoke18 completo con godot` se aplica al nuevo scope CHVIS192. Los 18 P13 se registran individualmente y quedan ligados al SHA exacto de cada candidate/descriptor/argv. P14 se registra por separado y queda ligado a manifest SHA `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`. La autorización se limita a visual G4; instalación no lanza runtime.

**G4 preflight / execution control:** `--preflight-only` realiza todos los checks de herramientas y fuentes, pero no escribe el marcador one-shot ni llama Godot, QImage ni FFmpeg. `--execute` repite las mismas condiciones y solo después crea el marcador de un solo uso, ejecuta Challenge→Loop→Drill con concurrency 1 y STOP_FIRST_FAILURE. Cualquier error posterior consume el one-shot y prohíbe reintentar el mismo run.

**Scope y prohibiciones:** 18 filas, 18 procesos Godot windowed, 3.990 Loop LSEQ directo QImage SmoothTransformation, 4.380 Drill por FFmpeg video-only RGB24 stdout pipe + QImage, 8.370 composiciones, 306 PNG review. Nada de audio decode/generation/playback, WAV mutation, D3, FFprobe, mux/encode, dispatch, G5 o release. E6 no se acepta automáticamente; necesita revisión visual humana.


## H. New iteration — authorized bundle APPLY V1 failure and V2 correction (16-Dec-2026)

**Baseline evidence:** operator-supplied snapshot `ChallengeEngineV01_STATELESS_AI_WORK_20261214_210514_941_25490e5e.zip`, SHA `8705c58e606e418c34b697615cea3db0e8078fd9b7ed1e61503f64f4fc51c396`, 72,255,294 bytes; receipt status `PASS_AI_WORK_SNAPSHOT_CREATED_AND_ARCHIVE_REHASHED`; 29,973 files included, 216 path omissions, representative media only. Snapshot was materialized read-only. D+E harness manifest SHA `71b18845426009eaeb07ad2360b1bd4ecedcb68d86fecd76b0d980bcceefbc0e`; 13 base files enumerated; required 00/contract/01–08 read; Smoke18 execution extension V3 read for its failure/stop policy. No Git. No clone or full-checkout copy.

**V1 active-checkout attempt:** operator confirmed ZIP SHA `3be97c4af19320d61341f721e56edf1b0f2bda280f8a572aede0798b1dde13cb` and installer SHA `2683671d396ed4dc2d2c7d7e62073281838bf4fa66d6119170ec01e63fe35090`, including sidecars. Native PS5.1 parser accepted the installer because execution reached line 319. Both `-ValidateOnly` and attempted `-Apply` threw `P13_APPROVAL_PAYLOAD_HASH_MISMATCH: 001`. Source inspection proves this occurs before source pin completion, destination planning, transaction journal creation, directory creation, temp creation or payload writes. No V1 receipt/journal/runtime. Do not call either invocation a pass.

**Root cause:** ZIP payload map keys derive directly from manifest `RelativePath` with `/`; V1 manually constructed the lookup key with `\`. Exact read-only verification against the ZIP found 18/18 P13 approval records, 18/18 payload SHA values, 18/18 sidecar content and 18/18 sidecar SHA values match their register and G4-manifest pins. Data is intact; the key normalization was defective.

**False PASS command guard:** `$ValidateOutput = @(& $Installer -ValidateOnly)` threw before assignment. PowerShell left the old variable value (V4 output) intact, and the next condition read it. New instructions initialize an empty array, capture exception explicitly and stop before checking an expected marker. This follows DH-019/DH-025: no dependent command after a failed step, and no unrelated/stale PASS marker.

**Corrective V2 package:** forward-slash key construction; register approval leaf validation; G4 manifest approval path/SHA/sidecar cross-check; distinct missing/hash/sidecar error codes; updated package test; dedicated installer-source regression test; V51/V45/V37/V277 continuity documents; V171 roadmap; V6 phase/evidence/compliance; G4 plan V2 and explicit incident RCA. P13/P14/runner/final G4 manifest bytes are not changed. The one-shot remains unconsumed.

### V2 local verification (build host only)

Target Windows PowerShell 5.1 AST, active-checkout V2 ValidateOnly, active-checkout Apply pass 1/2, collision negative control, failure-injected rollback, installed-state tests and G4 preflight are **NOT_RUN / PENDING** until the operator's Windows run. Local Python tests validate package bytes, manifest inventory, approval path normalization data model, all 18 approval/register/manifest/sidecar cross-links, installer-source contract and documentation state. Local validation is not target runtime evidence.

### Active checkout re-entry contract

The only permitted next package is the exact V2 ZIP + V2 installer pair. `-ValidateOnly` must emit the exact no-write status in its own current invocation. Then pass 1 and pass 2 run directly on the active checkout with the same exact pair. After install, run the 17-test package suite, the external installer-source regression test and the read-only G4 `--preflight-only`. The approved CHVIS192 `--execute` is still one-shot, STOP_FIRST_FAILURE and no retry; it is strictly downstream of these passes.

**Disposition:** `V1=FAILED_CLOSED_BEFORE_TRANSACTION`; `V2=BUILT_LOCALLY_TESTED_TARGET_PENDING`; `P13=18/18`; `P14=BOUND`; `G4_AUTHORIZED_NOT_STARTED`; `E6_ACCEPTED=0/18`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. C11-C/D4.8 anchors, core audio/timeline/RNG/seeds, WAV sources and CHVIS191 failure evidence remain unchanged.
