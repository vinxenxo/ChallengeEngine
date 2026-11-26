# C11-E E6 G0 Support Exporter Source Audit V2 — 2026-11-26

## Correct scope: exporter supports G0; it is not G0

The historical Smoke18 roadmap defines G0 as Loop A.3 policy/receipt/source-lineage reconciliation. It is already adjudicated by V2.7 as a single-pointer mapping, but the evidence ledger explicitly requires `ACTIVE_LINEAGE_REHASH_REQUIRED`. The exporter is only a convenient metadata bundler used to support that verification. A compact ZIP or exporter PASS must never be reported as G0 PASS.

The exact Windows preflight showed all prior pins PASS and `COMPACT_EXPORT_ALREADY_EXISTS=False`. The only failure was the interactive PowerShell selector: `elseif` and `else` were submitted separately after `if` had completed. The selector failed; the preceding PASS measurements remain valid; the exporter did not run. Its absence is not a blocker: G0 A.3 is an independent active-source/manifest reconciliation. Do not execute this tool unless it materially helps inspect a specific evidence relationship.

## Exact source pins

| Component | Active-checkout path | SHA-256 | Bytes |
|---|---|---|---:|
| Wrapper V2 | `tools/c11d/d9/RUN_C11E_E6_LSEQ_EVIDENCE_EXPORT_V1.ps1` | `878d80838fb1702cf25e3e743e680c07f97c56d6b8fde7ce17811c63acb21737` | 1,625 |
| Python exporter | `tools/c11d/d9/export_c11e_e6_loop_sequence_evidence_v1.py` | `bf3ec1c0eb9f4de445cc40fe5b75ebef302cba39894fb92600a57313d6467442` | 14,513 |

The Python source is included in LSEQ Closeout CD Prep V2 evidence and matches the external exporter pin in the installed V2 pin-fix manifest. The wrapper calls Python with `--run-root <accepted LSEQ run folder>` and optional `--output <new ZIP path>`. Do not use V1 or guess another invocation.

## What it bundles/checks

It pins the LSEQ report and sequence receipt; checks run ID/status/cardinality/authority; validates six selector receipts and source/composite JSONL manifest pins; validates frame-index continuity, PTS/duration/timebase, RGB24 hash syntax and byte counts; checks PNG paths exist; reads selector metadata/snapshots; compares first/last RGB24 hashes with selector receipts; inspects black-band/gutter and resampler/color metadata flags; scans captured Godot logs; and writes report/receipt/log/authority/manifest metadata to a compact ZIP. It copies zero PNG files and does not invoke Godot, QImage, audio, mux or media generation.

## Five known verification omissions — supplement read-only

1. It accepts six recognized selectors but does not enforce six unique IDs in the canonical order.
2. It does not compare each composite row's nested source RGB24 identity with the source-manifest row at the same frame index.
3. It checks PNG path existence and hash-string syntax, but not each existing PNG binary against the declared per-file PNG SHA.
4. It does not require the composite row's explicit width/height/pixel-format/packed-stride tuple; fixed byte count alone is insufficient.
5. It bundles `L4_VISUAL_ACCEPTANCE_V1.json` but does not parse/pin its content or verify frame-zero identity to the accepted L4 record; the exporter summary uses a hard-coded review-confirmation string.

These are verification omissions, not evidence that accepted LSEQ output is bad. The supplementary audit can hash already-existing PNG files and compare manifests without copying or modifying them. Unknown source colorimetry remains `UNDECLARED`; do not invent it or claim it has passed.

## Actual G0 A.3 closure checklist

In addition to supporting ZIP checks above: preserve the exact historic Loop Policy V2 receipt and its A.3 BLOCKED row; compare active A.3 bridge + old/current review manifests + D9.8 model + A.3 proposal + E4B decision; validate the exact pointer transition `/source_lineage/6/sha256` and no unrelated manifest delta; rehash the active files against expected postimages; and record a new immutable read-only receipt. Do not rerun the historical 18-check policy audit or rewrite any historical receipt.

## Safe invocation

Do not invoke the wrapper merely because it is pinned. If a specific evidence gap makes its bundle useful, invoke it once as a complete Windows PowerShell 5.1 `-File` child process. Capture stdout and stderr separately and inspect the actual child exit code. Do not paste multi-branch `if / elseif / else` fragments into the interactive console. If output already exists, preserve and audit it; do not overwrite it. Upload the compact ZIP for the supplementary audit.

## Governance

G0 closure does not accept any E6 A/V row, create media or authorize the renderer. E6 accepted 0/18; E1 PREPARE_ONLY; renderer/dispatch/media OFF; C11-C and D4.8 V2 immutable; release authority NONE.
