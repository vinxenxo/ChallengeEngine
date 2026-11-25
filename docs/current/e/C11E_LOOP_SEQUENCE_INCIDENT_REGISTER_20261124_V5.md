# C11-E Loop Full-Timebase Incident Register — V5 — 2026-11-24

## LSEQV4 installer failure — observed

User-side output: PowerShell 5.1 AST PASS; package payload 12/12; package root 2/2; then `QIMAGE:SHA256_MISMATCH`. The installer stopped before destination preflight and before the first checkout write. No rollback or checkout recovery is needed for this failed attempt.

## Root cause — exact bytes

V4 `I.ps1` expected `850054e6212f7e6f59be5558ec194df3d1a1ca69acb343c53b76803b007721e1`; the canonical QImage module is 6,483 bytes and SHA `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`. Only one hexadecimal character differs (`8` versus `0`) immediately after `...555`. Canonical digest agrees across the baseline archive, runner, tests, manifest, authority docs and the prior L4OK V3 installer; the operator's L4OK V3 reported `QIMAGE_MODULE_PIN=PASS`.

## Additional V4 latent defects found by static inspection before V5 was offered

1. V4 `Replace-Exact` called `[IO.File]::Replace($temp, $Destination, $null)`. This did not cause the observed QImage failure because execution never reached replacement, but it leaves the replacement path without a real backup file and is incompatible with the required safe PS 5.1 replacement contract.
2. V4 omitted two files read by the test module's `setUpClass`: `CaptureLoopFullSequence.gd` and `C11E_E6_LOOP_FULL_TIMEBASE_EXECUTION_AUTHORIZATION_TEMPLATE_V1.json`. The test fixture references those under the package payload tree. Without them, the focused test stage would fail before executing the targeted test methods.

These were latent package defects found in pre-release review; they must not be misreported as additional operator-observed failures.

## Runner V1 failure

The first sequence-runner invocation stopped before `verify_authorization()`, output-root creation, one-shot marker creation or Godot/QImage with `KeyError:'capture_script_sha256'`. Cause: manifest schema nests the capture object as `capture_script.sha256/bytes`; runner V1 accessed flat, nonexistent keys. The corrected runner uses the nested object; test 40 exercises its resolver.

## LSEQV5 repair contract

- Correct the installer QImage pin to the canonical 6,483-byte module SHA.
- Use a unique non-null sibling backup in `[IO.File]::Replace`; verify replacement postimage and archived preimage before deleting the swap backup.
- Include the capture GDScript and unarmed authorization template as package-only root fixtures. Hash-check them; never copy either fixture into the checkout.
- Run only tests 40–42: (40) nested capture manifest resolution; (41) installer QImage digest/size equals runner constants; (42) non-null `File.Replace` backup and atomic-preflight contract. The accepted 39 tests and L4 review are not repeated.
- Execute a six-check disposable atomic-I/O probe under `%TEMP%` before the first checkout write.
- Preserve exact four V3 preimages and old authorization/sidecar before replacements; add the eight current authority/incident/roadmap/runbook/master/continuation/first/next-window docs; write a distinct V5 repair receipt.

Build-host result: tests 40–42 PASS (3/3); ZIP CRC/member/hash checks PASS. PowerShell 5.1 AST, package install, preflight and postimages remain pending the operator's Windows run. Do not infer Windows success.

## Authorization disposition

Old one-shot auth SHA `f9758af2554b5d7e2abe805e81004c2c7f5302cf49a44d68cd9180a797071656` approves prior policy `4ad700c07ac6061b9ceff329cf30fb9ad88b843d98ee319bc2d3d33ccbb7d231` and manifest `c25c2b46e189ead5dd96f8f851e3725b0270b108468fd5dbeee0395c4114a60f`. It was created successfully but remained unconsumed because runner V1 stopped before verification/consumption. V4 failed before any archive/write. V5 verifies exact bytes/sidecar and no consumed marker, archives it, removes the active stale authorization only after the archive is verified, and requires fresh approvals after the new policy/manifest pins are installed. Do not reuse the old auth.

## Current state and next step

L4 frame-zero human review is closed 6/6. Full-timebase Loop output is not closed. Current active step is V5 installer only. After V5 PASS, renew exact-hash approval once, run the full-timebase runner once, then inspect actual logs/receipts/PNG/PTS/hash lineage and full-sequence review. Do not repeat L4 or tests 1–39. Smoke18 remains 18 rows (6/6/6), matrix not frozen, E6 accepted 0, renderer/dispatch/media OFF and release authority NONE.
