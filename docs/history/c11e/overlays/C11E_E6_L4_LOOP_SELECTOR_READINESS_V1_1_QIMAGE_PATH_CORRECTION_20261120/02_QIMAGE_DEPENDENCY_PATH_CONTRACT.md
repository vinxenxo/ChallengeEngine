# QImage dependency path contract — L4 V1.1

The V5 dependency manifest is the source of truth for the QImage module location. The V1.1 auditor requires all three values to agree: exact manifest path, SHA-256 `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`, and byte count `6483`. It then hashes the file at that nested path.

The module is not copied, moved, renamed, or duplicated. No root-level alias is created. This retains the provenance from V5 and avoids introducing another implementation surface. If the manifest path, module path, digest, or size differs, the audit fails closed.
