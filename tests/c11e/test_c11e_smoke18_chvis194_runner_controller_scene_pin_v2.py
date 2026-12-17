from __future__ import annotations
import hashlib, importlib.util, pathlib, tempfile, unittest

RUNNER = pathlib.Path(__file__).resolve().parents[2] / "tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis194_v2.py"
spec = importlib.util.spec_from_file_location("chvis194_runner_v2_under_test", RUNNER)
runner = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(runner)

class TestCHVIS194ControllerScenePins(unittest.TestCase):
    def test_current_chvis194_hashes_pass_even_when_historical_chvis193_pins_differ(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            c_rel = "tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS194.gd"
            s_rel = "tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS194.tscn"
            c = root / c_rel; s = root / s_rel
            c.parent.mkdir(parents=True)
            c.write_bytes(b"CHVIS194 controller fixture")
            s.write_bytes(b"CHVIS194 scene fixture")
            ch = {
                "controller_path": c_rel, "scene_path": s_rel,
                "controller_sha256": hashlib.sha256(c.read_bytes()).hexdigest(),
                "scene_sha256": hashlib.sha256(s.read_bytes()).hexdigest(),
                "chvis193_controller_sha256": "legacy-controller-hash-must-not-be-read",
                "chvis193_scene_sha256": "legacy-scene-hash-must-not-be-read",
            }
            self.assertEqual(runner.verify_chvis194_controller_scene_pins(root, {"challenge": ch}),
                             (ch["controller_sha256"], ch["scene_sha256"]))

    def test_current_controller_pin_mismatch_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            c_rel = "tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS194.gd"
            s_rel = "tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS194.tscn"
            c = root / c_rel; s = root / s_rel
            c.parent.mkdir(parents=True)
            c.write_bytes(b"CHVIS194 controller fixture")
            s.write_bytes(b"CHVIS194 scene fixture")
            ch = {"controller_path": c_rel, "scene_path": s_rel,
                  "controller_sha256": "0"*64,
                  "scene_sha256": hashlib.sha256(s.read_bytes()).hexdigest()}
            with self.assertRaisesRegex(RuntimeError, "CHVIS194_CONTROLLER_OR_SCENE_PIN_MISMATCH"):
                runner.verify_chvis194_controller_scene_pins(root, {"challenge": ch})

if __name__ == "__main__": unittest.main(verbosity=2)
