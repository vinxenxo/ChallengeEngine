import importlib.util
import json
import os
import tempfile
import unittest
from pathlib import Path

ADAPTER_PATH = os.environ.get("C11E_ATTEMPT3_ADAPTER_PATH")
if not ADAPTER_PATH:
    raise RuntimeError("C11E_ATTEMPT3_ADAPTER_PATH is required")
spec = importlib.util.spec_from_file_location("c11e_attempt3_adapter_under_test", ADAPTER_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class Attempt3RendererFixTests(unittest.TestCase):
    def make_spec(self, root: Path):
        run_root = root / "run"
        capture_root = run_root / "captures"
        capture_root.mkdir(parents=True)
        spec_path = root / "capture_spec.json"
        spec_path.write_text(json.dumps({"output_root": str(capture_root), "selectors": []}), encoding="utf-8")
        return spec_path, run_root

    def test_capture_removes_headless(self):
        with tempfile.TemporaryDirectory() as td:
            spec_path, _ = self.make_spec(Path(td))
            argv, _, _ = module.build_windowed_capture_argv(["godot.exe", "--headless", "--path", "P", "--script", "S"], {"C11E_L4_CAPTURE_SPEC": str(spec_path)})
            self.assertNotIn("--headless", argv)

    def test_capture_selects_windows_display_driver(self):
        with tempfile.TemporaryDirectory() as td:
            spec_path, _ = self.make_spec(Path(td))
            argv, _, _ = module.build_windowed_capture_argv(["godot.exe", "--headless", "--path", "P", "--script", "S"], {"C11E_L4_CAPTURE_SPEC": str(spec_path)})
            self.assertEqual(argv[argv.index("--display-driver") + 1], "windows")

    def test_capture_selects_gl_compatibility(self):
        with tempfile.TemporaryDirectory() as td:
            spec_path, _ = self.make_spec(Path(td))
            argv, _, _ = module.build_windowed_capture_argv(["godot.exe", "--headless", "--path", "P", "--script", "S"], {"C11E_L4_CAPTURE_SPEC": str(spec_path)})
            self.assertEqual(argv[argv.index("--rendering-method") + 1], "gl_compatibility")

    def test_capture_keeps_audio_dummy(self):
        with tempfile.TemporaryDirectory() as td:
            spec_path, _ = self.make_spec(Path(td))
            argv, _, _ = module.build_windowed_capture_argv(["godot.exe", "--headless", "--path", "P", "--script", "S"], {"C11E_L4_CAPTURE_SPEC": str(spec_path)})
            self.assertEqual(argv[argv.index("--audio-driver") + 1], "Dummy")

    def test_import_argv_is_not_touched_by_capture_builder(self):
        with self.assertRaises(module.RepairAdapterError):
            module.build_windowed_capture_argv(["godot.exe", "--headless", "--editor", "--import", "--quit"], {})

    def test_live_log_and_trace_are_created_under_run_root(self):
        with tempfile.TemporaryDirectory() as td:
            spec_path, run_root = self.make_spec(Path(td))
            _, live_log, trace = module.build_windowed_capture_argv(["godot.exe", "--headless", "--path", "P", "--script", "S"], {"C11E_L4_CAPTURE_SPEC": str(spec_path)})
            self.assertEqual(live_log.parent, run_root)
            self.assertTrue(trace.is_file())
            obj = json.loads(trace.read_text(encoding="utf-8"))
            self.assertFalse(obj["headless"])

    def test_missing_headless_flag_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            spec_path, _ = self.make_spec(Path(td))
            with self.assertRaises(module.RepairAdapterError):
                module.build_windowed_capture_argv(["godot.exe", "--path", "P", "--script", "S"], {"C11E_L4_CAPTURE_SPEC": str(spec_path)})

    def test_duplicate_headless_flag_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            spec_path, _ = self.make_spec(Path(td))
            with self.assertRaises(module.RepairAdapterError):
                module.build_windowed_capture_argv(["godot.exe", "--headless", "--headless", "--path", "P", "--script", "S"], {"C11E_L4_CAPTURE_SPEC": str(spec_path)})

    def test_existing_trace_collision_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            spec_path, run_root = self.make_spec(Path(td))
            (run_root / "godot_capture_launch.json").write_text("{}", encoding="utf-8")
            with self.assertRaises(module.RepairAdapterError):
                module.build_windowed_capture_argv(["godot.exe", "--headless", "--path", "P", "--script", "S"], {"C11E_L4_CAPTURE_SPEC": str(spec_path)})

if __name__ == "__main__":
    unittest.main()
