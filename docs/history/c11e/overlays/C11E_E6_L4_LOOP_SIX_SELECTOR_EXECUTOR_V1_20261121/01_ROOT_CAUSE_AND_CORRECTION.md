# L4 V1.6 root cause and V1.7 correction

V1.6's read-only auditor searched for `C11E_E6_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json`, omitting `_L3_`. The hash-pinned L3 writer and actual receipt use `C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json` with SHA-256 `da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52`. This was a regression of the receipt-leaf correction already recorded in the V1.4 incident register. V1.7 restores the source-emitted leaf and adds a deterministic project-closure handoff for the executor.

V1.6's `--execute` was also a deliberate block: it was preparation-only. The V1 executor is a new, separate tool; it does not reinterpret V1.6 as having performed execution.

The V1.7 source audit remains non-executing. It does not launch Godot or compose QImage. The executor requires a separate JSON authorization record with both exact pinned hashes approved. General development permission does not silently arm the policy or manifest.
