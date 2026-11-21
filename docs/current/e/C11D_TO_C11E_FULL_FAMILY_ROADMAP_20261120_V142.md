# C11-D to C11-E Full Family Roadmap — V142 (2026-11-20)

## Current C11-E state
- E4A/E4B/E4C/E5 accepted gates remain historical inputs; C11-C 2.19.12 remains the sole immutable production baseline.
- E6 Loop source closure V2: PASS (116/2/0). L2 V5 one-frame QImage evidence is recorded; `SmoothTransformation` is the accepted operator resampler decision, not a capture authorization.
- L3 V1 technical evidence: PASS (65/65 tests; 9/9 negative controls; PNG/RGB24 identity 2/2; source immutability PASS). L3 visual review remains separately pending.
- L4 selector readiness V1.1 and manifest preparation V1.1 are accepted preparation inputs. The V1.5 launcher failure was parameter binding only and occurred before launcher AST/installer/writes. V1.6 makes Godot identity optional in prepare-only mode.

## Immediate path — L4 six-selector preparation V1.6
1. Keep the V1.6 package ZIP, its sidecar, the V1.6 launcher and its sidecar together outside the active checkout.
2. Execute the one-shot V1.6 launcher from Windows PowerShell 5.1. No Godot executable path or `C11D_GODOT_EXECUTABLE` variable is required for this preparation-only audit.
3. Require launcher and installer native PS5.1 self-AST, exact package/manifest checks, 14 pinned predecessors, `INSTALL_STATUS=PASS_ADD_ONLY` with 24/24 destinations, 134/134 focused tests and the 17/17 read-only audit.
4. On success, record the install/audit receipt and report SHAs and close this L4 preparation gate. Do not rerun L2, L3, selector readiness or manifest preparation.

## Next governed stage — distinct authorization required
Preparation PASS is not capture authorization. Six frame-zero Godot captures and QImage compositions require a separately approved successor policy, exact execution-manifest SHA pins and a separately installed executor overlay. `DRAFT_UNARMED` remains unarmed until those approvals are explicit.

## Hard boundaries
- ZIPs are package/evidence only; never extract over checkout. `GIT_CHECKS=SKIPPED`; commits remain operator-managed; source SHA-256 pins enforced.
- C11-C 2.19.12 frozen manifest SHA-256: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`. D4.8 V2 SHA-256: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`, immutable/BLOCKED.
- Renderer production OFF; successor policy unapproved; execution manifest DRAFT_UNARMED; `E6_ACCEPTED=0`; `RELEASE_AUTHORITY=NONE`. No Godot capture, QImage composition, FFmpeg/FFprobe, audio/mux, dispatch, BatchId, Smoke18 or production media in this preparation gate.

## V1.6 correction
The V1.5 launcher mistakenly declared `GodotExe` mandatory, although the underlying Python auditor's `--godot-exe` option was optional and the auditor safely records a not-probed state. The operator's invocation therefore failed during parameter binding before launcher AST or any checkout write. V1.6 makes Godot optional in both PowerShell layers and omits the CLI option when no path is provided. It preserves the zero-process preparation boundary and adds regression tests.
