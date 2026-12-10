# Smoke18 Failure / Stop / Retry Control V1

## Incident: 2026-12-08 V2 bundle inventory false-block

The operator executed `unittest discover` without Python bytecode suppression. Python created six runtime cache files in `scripts/__pycache__` and `tests/__pycache__`. The V2 bundle verifier compared every physical file with the payload manifest and correctly rejected the six undeclared files as `BUNDLE_PHYSICAL_MEMBER_INVENTORY_MISMATCH`. The same cache files then caused `--self-check` and the live audit to stop at `BLOCKED_PACKAGE_INTEGRITY`.

The 114 declared V2 payload members themselves matched their bytes and SHA-256 values. This was an execution/package hygiene defect, not project-source drift or WAV corruption.

## Permanent controls

1. Use only the shipped `.cmd` one-shot entrypoint. Do not execute the command block line by line.
2. Launch native Windows PowerShell 5.1 explicitly, regardless of which shell the operator currently has open.
3. The orchestrator sets `PYTHONDONTWRITEBYTECODE=1` and uses `python.exe -B` for every Python invocation.
4. The verifier ignores only `.pyc`/`.pyo` files inside a `__pycache__` path and still rejects every other undeclared physical file, including `.pyc` outside a cache directory.
5. The orchestrator stops on the first hard nonzero exit. It writes one failure receipt/log and does not continue to downstream stages.
6. No operator-side repair, deletion of `__pycache__`, manual manifest edit, or in-place ZIP patch is part of recovery. The next package version must be rebuilt from final payloads with manifest-last discipline.
7. On a failure, preserve the complete extracted package and `Downloads` run directory. Do not rerun with the same extraction root.

## Distinction between hard and advisory L06 outcomes

Missing/mismatching protected anchors, failed package integrity, failed source pins or failed R1V WAV identity are hard stops. A missing L06 delivery-PCM candidate is reported as a scoped asset blocker, not as proof of global absence; the package still installs the process-control documentation after the hard anchor/harness preflight succeeds. A present byte-identical R02 pair is only a delivery-PCM candidate; its original music-source and seed linkage still require the pinned LOOP22 run manifest. The same one-shot package also scans only JSON metadata inside the exact LOOP22 run directory and hashes a standalone source WAV only when an object ancestry explicitly binds both `CIRCUIT_PULSE` and `music_seed=500002`. Delivery-PCM outputs remain excluded from original-source candidates.
