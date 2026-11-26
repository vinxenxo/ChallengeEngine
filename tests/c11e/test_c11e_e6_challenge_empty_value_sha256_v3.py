from __future__ import annotations
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "tools" / "c11d" / "d9" / "C11EChallengeLiveEditorialConsumer.gd"
FIXTURE = ROOT / "tests" / "c11e" / "fixtures" / "e6_challenge_001_a_empty_value_sha256_fixture_v3.json"
EMPTY_SHA256 = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"

class EmptyValueSha256RegressionV3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = SOURCE.read_text(encoding="utf-8")
        cls.fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_empty_buffer_guard_precedes_hashing_context_creation(self):
        body = self.source.split("func _sha256_bytes(value: PackedByteArray) -> String:", 1)[1]
        self.assertLess(body.index("if value.size() == 0:"), body.index("var hashing := HashingContext.new()"))

    def test_empty_buffer_returns_standard_sha256_empty_digest(self):
        body = self.source.split("func _sha256_bytes(value: PackedByteArray) -> String:", 1)[1]
        self.assertIn(f'return "{EMPTY_SHA256}"', body)
        self.assertEqual(hashlib.sha256(b"").hexdigest(), EMPTY_SHA256)

    def test_zero_length_buffer_never_reaches_hashing_context_update(self):
        body = self.source.split("func _sha256_bytes(value: PackedByteArray) -> String:", 1)[1]
        guard = body.index("if value.size() == 0:")
        returned = body.index(f'return "{EMPTY_SHA256}"', guard)
        update = body.index("hashing.update(value)")
        self.assertLess(guard, returned)
        self.assertLess(returned, update)

    def test_nonempty_hashing_context_path_is_preserved(self):
        body = self.source.split("func _sha256_bytes(value: PackedByteArray) -> String:", 1)[1]
        self.assertIn("hashing.start(HashingContext.HASH_SHA256)", body)
        self.assertIn("hashing.update(value)", body)
        self.assertIn("hashing.finish().hex_encode()", body)

    def test_text_hash_still_uses_utf8_byte_helper(self):
        self.assertIn("func _sha256_text(value: String) -> String:\n    return _sha256_bytes(value.to_utf8_buffer())", self.source)

    def test_envelope_hash_comparison_is_not_bypassed_for_empty_values(self):
        line = 'if str(field.get("value_sha256", "")) != _sha256_text(effective_value):'
        self.assertIn(line, self.source)
        self.assertNotIn('if effective_value.is_empty():\n            continue', self.source)

    def test_real_challenge_001_a_fixture_has_five_correct_empty_hashes(self):
        rows = self.fixture["fields"]
        empty_rows = [r for r in rows if r.get("effective_value", "") == ""]
        self.assertEqual(len(rows), 6)
        self.assertEqual(len(empty_rows), 5)
        self.assertTrue(all(r["value_sha256"] == EMPTY_SHA256 for r in empty_rows))
        self.assertTrue(all(hashlib.sha256(r.get("effective_value", "").encode("utf-8")).hexdigest() == r["value_sha256"] for r in rows))

    def test_fixture_preserves_omitted_empty_semantics_and_nonempty_cta(self):
        rows = {r["field"]: r for r in self.fixture["fields"]}
        for name in ("title", "subtitle", "player_name", "challenge_label", "language"):
            self.assertEqual(rows[name]["disposition"], "OMITTED_EMPTY")
            self.assertEqual(rows[name]["effective_value"], "")
        self.assertEqual(rows["call_to_action"]["effective_value"], "PROBAR DESAFÍO")
        self.assertEqual(rows["call_to_action"]["disposition"], "READY_FOR_ISOLATED_TEST_PIXEL_DRAW")

    def test_fixture_bytes_match_the_archived_real_envelope(self):
        self.assertEqual(hashlib.sha256(FIXTURE.read_bytes()).hexdigest(),
                         "be8ef0d780cf2a886473953d14b9d13603f4f1df220c1461919c952cdc1ae802")

if __name__ == "__main__":
    unittest.main(verbosity=2)
