# C11DE E1B1 Installer V2 — Atomic Replace Contract

## Correct .NET API usage

V1 passed `$null` as `destinationBackupFileName` to `System.IO.File.Replace`. That invocation failed in the operator's Windows PowerShell 5.1/.NET Framework environment.

V2 supplies a non-existing, unique backup path adjacent to the destination:

`<destination>.e1b1_swap_<transaction-short-id>.bak`

The path is same-directory, so the displaced destination remains on the same volume. The runner checks that the staged source SHA and current destination SHA match the approved values before calling `File.Replace`. After the operation it checks:

- destination SHA equals the staged candidate SHA;
- displaced backup SHA equals the former destination SHA.

Only after both comparisons pass is the same-directory displaced file removed. The independent external transaction backup remains retained.

## Rollback

Rollback uses the same verified helper with a distinct same-directory displaced path. It requires the staged restore file to equal the prior SHA and the current destination to equal this transaction's candidate SHA. After replacement it checks the restored destination and displaced candidate hashes. If the destination is missing, it uses a non-overwriting `File.Move` from the verified staged backup.

A different/unknown current SHA is never overwritten. An existing collision backup path is never reused. If any verification fails, the transaction reports rollback incomplete and retains the external backup evidence.

## Pre-write capability probe

Before project targets are backed up or modified, V2 creates a small probe directory in the external transaction root. It tests a forward `File.Replace` and reverse `File.Replace`, both with valid same-directory displaced paths, verifying contents at each step. Only a passing probe permits subsequent project writes.

The probe does not touch the checkout, launch processes or invoke multimedia.
