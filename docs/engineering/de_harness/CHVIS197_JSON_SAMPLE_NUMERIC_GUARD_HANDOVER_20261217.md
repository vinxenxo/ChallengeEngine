# CHVIS197 — Godot JSON numeric sample-frame guard

Date: 2026-12-17
Status: PREPARED / P13 18-of-18 / P14 final manifest bound / runtime held.

## Incident

CHVIS195 preflight passed. Its first windowed Godot invocation opened and closed before producing images. The V10 process log identified `CHVIS195_PRE_RUNTIME_BLOCK=INVOCATION_SAMPLE_FRAME_INVALID_OR_DUPLICATE` at controller line 275. The descriptor contains valid unique samples `[0, 209, 419, 420, 479, 539]` and six aligned assertion dictionaries. The branch failed because the controller required `TYPE_INT`. Godot JSON parses JSON numbers as floats by design; integer-form JSON values therefore arrive as `TYPE_FLOAT`.

## CHVIS197 correction

The controller validates a sample as `TYPE_INT` or `TYPE_FLOAT`, converts it to a float, and requires a finite-range, integral, nonnegative value no greater than 2,147,483,647. It then converts to an integer for duplicate detection and dictionary indexing. The assertion `source_frame` is checked with the same numeric rule and must match exactly. Fractional, negative, nonfinite, over-range, duplicate, nonnumeric or mismatched values still fail before runtime authorization.

The runner now checks the same contract against all 18 descriptors before writing the one-shot marker and confirms that the controller source contains the matching Godot numeric guard. A small regression suite covers integral numeric floats, valid zero, fractional values, negatives, duplicates, booleans, nonfinite values, and assertion-frame mismatch.

## Preservation / scope

All 18 sample frame arrays and assertions are preserved byte-semantically as JSON values. The scenarios, gameplay seeds, music seed matrix, configs, editorial envelopes, exact functional arguments, capture pipeline, D composition logic, and visual output scope are unchanged. Only run identity, versioned controller/scene/runner paths and hashes, P13/P14 bindings, and the fresh output root change. Loop LSEQ direct capture, QImage_SmoothTransformation, colorimetry UNDECLARED, and Drill FFmpeg video-only RGB24 pipe decode remain unchanged.

No G0–G3, D-only, Loop or Drill audits are repeated. CHVIS193/194/195 failed one-shots and their evidence are preserved; never retry or clear those markers. CHVIS197 is a fresh one-shot. No Godot, QImage, FFmpeg or audio work is performed by the installer.

## Operator next step

Install the ADD_ONLY overlay with the supplied materializer using its validate-only, apply pass 1 and apply pass 2 modes. Then run the CHVIS197 runner once in preflight-only mode. Stop if the new output shows `CHVIS197_JSON_SAMPLE_NUMERIC_CONTRACT=PASS; 18/18` and `G4_PREFLIGHT_ONLY=PASS`; the execute step requires the operator's separate explicit go-ahead. Do not execute CHVIS197 from this package until the preflight is reported.
