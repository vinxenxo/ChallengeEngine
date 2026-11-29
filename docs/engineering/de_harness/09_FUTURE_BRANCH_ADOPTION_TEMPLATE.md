# Future Branch Harness Adoption Template (V1)

Use this file when extending the D+E harness to a later branch (F, G, etc.). Do not copy D/E-specific phase assumptions into a new branch without review.

## Required branch profile

- Branch identifier and product scope:
- Current authority / entry point:
- Active checkout and target OS/runtime versions:
- Immutable baselines and exact SHA-256 pins:
- Protected paths / policies / manifests:
- Git/commit governance:
- Current architecture boundaries (shared services, adapters, UI/CLI):
- Existing accepted tests/evidence that must not be repeated:
- One-shot/consumed authorizations:
- Media/renderer/network/deployment boundaries:
- Package and installer operation policy:
- Path-length and filesystem constraints:
- Required test layers and exact success predicates:
- Receipt schemas and actual writer source files:
- Current incident registers and highest-value failure lessons:

## Mandatory adoption procedure

1. Audit the branch's current authority, existing rules and all recent incident records.
2. Extract recurring failures and convert each into a specific prevention rule and regression test.
3. Define branch-specific immutable pins; do not reuse D/E hashes for another branch.
4. Reconcile generic D+E rules with the new branch's architecture. A branch profile may strengthen but may not silently weaken the shared harness.
5. Add an exact source-reference index and compliance-record template fields for the new branch.
6. Validate the new branch profile against one successful iteration and one intentionally failing negative-control scenario.
7. Version the profile; preserve previous versions. Do not alter C11-C or other frozen baselines as a shortcut.

## Inheritance rule

New branches inherit the generic controls for PowerShell/process safety, package integrity, hashes/paths, source pins, transaction rollback, evidence, and truthful PASS semantics. Their branch-specific source architecture, phase ordering, policies, authorizations, and acceptance criteria must be independently defined and pinned.
