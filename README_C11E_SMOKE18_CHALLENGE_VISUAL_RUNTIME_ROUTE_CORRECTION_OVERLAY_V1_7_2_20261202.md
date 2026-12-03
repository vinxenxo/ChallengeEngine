# C11-E Smoke18 Challenge visual route correction overlay V1.7.2 — 2026-12-02

## Purpose

This is a narrow correction to the V1.7.1 PREPARE_ONLY helper's source-pin argument ordering. It does not redesign the renderer, consumer, geometry or policy and does not authorize runtime.

## Diagnosed V1.7.1 failure

V1.7.1 direct installation and external audit passed; 31 tests passed. Its helper failed before its internal marker/output writes because three call sites passed `(path, bytes, SHA)` tuples to `verify_file(root, path, SHA, bytes)` without swapping the final two fields. The D1.1 error printed actual 2260 bytes and the SHA string as expected bytes. The latest snapshot independently matches all 16 route source pins. Do not edit D1.1, relax hashes or rerun V1.7.1; its external helper guard is consumed.

## V1.7.2 package contents

- One corrected static helper using a canonical adapter for both source-pin groups and both pre/post checks.
- 33 focused unit tests, including two new regression tests for field order and fail-closed size/SHA drift.
- An unchanged copy of the draft policy at a version-unique path.
- Roadmap V177, Authority V259, Doc Index V190, Ledger V68, Gap Matrix V14, Status Delta V5, route design V2, field reconciliation V3, incident diagnosis V1, source evidence copies, Master Prompt V33 and Next Window Prompt V265.
- Its own direct ADD_ONLY installer and an external PowerShell 5.1 orchestration/audit runner.

## Install and run

1. Copy the ZIP, ZIP sidecar, direct installer, installer sidecar and audit runner to `Downloads`. Do not extract the ZIP into the checkout.
2. Inspect the archive and installer SHA values in this handoff. Run the runner in native Windows PowerShell 5.1 as `AUDIT_INSTALL_AND_RUN_C11E_CHVIS172_PREPARE_ONLY_V1_20261202.ps1 -Apply -RunHelper` only when ready to apply the direct ADD_ONLY overlay. It performs read-only Verify first; Apply is performed only because `-Apply` was explicitly supplied.
3. The runner audits the install plan/receipt and postimages, runs 33 unit tests once, and invokes the new helper once. It writes external guards/logs under `Downloads\CE1_DIRECT_INSTALL_RECEIPTS`.
4. If any one-shot guard is created and its stage fails, preserve the logs and stop. Never rerun that stage in place. V1.7.1 must not be rerun.

## Expected technical boundary

If it passes, the helper status is `PASS_STATIC_ROUTE_GAP_RECONCILED_EXECUTION_HELD`; runtime remains `BLOCKED_NOT_EXECUTABLE`. The new helper writes only a static plan/report/receipt and its V2 marker. It invokes no Godot, QImage, renderer, MovieWriter, FFmpeg, FFprobe, audio, mux, encode, media or dispatch.

Global authority remains `E6_ACCEPTED=0/18`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, `release_authority=NONE`. C11-C freeze and D4.8 V2 remain immutable.
