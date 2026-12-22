# C11-E Single Factory Roadmap V183 — H1 R4.3 PrepareOnly

Date: 2026-12-20

## Current state

- H2 GUI/CLI route-wiring application is physically complete on the active checkout: 2/2 approved source replacements, 8/8 ADD_ONLY destinations, 13/13 post-pins. Apply receipt SHA-256 `605e877299dc23013d9338b099332634200719c39dde88d9d99877f0ecf1f7c6`; recovery receipt SHA-256 `5398762a4c9524eb67dcdd69d108fa7e910374f29ddcc07fa30a9b7ba8329765`. H2 remains `PREPARE_ONLY`: GUI and CLI route to the same resolver, but no adapter is invoked and no physical universal dispatcher has been proven.
- H1 R4.2 code/docs installed; CH004 canary physically produced and QC PASS. Canary receipt SHA-256 `905ed43a5f4f994a77dee17412cfb814c77db36cfc303efb43d428b0e6359d2a`. The canary receipt's human review remains `PENDING`; do not claim formal human acceptance or rerun it.
- H3 PrepareOnly outputs for CH001/002/005/006/007 accepted and reused; do not rerun. CH004 is created in memory by R4.3 for Smoke18 metadata without rerunning H3 or R4.2.
- H4 source inventory and L4 PrepareOnly reconciliations remain accepted; do not repeat.
- Loop WAV A/B 12/12 and Drill WAV A/B/C 18/18 exact identity checks remain accepted; do not rehash.
- G4/CHVIS204 and 306 review images remain accepted; do not repeat G4 or human review.

## H1 R4.3 deliverable

R4.3 prepares six selector-bound, C-derived Challenge launchers with R4.2 process/toolchain hardening and additional policy gates. It reuses the C launcher, the H1 R3 envelope builder, and the R4.2 hardener; it is not an alternate renderer or image-sequence capturer.

Its six source envelopes total 3,600 frames @60fps; planned delivery totals 1,800 frames @30fps. All 48 phase boundaries are even. `source_index=2*output_index` remains a verified proposal only and cannot be adopted by code. CHVIS210 governance must approve it for all selectors.

## Required order

1. Run the R4.3 ValidateOnly + 14 unit tests + PrepareOnly operator runner against the active checkout. It writes six metadata/derived-launcher directories and an immutable master receipt only. The runner parses each derived `.ps1` with the Windows PowerShell 5.1 AST parser and installs the new code/test/docs/prompts only ADD_ONLY.
2. Audit the R4.3 receipt, six output payload sidecars and generated PowerShell AST evidence. Do not invoke runtime.
3. Reconcile the complete Loop and Drill R4 adapters/contracts against the same single C factory. Do not repeat their accepted PrepareOnly source audits or regenerate WAVs.
4. Only after all three families have exact input/output identities, process/tool pins, logs, output allowlist, and one-shot boundaries, create one final D9 manifest for exactly 18 rows.
5. Resolve CHVIS210 separately, including the all-six Challenge frame mapping decision. Keep D4.8 V2 unchanged.
6. Obtain separate governance/operator approvals bound to exact policy SHA, D9 manifest SHA, and one-shot approval SHA. Then create row-specific runtime auth files. A broad D9 intent does not substitute for these exact gates.
7. Execute D9 only under a distinct one-shot authorization tied to the final manifest. G5 remains separately excluded.

## Prohibitions

- No CHVIS213.
- No `Image.save_png()` production capture or alternate renderer.
- No modifications to `GeneradorMaestro.gd`, `Main.tscn`, C launcher source, C11-C freeze, E1 service, H2 resolver, D4.8 V2, Matrix V5, P14, G4, CHVIS204/205 or accepted receipts.
- No G4 rerun, no 306-image review rerun, no repeat of 78 H2/H3/H4/L4 accepted tests.
- No D3, audio, PCM production, mux, dispatch, publish, promotion, or release during PrepareOnly.

## Gate status

- H2 route preparation: PASS applied, runtime not dispatched.
- H1 R4.3 six-selector candidate: snapshot tests PASS; active checkout runner pending.
- D9 visual materialization: 0/18.
- Smoke18 final acceptance: 0/18.
- G5: NOT AUTHORIZED.
- Release authority: NONE.
