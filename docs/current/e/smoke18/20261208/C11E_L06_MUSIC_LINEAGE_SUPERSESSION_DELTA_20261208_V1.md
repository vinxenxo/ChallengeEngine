# L06 music lineage — supersession delta V1 (8 December 2026)

## Decision update

The L06 music-source blocker recorded in the earlier static layout candidate is superseded **only for source lineage and native-WAV identity** by the V4 operator evidence:

- Run: `L22_191801_27ABF3`.
- Both A/B jobs are `c11c_geometric_waves_v1 / interference_plane`, gameplay seed `100002`, profile `CIRCUIT_PULSE`, music seed `500002`.
- `loop22_run_manifest.json`, `loop22_av_report.json`, and `loop22_av_process_receipt.json` are byte/SHA pinned in the V4 audit.
- The AV rows point from `C11CSafeAmbient.py` to the exact `native_audio/geometric/{A,B}/...R02..._native_44100.wav` paths and carry the same profile/seed context.
- The native A/B files both rehash to `8f3c5276ad21cc6fb28f75cdab14fbc2877262b841348496a792eb900df6f874`, 4,057,244 bytes.
- Both actual RIFF headers report PCM, stereo, 44,100 Hz, 16-bit, 23.0 seconds; the full WAV bytes were SHA-256 hashed, but sample data was not decoded.
- Generator, helper, profile and run/authoring metadata pins pass pre/post in the separate L06 report.

## Scope and non-effects

This supersedes only the stale `STANDALONE_WAV_PATH_AND_SHA_NOT_LOCATED_IN_REVIEWED_EVIDENCE` / `L06_NOT_COVERED` disposition. The old five-row R1V report remains correct for its selected scope (L01–L05); it is not retroactively changed to 6/6. L06 now has its own passing source-lineage/identity report.

This does not grant E6 acceptance, a new human listening review, audio decode, playback, generation, mix, AAC extraction, mux, FFmpeg/FFprobe, renderer execution or release authority. It does not alter the visual source decision: `LSEQ_DIRECT_CAPTURE` remains the sole canonical D input for all six Loop rows. Historical MP4, `delivery_pcm`, and prior composite frames are not visual-source fallbacks.

**Current result:** L06 family-music source lineage and native A/B identity are established; downstream E6 A/V synchronization and final delivery QA remain open.
