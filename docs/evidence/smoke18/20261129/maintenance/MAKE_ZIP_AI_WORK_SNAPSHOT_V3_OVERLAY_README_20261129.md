# C11-E Smoke18 — Make_zip AI Work Snapshot V3 media-sample overlay

**Package:** `C11E_SMOKE18_MAKEZIP_V3_MEDIA_SAMPLE_OVERLAY_20261129.zip`  
**Purpose:** reduce the AI Work snapshot from the observed 2.52 GB V2 output to a bounded, reviewable snapshot while preserving source/evidence text and scoped media hashes.

## Apply

1. Verify the overlay ZIP with its adjacent `.sha256` sidecar.
2. Extract it directly at the root of `ChallengeEngineV01_STATELESS`. Do not extract into a subfolder.
3. The only intentional replacement is `tools/maintenance/Make_zip.ps1`, whose current expected SHA-256 is `1bdc5fb18adefedd3c8fe18a44624eed9581ea99d363d6b72a8bbb41e7d7ca7c`. The replacement SHA-256 is recorded in the accompanying overlay manifest.
4. All documentation and evidence destinations are ADD_ONLY. If the extraction UI offers to overwrite any other file, cancel and report the path; do not overwrite it.
5. No installer, patcher, runner or other PowerShell execution script is included.

## Run the snapshot tool

From Windows PowerShell 5.1, with the working directory at the checkout root:

```powershell
.\tools\maintenance\Make_zip.ps1
```

The safe default is `Representative`, with six historical reference samples (one MP4 and one WAV for each Smoke18 family) and a 256 MiB budget for both included payload and final ZIP. The rest of eligible scoped C11-E media is SHA-256/size inventory only. Seven already-identified paths exceed the 240-character guard and are enumerated as path skips without a calculated file hash.

The tool must stop with `SNAPSHOT_STATUS=FAILED_CLOSED` if an input anchor, sample, payload budget, final ZIP budget or archive rehash fails. Do not raise the budget to force upload.

After a successful run, upload the generated ZIP, its `.zip.sha256` sidecar and `.zip.receipt.json` to the Library.

## Included evidence and documentation

- Complete `listado_recursivo.txt` as supplied by the operator, with SHA sidecar.
- Exact V2 oversized snapshot receipt, with SHA sidecar.
- Structured analysis of repository/media counts and six sample decisions.
- V3 media policy, runbook, validation record, repository inventory analysis and handover.
- `tools/maintenance/Make_zip.ps1` V3.

## Governance

This package only updates the snapshot tool and adds documentation/evidence. It does not execute Smoke18, generate or alter media, run Godot/FFmpeg/FFprobe, modify either protected anchor, freeze the matrix, authorize G4/G5, or change release authority.

C11-C protected SHA-256: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.  
D4.8 V2 protected SHA-256: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`.
