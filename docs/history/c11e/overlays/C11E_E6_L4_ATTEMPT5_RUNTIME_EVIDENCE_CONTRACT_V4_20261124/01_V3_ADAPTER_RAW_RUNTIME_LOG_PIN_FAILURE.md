# Historical incident — Attempt5 Pin Correction V3 adapter raw runtime log pin

On 2026-11-24, V3 install passed 14/14 with 25/25 tests. The V3 runner accepted the exact V4 policy/manifest approvals and fresh scope consent, then its adapter preflight failed before authorization creation and before Godot. Exact message: `PINNED_SHA256_MISMATCH:.../godot_capture.stdout.log`.

Cause: V3 installer classified runtime logs as mutable/semantic, but the adapter still listed Attempt3 and Attempt4 `godot_capture.stdout.log`, `godot_capture.stderr.log`, `godot_capture.live.log` and `godot_capture_launch.json` in raw SHA pin dictionaries. Attempt4 stdout actual digest was `9a7f34a8bd16608418dfc34a543afc6d706dc5ecc741cc7f1fa9d624e94dc414`; embedded constant had a one-character transposition. Correct response is not to update the digest. V4 removes all mutable runtime files from exact pin maps and validates them semantically, while retaining exact hashes for immutable receipts/reports/closure/image records.

No Godot launch, no selector captures, no QImage, and no E6 acceptance in this run.
