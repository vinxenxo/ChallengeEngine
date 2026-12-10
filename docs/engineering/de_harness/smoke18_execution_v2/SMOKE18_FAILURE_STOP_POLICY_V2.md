# Smoke18 failure, stop and preservation policy V2

## Fail-closed rules

1. Stop before any checkout write if PowerShell is not native Windows PowerShell 5.1, `Parser.ParseFile` reports syntax errors, Python is not exactly 3.13.14, the package manifest/sidecar/member tree fails, tests fail, or either protected anchor/base harness preflight drifts.
2. The documentation installer is ADD_ONLY. Existing identical destinations may be skipped. Any destination collision with different bytes, non-file object, reparse-point component, unsafe path, path-budget violation, missing parent policy or postimage mismatch is a hard stop.
3. If the documentation transaction fails before commit, remove only files created by that transaction whose SHA-256 still matches the expected postimage. Never remove unrelated files or pre-existing files.
4. After the documentation transaction is committed, a later L06 WAV or visual static source audit failure must not roll back the committed docs. Preserve the installation receipt and all audit/failure reports.
5. Never patch an extracted package or rerun a partially failed installer. A new corrective iteration requires a new versioned package and a new one-shot run ID.

## Asset audit rules

- L06 source lineage is checked against the exact run manifest, AV report and process receipt. The exact A/B native WAV paths are hashed for identity, with only RIFF/fmt/data header metadata read; sample bytes are not decoded.
- Missing/drifted WAVs or pin mismatches stop only the source audit. Do not substitute `delivery_pcm`, historical MP4, AAC or a reconstructed file.
- LSEQ source manifests and font/policy source files are rehashed read-only. PNG frame payloads are neither opened nor hashed.
- Never infer global media absence from a representative snapshot. `included_in_zip=false` means the archive did not embed the payload; it does not mean the active checkout lacks it.

## Governance stop

Any ambiguity in D field ownership, visibility windows, renderer binding, colorimetry, or technical media profile remains HOLD/BLOCKED. No implied authorization is created by a green self-check, source hash, static metric, operator handover or installation receipt. Exact scoped one-shot authority remains required for visual pixel operations, audio operations and G4/G5 separately.
