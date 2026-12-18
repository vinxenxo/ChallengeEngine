# Smoke18 — authority, immutable anchors and side-effect boundaries — V1 — 18-12-2026

## Authority model

- Active checkout remains `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- The 18-Dec snapshot is read-only evidence and a baseline for preparing an ADD_ONLY overlay.
- The active checkout is the only apply/test target. No clone, worktree or replacement checkout.
- ZIPs are evidence/packages only. Never extract a snapshot over the checkout.
- Git operations (HEAD/status/branch/log) are not part of this workflow; operator-managed commits remain outside scope.
- PowerShell compatibility target: native Windows PowerShell 5.1 AST.
- Strict Add-Only. No overwrite, delete, rename, in-place source rewrite or destructive rollback.

## Immutable source anchors

1. C11-C freeze package manifest: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
2. D4.8 R1V qualification-only policy V2: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.
3. Matrix V5: `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f` and root identity `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`.
4. D9.10 approved Smoke18 D-only mapping JSON: `af0afedf24589c95fd423c7acec1f959b30de3ac4e3d818dc5b8ee264b39a11f`.
5. D-only QImage compositor V3: `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`.
6. CHVIS204 G4 runner: `bfa38a9a1586ebfd17c6b4b294fc820b4f4265042de429a7664808c49beb22fe`.
7. Existing D3 V5 music engine: `03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1` (pinned existing source, not a request to modify it).

If an anchor differs, preflight must fail closed. Do not “repair” by regenerating a hash from an uncertain source, copying a value from a truncated terminal line, or silently rebinding a new baseline. Establish the exact cause and a separately versioned change decision first.

## Frozen contracts

- Matrix V5; six frozen Challenge selectors (001, 002, 004, 005, 006, 007), six Loop rows, six Drill rows.
- D9.10 is a versioned Smoke18 semantic-consumer extension, not a rewrite of the legacy D9.10 adapter/binder.
- Loop uses `LSEQ_DIRECT_CAPTURE` only; no historical MP4 fallback and no `composited_frames` as input.
- Loop canvas 720x1280; native viewport 504x896 at (108,192); top/bottom bands 720x192; 0.7 uniform contain, no crop/stretch, no temporal resampling, QImage SmoothTransformation.
- Loop colourimetry and text colour remain `UNDECLARED`; do not infer them.
- Drill full native frame is preserved; PRE_ROLL changes only the reserved native family-title mask; GAME overlay is additive; END_CTA remains native passthrough; DONE has no frame.
- Drill palette uses the approved R6/native-frame nearest-palette method with fail-closed uniqueness/clearance checks.
- Editorial strings and hashes are preserved; blank/UNKNOWN suppress; language is metadata only; no truncation/ellipsis.

## Audio and RNG invariants

- Gameplay seeds, structural seeds, timeline, simulation truth and C11-C media remain unchanged.
- D3 V5 uses a dedicated music seed; it must not consume gameplay or structural RNG.
- Challenge A/B_REPEAT reuse the same dedicated music seed; C changes only that music seed within the selector triplet.
- Existing Loop and Drill audio identities and WAV bytes are preserved unless a separately approved contract authorizes a derivative. Never mutate source WAVs in place.
- The music parameter register and E1 contract remain planning/binding-only while tempo and duration are unresolved.
- The CLI default values 104 BPM and 4 seconds are not operator decisions.

## CHVIS205 permitted writes

The installer may add only:
- the new 18-Dec continuity documents and prompts;
- one read-only Python preflight tool;
- its focused Python test file;
- a one-time installer receipt and its SHA-256 sidecar under a new `artifacts/tests/c11e/chvis205_prepare_only_apply_control/` folder.

It must not invoke runtime tools, create media, mutate WAV files, alter source pins or change G4 receipts. `ValidateOnly` must write zero bytes. Apply 1 adds absent files; Apply 2 confirms byte-identical idempotence with zero new payloads.

## Prohibited until a separately approved G5 one-shot

D3 engine, audio generation/playback, FFprobe, FFmpeg mux/encode, media output, dispatch, production activation, release, or cutover. G4 P14 does not authorize any G5 operation.
