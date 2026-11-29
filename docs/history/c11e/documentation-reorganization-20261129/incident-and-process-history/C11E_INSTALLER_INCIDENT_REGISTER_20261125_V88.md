# C11-E Installer / Runner Incident Register V88 — 2026-11-25

## Challenge approval gate argv mismatch

- Symptom: `INVOCATION_ARGV_NOT_EXACT:1`, line 113.
- Stop boundary: before approval prompts, authorization record creation or Godot. No authorization consumed.
- Diagnostic: line/signature matches original joined-string exact comparator, not the earlier V1 token-index comparator. Verify active gate SHA; V2 installer accepts only exact original or known V1 postimage.
- Fix: V2 performs 8-token cardinality check; exact switch/order checks; resolves the project-root token and the two file arguments using .NET `GetFullPath`; compares canonical file paths case-insensitively after strict rooted/containment/dot-segment checks. File hashes, byte counts, sidecars, source dependencies, forbidden media flags and one-shot authorization remain unchanged.
- After install, re-run the existing PREPARE_ONLY runner once; new run-specific policy/manifest hashes must be approved. No prior manifest may be reused.
