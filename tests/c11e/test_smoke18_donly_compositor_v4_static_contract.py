from __future__ import annotations

import ast
import collections.abc
import unittest
from pathlib import Path


class CompositorAuthorizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[2]
        source_path = root / "tools" / "c11d" / "d9" / "c11e_smoke18_donly_qimage_pixel_compositor_v4.py"
        source = source_path.read_text(encoding="utf-8-sig")
        tree = ast.parse(source, filename=str(source_path))
        node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "require_g4_one_shot_authorization")
        isolated = ast.Module(body=[node], type_ignores=[])
        code = compile(ast.fix_missing_locations(isolated), str(source_path), "exec")
        cls.globals = {
            "Mapping": collections.abc.Mapping,
            "Any": object,
            "EXPECTED_ROWS": {
                "E6-L-01": {"family": "visual_loops"},
                "E6-DR-01": {"family": "visual_drills"},
            },
            "POLICY_V6_SHA256": "a" * 64,
            "MATRIX_FILE_SHA256": "b" * 64,
            "MATRIX_INTERNAL_SHA256": "c" * 64,
            "Smoke18QImageCompositorError": ValueError,
        }
        exec(code, cls.globals)
        cls.validate = staticmethod(cls.globals["require_g4_one_shot_authorization"])

    def valid_authorization(self, family="visual_loop", scenario="E6-L-01"):
        return {
            "schema": "C11E-D4-8-SMOKE18-ONE-SHOT-EXECUTION-AUTHORIZATION-V1",
            "status": "APPROVED_ONE_SHOT_EXECUTION",
            "authorization_state": "ISSUED_NOT_CONSUMED",
            "purpose": "TEST_ONLY_G4_VISUAL_ONLY",
            "policy_sha256": "a" * 64,
            "matrix_v5_sha256": "b" * 64,
            "matrix_v5_row_root_sha256": "c" * 64,
            "process_owner": "E1_ONLY",
            "qualification_receipt_sha256": "d" * 64,
            "qualification_receipt_sidecar_sha256": "e" * 64,
            "execution_manifest_sha256": "f" * 64,
            "fresh_one_shot_run_id": "SYNTHETIC-ONE-SHOT",
            "expires_at": "2099-01-01T00:00:00Z",
            "operator_approval": {"approval_id": "SYNTHETIC", "approval_record_sha256": "1" * 64},
            "authorized_scenarios": [scenario],
            "families": {
                family: {
                    "included": True,
                    "scenario_ids": [scenario],
                    "executable_path": "C:/synthetic/tool.exe",
                    "executable_sha256": "2" * 64,
                    "process_count": 1,
                    "argv_allowlist": [["--synthetic"]],
                    "input_allowlist": [{"path": "synthetic-input", "sha256": "3" * 64}],
                    "output_allowlist": [{"path": "synthetic-output", "cardinality": 1}],
                }
            },
            "execution_controls": {
                "concurrency": 1,
                "stop_first_failure": True,
                "same_run_retry": False,
                "preserve_partial_outputs_and_logs": True,
                "timeout_seconds": 1,
            },
            "side_effect_denylist": ["audio/PCM", "mux", "dispatch", "BatchId", "release", "production promotion"],
            "side_effect_allowlist": ["synthetic-only"],
        }

    def test_exact_family_scoped_authorization_passes(self):
        result = self.validate(self.valid_authorization(), "E6-L-01")
        self.assertEqual(result["family"], "visual_loop")
        self.assertEqual(result["scenario_id"], "E6-L-01")

    def test_approval_base_alone_is_not_execution_authorization(self):
        with self.assertRaises(ValueError):
            self.validate(None, "E6-L-01")

    def test_wrong_policy_hash_fails(self):
        auth = self.valid_authorization()
        auth["policy_sha256"] = "9" * 64
        with self.assertRaises(ValueError):
            self.validate(auth, "E6-L-01")

    def test_family_not_included_fails(self):
        auth = self.valid_authorization()
        auth["families"]["visual_loop"]["included"] = False
        with self.assertRaises(ValueError):
            self.validate(auth, "E6-L-01")

    def test_scenario_must_be_allowlisted_for_its_family(self):
        auth = self.valid_authorization()
        auth["families"]["visual_loop"]["scenario_ids"] = ["E6-L-02"]
        with self.assertRaises(ValueError):
            self.validate(auth, "E6-L-01")

    def test_retry_or_concurrency_weakening_fails(self):
        auth = self.valid_authorization()
        auth["execution_controls"]["same_run_retry"] = True
        with self.assertRaises(ValueError):
            self.validate(auth, "E6-L-01")

    def test_missing_denylist_item_fails(self):
        auth = self.valid_authorization()
        auth["side_effect_denylist"].remove("audio/PCM")
        with self.assertRaises(ValueError):
            self.validate(auth, "E6-L-01")


class V4StaticContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[2]
        cls.source = (root / "tools" / "c11d" / "d9" / "c11e_smoke18_donly_qimage_pixel_compositor_v4.py").read_text(encoding="utf-8-sig")
        cls.tree = ast.parse(cls.source)

    def test_policy_and_approval_pins_are_additive(self):
        constants = {}
        for node in self.tree.body:
            if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                try:
                    constants[node.targets[0].id] = ast.literal_eval(node.value)
                except Exception:
                    pass
        self.assertEqual(constants.get("POLICY_V6_SHA256"), "ee81773173890f31c8e8dfc4758da3cf41d2bcdf7682739ba81ef98fe6946587 ".strip())
        self.assertEqual(constants.get("V6_REVIEW_ZIP_SHA256"), "3407211ffcc6eaa1515e9f9850279cd97f21df48f8cb34d50ba1074a0ca70928 ".strip())
        self.assertIn("20270101_v6_approval", constants.get("POLICY_REL", ""))
        self.assertIn("OPERATOR_APPROVAL_RECORD", constants.get("APPROVAL_RECORD_REL", ""))
        self.assertNotEqual(constants.get("POLICY_V6_SHA256"), "246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d")

    def test_loop_requires_colorimetry_before_qt(self):
        fn = next(n for n in self.tree.body if isinstance(n, ast.FunctionDef) and n.name == "compose_loop_frame")
        calls = [n.func.id for n in ast.walk(fn) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)]
        self.assertIn("require_loop_colorimetry_resolution", calls)
        self.assertIn("require_g4_one_shot_authorization", calls)
        self.assertIn("_require_qt_and_e4c", calls)
        self.assertIn("SmoothTransformation", self.source)

    def test_v4_declares_no_process_or_filesystem_execution_api(self):
        imports = []
        call_names = []
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Import):
                imports.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                imports.append(node.module or "")
            elif isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    call_names.append(node.func.id)
                elif isinstance(node.func, ast.Attribute):
                    call_names.append(node.func.attr)
        joined_imports = " ".join(imports).lower()
        self.assertNotIn("subprocess", joined_imports)
        self.assertNotIn("qt.multimedia", joined_imports)
        self.assertNotIn("godot_cpp", joined_imports)
        self.assertNotIn("popen", [x.lower() for x in call_names])
        self.assertNotIn("run", [x.lower() for x in call_names])

    def test_d910_binding_schema_and_status_are_still_consumed(self):
        self.assertIn("C11E-SMOKE18-D9.10-D-ONLY-COMPOSITION-BINDING-V1", self.source)
        self.assertIn("PREPARATION_ONLY_D_ONLY_COMPOSITION_BINDING_NOT_RENDERER_INPUT", self.source)
        self.assertIn("renderer_input_emitted", self.source)



if __name__ == "__main__":
    unittest.main()
