# C11-E Overlay Preflight and Recovery Audit V1 — 2026-11-26

## Incident reviewed

A read-only PowerShell inventory correctly reported PS 5.1, Python 3.13.14, C11-C/D4.8 immutable anchors, the LSEQ closeout receipt, fixed wrapper, Python exporter, pin-fix receipt, LSEQ report and sequence receipt as PASS. `COMPACT_EXPORT_ALREADY_EXISTS=False` was also a correct observation.

The final selector was entered as separate interactive submissions: `if (...) { ... }`, then `elseif (...)`, then `else`. PowerShell requires a compound `if/elseif/else` to be parsed as one complete statement. After the first statement had completed, the later words were interpreted as command names and failed. Consequently, the selector did not select or print a next action. The earlier independent PASS observations remain valid; exporter execution did not occur; no runtime, media or source write was performed by that selector.

This was a test-delivery defect, not evidence of a broken LSEQ runtime, and not evidence that the next installer would be safe. It must not be hidden or rewritten as an exporter PASS.

## Corrected engineering rule

No safety-critical control flow is delivered as fragments for the interactive console. Every preflight or installer orchestration is a complete, versioned script invoked using Windows PowerShell 5.1 `-File`; it captures the native child exit code immediately, keeps stdout/stderr separate, stops on the first failure and preserves failed work roots/logs. A PASS is emitted only after the structured receipt is created and its sidecar/content are re-read and verified.

## Gate before any overlay installation

1. Verify the exact external ZIP SHA and sidecar; ZIP CRC; no duplicate, case-colliding, absolute, traversal, alternate-stream or non-regular member paths; exact archive/member inventory; manifest schema/cardinality; every payload/root-control byte count and SHA; and manifest-to-archive completeness.
2. Verify operations and scope. This overlay is `ADD_ONLY`, limited to versioned `docs/current/e/**` and `prompts/**`; no replacement, deletion, runtime, renderer or production code change.
3. On the operator's Windows checkout, verify PS 5.1 AST of the preflight and installer; Python 3.13.14; frozen C11-C/D4.8 anchors; exact LSEQ and Challenge evidence pins; closeout receipt semantics; pin-fix receipt semantics and its protected-baseline records.
4. Confirm every target parent exists, no destination is a reparse point, and every existing destination is either absent or byte-identical. Divergent collisions fail closed.
5. Snapshot all pins/destination state without writes. Rehearse the exact installer twice in a disposable `%TEMP%` checkout with byte-identical immutable anchors: first run must add the exact payload count; second run must reuse every identical postimage; both receipts and sidecars, all postimages, sandbox inventory and anchor hashes must validate.
6. Rehash the active checkout snapshot and require exact equality. Emit an external preflight receipt; installation remains a separate operator decision after review.

## Known limits and scope

- The preflight itself does not install into the active checkout. Its only writes are extraction, logs, receipt and rehearsal files under `%TEMP%`.
- It does not run Git, Godot, QImage, FFmpeg, FFprobe, audio, mux, renderer, dispatch or Smoke18.
- This target execution has not yet been run on the user's Windows PowerShell 5.1 host. Therefore no claim of native AST PASS, installer rehearsal PASS or installation PASS is made here. The target bootstrap must establish those results.
- A successful two-pass rehearsal proves installer/package transaction behaviour against the declared destinations and pins. It does not prove the editorial/GUI runtime or Smoke18.

## Next action

V3 is withdrawn. Use only the V4 standalone preflight after its exact ZIP and runner hashes have been verified. Review its full output and receipt. Do not invoke `INSTALL.ps1` until the V4 report has been independently reviewed and explicitly released.

## Incident amendment: V3 stale E1/D9 live pins — 2026-11-26

The first CLI-first package candidate V3 was correctly stopped by the operator's Windows PowerShell 5.1 preflight. Package ZIP path/CRC preflight passed, then the inner preflight stopped at the E1 service source pin. V3 expected historical `348997...`; active service was `e5dbf9...`. The same defect existed in the editorial resolver pin (`5c575...` historical versus `dac95...` active). The V3 preflight's own README said historical pins were comparison references, but its implementation enforced them as current pins. This is a preflight defect attributable to this package, not unexplained checkout drift.

The V3 stop occurred before destination-state inspection and before isolated installer rehearsal. The active installer was not run; no checkout files were written. Preserve TEMP work root `C11E_SMOKE18_CLI_PREFLIGHT_V3_e55fb65f29294fd4b8f46bb871d19a60` and its logs. V3 is withdrawn.

The V4 candidate now checks exact lineage: accepted E6 dependency receipt SHA `41c622...` must record current E1 service `e5dbf9...` as `EXISTING_SHARED_SERVICE/PASS`; hydration report SHA `11f0...` must record current resolver `dac95...` and the unresolved historical CH004 disposition without a waiver. It pins both receipt/report files and validates their schema/status/selected entries. Historical E4B CLI pins are treated as historical only: V4 confirms the two CLI entrypoints exist and records their current SHA-256 values for G3's subsequent source lock, rather than claiming an old hash remains current. No new CLI or source-code change is added.

This amendment does not close G0 A.3, does not accept CH004 reuse, and does not imply G3/G5 or Smoke18 acceptance. The corrected V4 still requires target Windows PS5.1 execution and successful first/second isolated installer rehearsal before installation can be considered.

## V4 incident and V5 schema correction

V4 reached ZIP path safety (`28` members / `146136` bytes) and then failed closed while reading the original Hydration V2 report. The property `hydration_v2_reconciliation` is absent from that report; it belongs to the later D9 pin-reconciliation report. V4 incorrectly combined their shapes. The failure preceded checkout destination inspection and both isolated installer passes; `INSTALL.ps1` did not run against the active checkout and no checkout writes occurred. Preserve the V4 TEMP root and do not rerun V4.

V5 corrects this by validating the two evidence sources separately: (1) original Hydration V2 root schema/status/counts and exactly two `checks[]` divergence rows, with exact paths, old/current hashes, JSON pointers and no-auto-waiver disposition; (2) D9 Pin Reconciliation V2 schema/status/counts and its explicit CH004 disposition map, including E1 service `REUSE_NOT_AUTO_ACCEPTED` and the unresolved resolver no-waiver. Both report files are pinned by SHA-256. Current E1 and D9 active source pins continue to be separately supported by the Nov17 accepted 33-pin receipt and the recorded hydration observation.

V5 is not target-verified. Windows PowerShell 5.1 AST, active source/evidence pins, destination checks, first/second isolated installer rehearsal and receipt verification must all pass before any install decision. Do not run `INSTALL.ps1` directly.
