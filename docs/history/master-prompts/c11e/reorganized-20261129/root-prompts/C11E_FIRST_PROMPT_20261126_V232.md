# C11-E First Prompt V232

We are continuing ChallengeEngine C11-E E6. The artifact scan exclusion installer returned PASS on the operator's Windows host. The immediately following PREPARE_ONLY run failed on a scanner false positive in `tests\C10CPreparePhysicalFixtures.gd`; the one exact match is the C10C fixture `OUTPUT_DIR` string targeting `res://artifacts/qa/physical_smoke/c10c_e2e/definitions`, and the source hash is `A91DAA362D03108B21D9F7C6C1C3A127253B1E86E61F998F3A563DDFFABA57F7`.

Use the supplied surgical overlay. Its exact exception is bound to the file path, full hash and only matching line; all other ignored-artifact references remain forbidden. Install once; run PREPARE_ONLY once; then review fresh hashes and proceed to new authorization and a single Challenge runner launch. No repeated audits, no Git checks, no re-running accepted E4/E5 work, no media regeneration, no authorization reuse.
