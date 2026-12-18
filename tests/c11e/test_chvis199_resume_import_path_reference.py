from __future__ import annotations
import importlib.util
from pathlib import Path
import unittest

RUNNER = Path(__file__).resolve().parents[2] / "tools" / "c11d" / "e6" / "c11e_smoke18_g4_resume_runner_chvis199_v1.py"
spec = importlib.util.spec_from_file_location("chvis199_runner", RUNNER)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)

class ChallengeImportProgressLabelTests(unittest.TestCase):
    def test_reads_candidate_descriptor_path_not_descriptor_path_key(self):
        data = {
            "invocation": {"selector": "CHALLENGE_001", "variant": "A"},
            "candidate": {"invocation_descriptor_path": "INVOCATION_001.json"},
        }
        self.assertEqual(mod.challenge_import_progress_label(data, 1), "INVOCATION_001.json")

    def test_missing_candidate_label_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "CHVIS199_IMPORT_DESCRIPTOR_LABEL_MISSING:2"):
            mod.challenge_import_progress_label({"invocation": {"selector": "X"}, "candidate": {}}, 2)

    def test_old_nonexistent_invocation_path_key_is_not_used(self):
        data = {"invocation": {"selector": "CHALLENGE_001", "variant": "A"},
                "candidate": {"invocation_descriptor_path": "INVOCATION_001.json"}}
        self.assertNotIn("path", data["invocation"])
        self.assertEqual(mod.challenge_import_progress_label(data, 1), "INVOCATION_001.json")

if __name__ == "__main__":
    unittest.main()
