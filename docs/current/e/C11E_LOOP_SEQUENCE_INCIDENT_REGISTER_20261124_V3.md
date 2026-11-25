# C11-E Loop sequence incident register — V3 (2026-11-24)

## L4 visual closeout

Operator explicitly accepted all six L4 frame-zero compositions. L4OK V3 installed 22/22 add-only; C11-C and D4.8 unchanged. Do not repeat this review or rehash evidence without a concrete regression. This acceptance does not cover full-timebase sequences.

## LSEQV1 installer failure

Windows PowerShell 5.1 treated native Python verbose stderr as `NativeCommandError` under global `ErrorActionPreference=Stop`. It stopped before tests were adjudicated, destination preflight or writes. No payload/receipt was installed.

## LSEQV2 installer parser defect

All pre-test gates passed: installer AST, package payload/member hashes, six protected source anchors and three packaged PS1 ASTs. The operator's full Python log records all 37 tests `ok`, `Ran 37 tests`, `OK`, and native process exit 0. V2 reported failure because the regex at installer line 147 contained literal U+0008 BACKSPACE after `tests?`, not a regex word boundary. The regex therefore could not match its own successful unittest summary. PowerShell's `System.Management.Automation.RemoteException` marker lines are incidental stderr wrapping; they are not test failures. V2 stopped before destination preflight/write. No source checkout mutation or V2 receipt.

## LSEQV3 correction

- Replace corrupted regex with anchored `Ran 39 tests` and `OK` checks.
- Add tests 38–39 for absence of control characters, summary matching and receipt consistency.
- Update installer output and receipt to `PASS/39_OF_39`.
- Use unique path `installation_v3/INSTALL_RECEIPT_V3.json` and matching `.sha256` sidecar.
- Keep sequence consumer code, selector scope, policy and execution manifest unchanged.
- Preserve PS 5.1 self-AST, package/source pins, add-only transaction and no-Git invariants.

No further LSEQ package should be issued unless the V3 package fails a specific gate with new evidence.
