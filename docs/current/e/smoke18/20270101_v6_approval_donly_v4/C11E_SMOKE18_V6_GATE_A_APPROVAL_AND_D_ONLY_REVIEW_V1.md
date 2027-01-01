# Smoke18 V6 Gate A approval and D-only integration increment

Date: 2027-01-01

## Gate A decision

The operator explicitly approved the latest Library artifact `C11E_D4_8_SMOKE18_SUCCESSOR_V6_REVIEW_ONLY(1).zip`. The approval record binds the exact review-package bytes and the exact embedded policy JSON bytes. The original V6 policy JSON is copied byte-identically; it is not edited to change its embedded `DRAFT` status. Approval is recorded externally as `APPROVED_POLICY_BASE_ONLY`.

- Review ZIP SHA-256 (computed from bytes): `3407211ffcc6eaa1515e9f9850279cd97f21df48f8cb34d50ba1074a0ca70928`
- V6 policy JSON SHA-256 (computed from bytes): `ee81773173890f31c8e8dfc4758da3cf41d2bcdf7682739ba81ef98fe6946587`
- Approval record SHA-256 (computed from bytes): `a9a37c45774276c5eb9152794b6880b893cfa2b955dbb62cbdf20a7b29373d16`
- D4.8 V2 remains immutable; C11-C freeze manifest remains immutable.

Gate A does not authorize Gate B qualification execution, Gate C one-shot execution, any process, QImage production composition, media, audio/PCM/mux, G5, E6 or release.

## Static code findings

The D9.10 V1 binding output uses the exact schema/status accepted by QImage compositor V3 `validate_binding_request`. D9.10 remains preparation-only and emits `renderer_input_emitted=false`; V3 consumes the semantic request only when its separate G4 authorization guard passes. It performs QImage composition in memory and does not create media.

V3 is not suitable under this Gate A decision unchanged: it pins a prior December V6 policy digest and expects the legacy G4 authorization to cover all 18 Loop/Drill scenarios at once. The ADD_ONLY V4 successor rebinds the approved V6 bytes, verifies the Gate A record and original D4.8 V2, requires family/row-scoped Gate C authorization, and refuses Loop composition until an evidence-backed colorimetry resolution is supplied. V3 remains byte-identical.

A standard-library RGB24 pipe sink is added as a non-owning E1 adapter. It validates contiguous frame order and exact byte count and writes to a caller-supplied stream. It does not spawn or terminate a process, open a path, create MP4, close the stream, or invoke FFmpeg. The synthetic tests use only `io.BytesIO`. This is not a dedicated MP4 writer and does not yet close the Drill sink requirement.

## Current family disposition

- Challenge: previous static qualification PASS 6/6 remains reusable; 60-to-30 mapping is NOT_ADOPTED.
- Loop: G1 LSEQ review PASS 6/6; do not repeat. Colorimetry remains unresolved and blocks execution. The V1.7/V1.8 mismatch is a separate legacy frame-zero lane, not the canonical full-timebase LSEQ run.
- Drill: QImage composition consumer exists; silent MP4 writer and E1 integration remain outstanding. E4C A/V execution wrapper remains forbidden.

Gate B is not passed by this overlay. The static prequalification review is limited to the exported source bundle, not a fresh live Windows checkout readback. Gate C remains unissued.
