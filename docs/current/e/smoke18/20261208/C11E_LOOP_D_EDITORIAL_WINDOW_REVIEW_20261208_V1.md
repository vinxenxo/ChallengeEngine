# Loop D editorial field-window review V1

## Candidate policy

For each of the six continuous LSEQ sequences, the static proposal maps non-empty `title`, `subtitle`, and `call_to_action` to a full continuous half-open window `[0, frame_count)`. `language` remains metadata-only. No loop cycle, beat, exercise phase or subphase is inferred.

| Row | Frames | Title/subtitle | CTA | Language |
|---|---:|---|---|---|
| E6-L-01 | 660 | `[0,660)` | `[0,660)` | metadata only |
| E6-L-02 | 690 | `[0,690)` | `[0,690)` | metadata only |
| E6-L-03 | 660 | `[0,660)` | `[0,660)` | metadata only |
| E6-L-04 | 600 | `[0,600)` | `[0,600)` | metadata only |
| E6-L-05 | 690 | `[0,690)` | `[0,690)` | metadata only |
| E6-L-06 | 690 | `[0,690)` | `[0,690)` | metadata only |

The review fixture copy remains `E6 · BUCLE EN PRUEBA`, `SECUENCIA VISUAL EN PRUEBA`, and `REPETIR BUCLE`; line breaks, if any, are D-owned layout decisions and must not mutate source text values or hashes.

## Ownership and bridge finding

- Universal editorial model allows the four existing fields for Visual Loops; `title`, `subtitle`, `call_to_action` are candidate visible fields and `language` is metadata-only.
- `C11E_E4B_LOOP_EDITORIAL_COMPOSITION_PROPOSAL_V1.json` remains `PROPOSED_NOT_APPROVED_NOT_RENDERER_INPUT`.
- D9.10 bridge remains `PLANNING_ONLY_NOT_RENDERABLE` and explicitly states `FUTURE_D_RENDERER_BINDER_NOT_DEFINED`.
- The D-only adapter produces a hash-bound `PREPARED_NOT_DISPATCHED_RENDERER_DISABLED` envelope; it emits no renderer-native input and does not dispatch.
- D Loop/Drill field-window proposal remains `PROPOSED_NOT_APPROVED`; its approval booleans remain false.

**Decision:** retain `field_ownership=HOLD_UNCHANGED`, `field_visibility_window=NOT_APPROVED_NOT_BOUND`, `renderer_visible_fields_bound=0`, and `text_draw_authorized=false`. V5 prepares six proposed windows for review only. It does not bind or activate them.
