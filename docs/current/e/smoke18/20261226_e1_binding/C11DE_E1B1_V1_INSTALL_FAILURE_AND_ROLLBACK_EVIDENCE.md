# E1B1 V1 Install Failure and Rollback Evidence

## Transaction

- Transaction ID: `20261226_204937_4c92183b`
- V1 package SHA-256: `ada4b345b649f9f9d91db483b3a4b2d12e3eb672cf0edd2896c349aa0d762464`
- Receipt SHA-256: `6ef5142ccf9c9ac1cf4ab6b511add0ed4ac5d365b56ba751d977ab23536dba0f`
- Result: `FAILED_ROLLED_BACK`
- `rollback_attempted=true`
- `rollback_complete=true`
- `project_file_writes` empty
- Process, multimedia and adapter invocations: zero

## Cause

The installer invoked `.NET File.Replace` with a null third argument. On the operator's Windows PowerShell 5.1/.NET Framework environment this produced `The path is not of a legal form`. The failure occurred on the first replacement, before any project source was changed.

## Backup evidence

All three original files were copied to the external transaction backup root and individually verified with `BACKUP_VERIFIED`. The only rollback result needed was `ALREADY_RESTORED` for `c11e_production_service.py`, because its current SHA already matched the expected original SHA.

## Independent live checkout evidence

The operator recalculated the hashes after the failed transaction and observed:

- E1 service: `e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87` — original SHA matches.
- GUI `main.py`: `b92abb4f37a805a3760addc316d6063c9f8c8ce37b38d669940fd6be041a03b4` — original SHA matches.
- E1 CLI: `5a43a1173f11c7e61c687d0d86b77b9646130cf300240d051d5517de97f1ed64` — original SHA matches.

No restoration operation is required. Do not copy backups over these files.

## V2 guard

V2 pins this receipt SHA and requires a complete rollback result plus three verified backups. It also recomputes all current pre-state hashes before any commit.
