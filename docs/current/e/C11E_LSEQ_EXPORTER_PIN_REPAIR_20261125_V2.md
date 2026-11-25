# C11-E LSEQ exporter pin repair — V2 — 2026-11-25

## V1 correction retained

The LSEQ closeout V2 wrapper carried stale Python exporter SHA `19cd9b...`; the actual pinned exporter is `bf3ec1c0eb9f4de445cc40fe5b75ebef302cba39894fb92600a57313d6467442`. Corrected wrapper is a one-literal patch: old wrapper SHA / exact preimage `a0001a5642a0e37741256544107b45a10fd0e55543cc1623e83a44ed6794079b`. The fixed wrapper SHA is `878d80838fb1702cf25e3e743e680c07f97c56d6b8fde7ce17811c63acb21737`. Python exporter is not replaced.

## V1 installer attempt

The first pin-fix installer reached the regression test call but directly merged Python unittest verbose stderr into PowerShell 5.1 with `$ErrorActionPreference=Stop`. A per-test `... ok` record appeared, then PS raised NativeCommandError. The tests did not complete and the transaction did not start. No project files were staged or written.

## V2 installer correction

Use `Start-Process` with stdout and stderr redirected to isolated temporary files. Retrieve the native process exit code; print both logs as ordinary PowerShell success output; delete the temporary directory; require all four regression tests pass. No stdout/stderr record is interpreted as the test's exit status.

The install remains exact-lineage: require V2 closeout install receipt SHA `b746ee991977ae0e21f10b5ae6ea38c774aa9e0fd92ef3ce274081f18ac1e8c2`, old wrapper SHA `a0001a5642a0e37741256544107b45a10fd0e55543cc1623e83a44ed6794079b`, exporter Python SHA above, five protected baseline paths, C11-C frozen manifest and D4.8 V2 policy. One REPLACE_EXACT wrapper plus twelve ADD_ONLY docs/tests. Preflight and postimage verification are mandatory; rollback on a failure after transaction start.

After install PASS, export only metadata/receipts/manifests; do not copy source or composited PNG files.
