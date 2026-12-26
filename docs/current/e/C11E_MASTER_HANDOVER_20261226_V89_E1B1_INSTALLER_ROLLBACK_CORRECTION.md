# C11E Master Handover V89 — E1B1 Installer Rollback Correction

**Fecha:** 26 de diciembre de 2026  
**Estado:** V1 installer failed safely; operator-confirmed rollback complete; V2 installer prepared, not yet executed.

## Confirmed V1 transaction result

The operator executed `C11DE_E1B1_COORDINATED_INSTALLATION_20261226_V1.zip` with package SHA-256 `ada4b345b649f9f9d91db483b3a4b2d12e3eb672cf0edd2896c349aa0d762464`.

The Windows PowerShell 5.1 AST precheck passed. The runner created and verified all three external source backups, then failed on the first replacement because it called `[System.IO.File]::Replace($Temp, $Full, $null)`. On the operator's Windows/.NET Framework implementation, the null third path produced `The path is not of a legal form`.

The external receipt is `Downloads\E1B1Txn\20261226_204937_4c92183b\E1B1_INSTALL_RECEIPT.json`, SHA-256:

`6ef5142ccf9c9ac1cf4ab6b511add0ed4ac5d365b56ba751d977ab23536dba0f`

The receipt records `FAILED_ROLLED_BACK`, `rollback_attempted=true`, `rollback_complete=true`, an empty `project_file_writes`, zero process/multimedia/adapter invocations, and three verified external backups. The rollback log records `ALREADY_RESTORED` for the only replacement which had entered the touched list; the failing `File.Replace` made no source change.

The operator separately re-hashed all three live replacement targets and confirmed their exact prior hashes:

| Target | Live SHA-256 after rollback |
|---|---|
| `c11c-suite/c11c-producer/c11e_production_service.py` | `e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87` |
| `c11c-suite/c11c-producer/main.py` | `b92abb4f37a805a3760addc316d6063c9f8c8ce37b38d669940fd6be041a03b4` |
| `c11c-suite/c11c-producer/c11e_production_cli.py` | `5a43a1173f11c7e61c687d0d86b77b9646130cf300240d051d5517de97f1ed64` |

**Conclusion:** the active checkout is confirmed restored for all three replacement sources. No project files were written by the failed V1 transaction. Keep the V1 receipt and backup directory as immutable evidence.

## V2 installer correction

V2 retains the same functional payload candidate, exact three replacements, exact three runtime/test ADD_ONLY files and the existing V88 installation documentation. It adds this V89 incident handover and five V2 transaction/continuity documents, all as new documentation ADD_ONLY targets.

The commit and rollback paths now use `File.Replace(source, destination, nonExistingSameDirectoryBackupPath)` with a real, unique backup path located beside the destination. Before touching project files the runner performs a filesystem capability probe in its external transaction directory, including a forward replacement and reverse replacement, and verifies both displaced-file hashes. It refuses to proceed unless the probe passes.

The runner additionally verifies the exact V1 failed-install receipt SHA-256 and its rollback/backup evidence, before revalidating all current source pre-states. Existing V1 external backups are preserved; V2 creates its own independent transaction backup set.

## Current authorised scope

The existing operator authorization remains limited to:

- REPLACE: E1 production service, Producer GUI `main.py`, E1 CLI, each at the exact approved candidate hash.
- ADD_ONLY runtime/test: family adapter binding helper and two test modules.
- ADD_ONLY documentation: all historical and new installation documentation in this overlay.

No existing documentation can be overwritten. H2 V1, the twelve protected pins, C11C freeze and D4.8 policy remain unchanged.

## Limits and status

A successful install is still source-only. It does not launch GUI, CLI, E1, any adapter, Godot, FFmpeg or FFprobe. It does not authorize capture, audio, mux, D9 or G5. Adapter binding stays `PREPARE_ONLY`; release stays `NONE`.

The V2 runner and its PowerShell AST must still be validated on the operator's Windows PowerShell 5.1 environment before execution. The only installation acceptance evidence is the final V2 `E1B1_INSTALL_RECEIPT.json` and matching SHA-256 sidecar.
