# C11E Next Window Start Prompt V326 — V2 Windows validation / R4.4 design

Start from Master Handover V101 and Continuation Master V94 in this documentary overlay.

1. Validate `C11DE_H4_CHALLENGE_VIEWPORT_CAPTURE_CANDIDATE_V2.zip` SHA-256 `45e61243df0f49cf7b113f1c8788dac77a5af3e6129e8b2778dc1cb14ff46c79` and its sidecar. Extract to a fresh Downloads folder outside checkout.
2. Set `PYTHONDONTWRITEBYTECODE=1`; run its 13 unittest tests with pinned Python 3.13.14. Run `validate_candidate_v2.py --check-project-pins` against the active checkout. Expected `SOURCE_PINS=33/33`; stop on drift/conflict.
3. Do not compile/run Godot or write PNG. The candidate is not installed and has no process owner.
4. Resolve six R4.3 D envelope geometry blockers (`player_name`, `challenge_label`); issue fresh, hash-bound envelopes. V2 intentionally rejects current R4.3 envelopes.
5. Design H1 R4.4 PREPARE_ONLY and E1 binding V2; preserve R4.3 and H2 V1. Do not reuse Movie Maker, AVI launcher, 30fps or proposed 2*k mapping.
6. Prepare one coordinated versioned successor for E1 service + GUI + CLI + binding helper. E1 sole child-process owner with OS inter-process lock; GUI/CLI no QProcess or parallel launcher. Do not install source replacements without explicit operator authorization.
7. D9/G5 runtime remains unauthorized. Release authority NONE.
