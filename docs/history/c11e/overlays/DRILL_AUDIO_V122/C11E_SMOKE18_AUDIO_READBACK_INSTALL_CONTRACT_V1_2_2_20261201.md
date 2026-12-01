# Smoke18 Audio Readback Direct Install Contract V1.2.2 — 2026-12-01

## Exact machine contract

Manifest `installation_contract.schema` must equal `C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_2`. The versioned direct installer enforces that exact value; it does not accept a generic or legacy schema alias. It also checks the active root, target profile, exact-root requirement, receipt-plus-sidecar requirement, preflight write boundary and required counts.

## Target and operation

Only `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` is permitted. Operation is ADD_ONLY over fifteen declared payload destinations. The ZIP is opened and member content streamed directly to its declared targets after receipt-bound approval; no ZIP payload extraction occurs.

## Mandatory prohibitions

- Full checkout copy, clone, mirror, staging checkout, recursive project copy and `robocopy` are forbidden.
- No Git/HEAD/status/branch checks.
- No overwrite or replace. Every destination must be absent at Verify and immediately before Apply. A collision stops the operation.
- Temp write paths including `.GUID.tmp` must remain at or below 220 characters.
- Verify is read-only against the checkout and writes only an external preflight receipt and sidecar.
- Apply requires a separate exact token bound to archive SHA, active root and preflight receipt SHA.
- Rollback requires a separate receipt-bound token and removes only exact postimages owned by that run.

## Exact Apply token template

`AUTHORIZE_C11E_SMOKE18_DRILL_AUDIO_READBACK_DIRECT_ACTIVE_ADD_ONLY_V1_2_2|<archive_sha256>|C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS|<preflight_receipt_sha256>`

## Package contents

The ZIP includes this contract in Markdown and JSON, authority V248, roadmap V166, index V179, ledger V57, gap matrix V3, audio readback contract V3, compliance record, README, first/master/next prompts, corrected readback script v1.2.1, its 14-test suite, and this versioned installer.

Native PowerShell 5.1 AST is mandatory. This contract does not grant audio playback or generation, media creation, mux, encode, dispatch, batch ID or release. `release_authority=NONE`.
