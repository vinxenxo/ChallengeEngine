# Smoke18 H2/H3/H4 V3.4 — PrepareOnly reconciliation

Date: 20 December 2026. Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

## V3.3 result accepted

The operator's V3.3 run confirmed:

- PowerShell 5.1 AST: PASS.
- 15/15 protected pins; V3.2 postimages 8/8; seven V3.3 ADD_ONLY postimages 7/7.
- 12/12 current tool and fixture pins.
- Historical 98-test suite reconciled: 20 legacy unversioned R4 tests superseded; 78 current-scope tests passed. Do not rerun this suite.
- Python 3.13.14 exact SHA: `ef8f51028ac5329641985112f8efb1c2d4c47c86b8011ddf7e6fae21e2b4e5a1`.
- H2 route preflight exit 0; H3 ValidateOnly exit 0; H4 exit 0 and `PASS_READ_ONLY_SOURCE_INVENTORY`.
- Runtime and media counts all zero.

V3.3's terminal status was `BLOCKED_ACTIVE_PREFLIGHT_OR_PREPARE` only because it assigned both PrepareOnly exits 97 when the aggregate L4 output root existed. The output says `L4=True;H3=0`.

## Root cause and corrected interpretation

The L4 script creates unique per-run child directories under:

`artifacts/tests/c11e/e6_l4_loop_six_selector_capture_preparation_v1/<run_id>`

Therefore the existence of the aggregate parent folder is not evidence that a complete L4 V1.8 preparation exists. It is also not a valid reason to suppress the independent H3 Challenge preparation. V3.3's guard coupled the two routes through an overly broad parent-root existence check.

H3's five per-request PrepareOnly destinations are:

`artifacts/tests/c11e/c11de_challenge_factory_h1_v2/<request_id>`

The V3.3 log `H3=0` means none of those five exact directories existed at that check. V3.4 rechecks them, independently of L4, along with H3 runtime-output and authorization paths.

## V3.4 behavior

1. Reuse, do not repeat, V3.3 H2, H3 ValidateOnly and H4 receipts/logs. Revalidate their result fields, not their processes.
2. Rehash all 15 protected anchors inherited from V3.3 before and after the documentation transaction, then rehash the exact H1 factory, H3 batch, L4 V1.8 script, H3 matrix and six Challenge fixtures. The H1 base SHA is identical in both pin sets.
3. Inspect each immediate child of the L4 aggregate output root. A complete existing run is reused only after validating report/receipt schemas, sidecars, hashes, 17/17 checks, six selector IDs, current source-closure members and zero-runtime governance. A partial/invalid child blocks further L4 writes. If the root is absent or empty, V3.4 creates one new uniquely named L4 `--prepare-only` run guarded by a write-once external receipt.
4. Independently validate the five H3 output paths. If all five are absent, invoke H3 `PrepareOnly` once. If all five are already complete and hash-valid, reuse them. Partial or invalid existing outputs block without overwrite/retry.
5. CHALLENGE_004 is skipped for this batch because the accepted R4.2 canary is reused by scope. The H3 batch creates exactly five requests × 14 metadata files. No runtime authorization or media is created.
6. Record the results, existing-run hashes and one-shot guards in the V3.4 extraction folder. The final JSON receipt is paired with an adjacent SHA-256 sidecar; both are write-once, rehashed, and form a no-repeat boundary.

## Hard boundaries

No Godot, QImage composition, FFmpeg, FFprobe, D3, audio, PCM, mux, video encode, dispatch, BatchId, production renderer, release or promotion. This is metadata/read-only preparation only. L4 V1.8 preparation is not the six-selector capture; H3 preparation is not a finished Challenge row. Neither closes any of the 18 final Smoke18 rows.

Do not repeat G4, CHVIS205, the 306 PNG review, the accepted R4.2 canary, the 78 current-scope tests, V2/V3.2/V3.3 installations, or H2/H3 ValidateOnly/H4 processes. Do not delete existing L4/H3 output folders to bypass guards.

Preserve frozen C11-C manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. No Git/HEAD/branch/status checks; commits remain operator-managed. ADD_ONLY; no replacements; paths <=220 characters; no PYC, `AGENTS.md` or `CONTINUE.md`.
