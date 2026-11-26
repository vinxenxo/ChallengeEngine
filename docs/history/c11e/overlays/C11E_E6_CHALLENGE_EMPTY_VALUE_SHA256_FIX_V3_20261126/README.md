# Historical overlay record — C11E E6 empty-value SHA fix V3

Package: `C11E_E6_CHALLENGE_EMPTY_VALUE_SHA256_FIX_V3_20261126`.

V3 retains the exact Consumer postimage `c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc` and nine focused tests. It corrects V2's installer transaction defect: V2 staged 9/9 but `File.Replace` threw because the backup pathname argument was `$null`. V3 supplies and validates a unique same-directory backup file, restores that file on rollback and only removes it after a verified transaction/receipt.

V2's subsequent PREPARE_ONLY run `E6CDPREP_20261126T153314Z_FC3795F6` was performed after installation failed and used the source preimage; its manifest is retired. V3's single runner enforces install PASS before fresh PREPARE_ONLY and verifies all 12 dependency pins include the Consumer postimage.

No Godot, audio, media, FFmpeg, FFprobe, mux, renderer, dispatch, authorization consumption, acceptance or release promotion occurs in this overlay. Smoke18 remains 18 top-level rows, 6/6/6. E6 accepted 0; release authority NONE.
