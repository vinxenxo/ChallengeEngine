# Next Window Start Prompt V226 — 2026-11-23

Resume from `C11E_MASTER_HANDOVER_20261123_V26.md`. Active checkout is authoritative; never overlay a snapshot. The original Attempt 5 installer was stopped before payload copy by an inappropriate raw SHA pin on mutable `godot_capture.stdout.log`; no Attempt 5 payload or authorization was created. Do not rerun that package. Install the consolidated `C11E_E6_L4_ATTEMPT5_FINAL_CONSOLIDATED_V2_20261123.zip` once. It must pass 17 immutable SHA pins, 8 semantic runtime-evidence checks, 9 frozen C11-C pins and 33 focused tests, then report ADD_ONLY. If installed, run its one-shot Attempt 5 runner; acknowledge Attempt 4 namespace guard, identity `Vicente`, approve exact Policy V4 and Manifest V4 hashes, and provide fresh Attempt 5 frame-zero consent. On any runtime failure preserve evidence; no retry. On six captures + six QImages PASS, human-review all twelve images. Then G0/G1 Loop, G2 Challenge, G3 Drill, G4 separate Smoke18 authority, G5 qualification. `E6_ACCEPTED=0`; Smoke18 is not authorized. No Git checks.


## Update 2026-11-24 — Attempt 5 Final Consolidated V3

Use only C11E_E6_L4_ATTEMPT5_FINAL_CONSOLIDATED_V3_20261124.zip. V2 stalled after RUNTIME_EVIDENCE_CONTRACT because installer synchronously drained stdout before stderr; no copy or authorization occurred. V3 concurrently drains both streams and bounds tests at 120s. Do not repeat accepted L2/L3/Attempt2/3/4 checks. First validate installer ADD_ONLY pass; then use Attempt 5 runner only with exact V4 approvals and fresh consent.

## Update 2026-11-24 — Attempt 5 pre-Godot harness pin correction

**Observed:** Attempt 5 V3 installation passed 38/38, PS 5.1 AST, runtime and ADD_ONLY (31/31). The first runner invocation rejected the fresh-consent token because it was entered with a leading space. The second invocation accepted the exact Policy V4 hash, Manifest V4 hash and fresh consent, then stopped in adapter preflight before the authorization-record builder or Godot launch.

**Root cause:** The installed `CaptureLoopSelectorsAttempt5.gd` is 16,278 bytes with SHA-256 `80e03f99f98bb8a4f14a1800dcf05bcf7b523df4a87f01c0b62e1b076c787c1e`. Attempt 5 adapter V1/V3 incorrectly pinned that same file as `c70cf6106bd53af76aca4695b2e11ada8dec7971e7e4f3735afbb53bea5b05d6`. The file itself is unchanged; the adapter constant is wrong. This was a deterministic package self-pin defect missed by the earlier tests.

**Correction overlay:** Adds a separate V2 runner and adapter in new ADD_ONLY paths. The corrected adapter pins the exact on-disk harness SHA and reorders deterministic preflight so executor module pinning and in-memory patching complete before the authorization record is written. V4 policy and manifest bytes remain unchanged because the execution scope and namespace remain unchanged. The new runner nevertheless requires a new fresh-consent token; previous inputs are not treated as a durable authorization.

**No execution occurred:** The adapter's `verify_preflight()` failed before `build_auth_record()` and before `executor.run()`. No Attempt 5 execution authorization record, Godot launch, capture, QImage, or output root was created by this failure. The exact Policy V4/Manifest V4 approval strings were accepted by the runner in the console, but no durable authorization was generated.

**QA guard:** The new focused suite directly computes the hash of the predecessor GDScript and compares it to `CAPTURE_SHA`, tests the byte count, and verifies that static executor patching precedes authorization creation. The installer verifies the installed predecessor GDScript against the same SHA before adding anything.

Frozen C11-C manifest `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` remain immutable. `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. `E6_ACCEPTED=0`; `release_authority=NONE`; Smoke18 full rendering remains unauthorized.

Use `C11E_E6_L4_ATTEMPT5_PIN_CORRECTION_V2_20261124.zip` only. New adapter's harness SHA is tested against exact predecessor bytes. Do not rerun L2/L3/prep/Attempt3/4/installer V3 tests. First install add-only, then new runner with correction-specific acknowledgement, V4 exact approvals and fresh consent.


## Attempt 5 Pin Correction V3 — PowerShell byte-pin fix (2026-11-24)

The Pin Correction V2 installer stopped before payload copy with `PREDECESSOR_BYTES_MISMATCH:release\C11C_FREEZE_PACKAGE_MANIFEST.json`. Forensics identified an installer implementation defect: `Assert-Pin` declared `[Nullable[long]]$Bytes` and compared `$Bytes.Value`. PowerShell boxes populated Nullable values as their underlying value type, so `.Value` access did not reliably yield the expected numeric length. This false mismatch occurred before SHA-256 validation and before any ADD_ONLY copy.

V3 changes the optional byte-count parameter to `[long]$Bytes=-1`; `-1` means no byte-count predicate, otherwise the comparison is direct numeric `Length -ne $Bytes`. The frozen manifest remains strictly pinned to 796318 bytes and SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`. D4.8 V2 remains unchanged. New tests forbid Nullable byte pins and require a direct Int64 comparison. No Git checks; operator-managed commits.

Attempt 5 execution has not started. The correction installer V2 failure performed no copy. Attempt 5 runner previously stopped during static preflight at the corrected GDScript SHA check before authorization creation and before Godot. New V3 adapter/runner target paths are ADD_ONLY and must be installed before execution.
