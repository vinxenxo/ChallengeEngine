import hashlib
import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[2] / "tools" / "c11d" / "e6" / "c11de_h4_source_inventory_preflight_v1.py"
SPEC = importlib.util.spec_from_file_location("h4_source_inventory", MODULE_PATH)
H4 = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(H4)


class H4SourceInventoryTests(unittest.TestCase):
    def test_windows_checkout_absolute_path_maps_to_project_relative(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            target = root / "artifacts" / "x.bin"
            target.parent.mkdir()
            target.write_bytes(b"abc")
            mapped = H4.safe_project_path(
                root,
                r"C:\Users\operator\Projects\ChallengeEngineV01_STATELESS\artifacts\x.bin",
            )
            self.assertEqual(mapped, target.resolve())

    def test_outside_absolute_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(H4.AuditError):
                H4.safe_project_path(Path(td), r"D:\other\outside.bin")

    def test_file_identity_hash_and_size_pass_without_mutation(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            target = root / "source.bin"
            target.write_bytes(b"smoke18-source")
            expected = hashlib.sha256(b"smoke18-source").hexdigest()
            before = list(root.iterdir())
            result = H4.inspect_file(root, "source.bin", expected, len(b"smoke18-source"), "fixture")
            after = list(root.iterdir())
            self.assertEqual(result["status"], "PASS")
            self.assertEqual(before, after)

    def test_loop_audio_schema_supports_legacy_wav_a_wav_b_pair(self):
        row = {
            "music": {"asset_identity_evidence": {
                "wav_a": {"path": "a.wav", "sha256": "a" * 64, "bytes": 10},
                "wav_b": {"path": "b.wav", "sha256": "b" * 64, "bytes": 11},
            }}
        }
        assets = H4.loop_audio_assets(row)
        self.assertEqual([x["path"] for x in assets], ["a.wav", "b.wav"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
