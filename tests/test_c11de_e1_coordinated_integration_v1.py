from __future__ import annotations

import ast
import hashlib
import importlib.util
import io
from pathlib import Path
import shutil
import re
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SERVICE = ROOT / "c11c-suite" / "c11c-producer" / "c11e_production_service.py"
GUI = ROOT / "c11c-suite" / "c11c-producer" / "main.py"
CLI = ROOT / "c11c-suite" / "c11c-producer" / "c11e_production_cli.py"
BINDING = ROOT / "tools" / "c11d" / "e6" / "c11de_e1_family_adapter_binding_v1.py"
PREFLIGHT = ROOT / "RUN_C11DE_E1B1_COORDINATED_PREFLIGHT_20261226_V1_2.ps1"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def function_node(tree: ast.AST, name: str) -> ast.FunctionDef:
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name:
            return node
    raise AssertionError(f"missing function: {name}")


def call_names(node: ast.AST) -> set[str]:
    result = set()
    for child in ast.walk(node):
        if isinstance(child, ast.Call):
            if isinstance(child.func, ast.Name):
                result.add(child.func.id)
            elif isinstance(child.func, ast.Attribute):
                result.add(child.func.attr)
    return result


class CoordinatedE1IntegrationStaticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.service_text = read(SERVICE)
        cls.gui_text = read(GUI)
        cls.cli_text = read(CLI)
        cls.binding_text = read(BINDING)
        cls.service_tree = ast.parse(cls.service_text)
        cls.gui_tree = ast.parse(cls.gui_text)
        cls.cli_tree = ast.parse(cls.cli_text)

    def test_all_three_replacement_sources_compile(self):
        for path in (SERVICE, GUI, CLI):
            with self.subTest(path=path.name):
                compile(read(path), str(path), "exec")

    def test_e1_service_pins_and_loads_only_binding_helper(self):
        self.assertIn('FAMILY_ADAPTER_BINDING_SHA256 = "fe533734fc118efbbcaec18a2c26578ab66a2683c2de5521efb904a273c0b37f"', self.service_text)
        loader = function_node(self.service_tree, "_load_family_adapter_binding_module")
        self.assertIn("spec_from_file_location", call_names(loader))
        self.assertNotIn("import_module", call_names(loader))

    def test_e1_builds_and_validates_binding_inside_prepare_service(self):
        prepare = function_node(self.service_tree, "prepare_c11e_production_intent")
        calls = call_names(prepare)
        self.assertIn("build_family_adapter_binding", calls)
        self.assertIn("validate_family_adapter_binding", calls)
        self.assertIn("family_adapter_binding", ast.dump(prepare))
        self.assertIn("NOT_CONNECTED_E1", self.service_text)

    def test_e1_returns_binding_as_adjacent_result_without_intent_mutation(self):
        prepare = function_node(self.service_tree, "prepare_c11e_production_intent")
        dump = ast.dump(prepare)
        self.assertIn('family_adapter_binding', dump)
        self.assertIn('family_adapter_binding_validation', dump)
        self.assertIn("intent_sha256", dump)

    def test_e1_owns_gui_cli_binding_parity_validation(self):
        parity = function_node(self.service_tree, "validate_c11e_family_adapter_binding_gui_cli_parity")
        self.assertIn("validate_gui_cli_binding_parity", call_names(parity))

    def test_gui_loads_hash_pinned_e1_service_not_h2(self):
        loader = function_node(self.gui_tree, "_load_e1_production_service_module")
        self.assertIn("EXPECTED_E1_SERVICE_SHA256", ast.dump(loader))
        self.assertNotIn("_load_h2_family_dispatcher_module", self.gui_text)
        self.assertNotIn("prepare_family_route", self.gui_text)

    def test_gui_consumes_e1_binding_and_cli_binding(self):
        run = function_node(self.gui_tree, "_run_d9_universal_plan")
        calls = call_names(run)
        self.assertIn("prepare_c11e_production_intent", calls)
        self.assertIn("validate_c11e_family_adapter_binding_gui_cli_parity", calls)
        dump = ast.dump(run)
        self.assertIn('family_adapter_binding', dump)
        self.assertIn('e1_family_adapter_binding_gui.json', dump)
        self.assertIn('e1_family_adapter_binding_cli.json', dump)
        self.assertNotIn("prepare_family_route", dump)

    def test_cli_uses_hash_pinned_e1_service_and_returns_binding(self):
        self.assertIn("EXPECTED_E1_SERVICE_SHA256", self.cli_text)
        main = function_node(self.cli_tree, "main")
        calls = call_names(main)
        self.assertIn("prepare_c11e_production_intent", calls)
        dump = ast.dump(main)
        self.assertIn('family_adapter_binding', dump)
        self.assertIn('family_adapter_binding_validation', dump)
        self.assertNotIn("prepare_family_route", dump)

    def test_gui_and_cli_no_longer_load_h2_for_live_e1_path(self):
        self.assertNotIn("_load_h2_family_dispatcher", self.gui_text)
        self.assertNotIn("_load_h2_family_dispatcher", self.cli_text)
        self.assertNotIn("c11de_family_dispatcher_h2_v1", self.gui_text)
        self.assertNotIn("c11de_family_dispatcher_h2_v1", self.cli_text)

    def test_legacy_drill_av_execution_is_hard_held_in_gui_and_cli(self):
        self.assertIn("E4C_AV_EXECUTION_AUTHORIZED = False", self.gui_text)
        self.assertIn("E4C_AV_EXECUTION_AUTHORIZED = False", self.cli_text)
        gui_method = function_node(self.gui_tree, "_run_e4c_drill_av_qualification")
        cli_main = function_node(self.cli_tree, "main")
        self.assertIn("E4C_AV_EXECUTION_AUTHORIZED", ast.dump(gui_method))
        self.assertIn("E4C_AV_EXECUTION_AUTHORIZED", ast.dump(cli_main))
        self.assertNotIn("execute_drill_av_request", self.cli_text)
        self.assertNotIn("self.d9_drill_execute_button.setEnabled(True)", self.gui_text)

    def test_binding_module_does_not_import_family_adapters(self):
        tree = ast.parse(self.binding_text)
        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                imports.append(node.module or "")
        for name in imports:
            self.assertNotIn("c11e_e4c_drill_execution", name)
            self.assertNotIn("c11de_challenge_c_factory", name)
            self.assertNotIn("loop_six_selector_executor", name)

    def test_helper_is_the_only_add_only_new_runtime_module(self):
        self.assertTrue(BINDING.is_file())
        self.assertEqual(hashlib.sha256(BINDING.read_bytes()).hexdigest(), "fe533734fc118efbbcaec18a2c26578ab66a2683c2de5521efb904a273c0b37f")


    def test_e1_service_loads_only_the_hash_pinned_binding_helper_from_project_root(self):
        spec = importlib.util.spec_from_file_location("e1b1_service_loader_test", SERVICE)
        self.assertIsNotNone(spec)
        service = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(service)
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            target = root / "tools" / "c11d" / "e6" / BINDING.name
            target.parent.mkdir(parents=True)
            shutil.copy2(BINDING, target)
            module = service._load_family_adapter_binding_module(root)
            self.assertTrue(callable(module.build_family_adapter_binding))
            self.assertTrue(callable(module.validate_family_adapter_binding))

    def test_cli_legacy_drill_av_flag_fails_before_request_read_or_executor_import(self):
        spec = importlib.util.spec_from_file_location("e1b1_cli_guard_test", CLI)
        self.assertIsNotNone(spec)
        cli = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cli)
        captured = io.StringIO()
        original_stderr = sys.stderr
        try:
            sys.stderr = captured
            result = cli.main(["--request", "THIS_FILE_MUST_NOT_BE_READ.json", "--execute-drill-av"])
        finally:
            sys.stderr = original_stderr
        self.assertEqual(result, 2)
        self.assertIn("blocked in E1B1", captured.getvalue())
        self.assertNotIn("c11e_e4c_drill_execution", sys.modules)



    def test_preflight_runner_bundle_sha_literals_match_all_six_payloads(self):
        runner_text = read(PREFLIGHT)
        block = runner_text.split("$ExpectedBundleFiles = @(", 1)[1].split("\n)", 1)[0]
        entries = re.findall(r"Path = '([^']+)'; Sha256 = '([0-9a-f]{64})'", block)
        self.assertEqual(len(entries), 6)
        for relative_path, expected_sha in entries:
            with self.subTest(path=relative_path):
                payload_path = ROOT.joinpath(*relative_path.replace("\\", "/").split("/"))
                self.assertTrue(payload_path.is_file(), f"missing bundle payload: {relative_path}")
                actual_sha = hashlib.sha256(payload_path.read_bytes()).hexdigest()
                self.assertEqual(actual_sha, expected_sha)

    def test_preflight_runner_protected_sha_literals_are_all_64_chars(self):
        runner_text = read(PREFLIGHT)
        block = runner_text.split("$ExpectedProjectPins = @(", 1)[1].split("\n)", 1)[0]
        entries = re.findall(r"Path = '([^']+)'; Sha256 = '([0-9a-f]+)'", block)
        self.assertEqual(len(entries), 12)
        malformed = [(path, value, len(value)) for path, value in entries if len(value) != 64]
        self.assertEqual(malformed, [])
        pins = dict(entries)
        self.assertEqual(
            pins["definitions\\c11d\\production\\C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json"],
            "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07",
        )
        self.assertIn("$InvalidExpectedProjectPins", runner_text)

    def test_source_pins_are_hash_literals_of_sha256_length(self):
        service_sha = hashlib.sha256(SERVICE.read_bytes()).hexdigest()
        self.assertEqual(len(service_sha), 64)
        self.assertEqual(service_sha, re_find_sha(self.cli_text, "EXPECTED_E1_SERVICE_SHA256"))
        self.assertEqual(service_sha, re_find_sha(self.gui_text, "EXPECTED_E1_SERVICE_SHA256"))


def re_find_sha(text: str, name: str) -> str:
    import re
    matches = re.findall(rf'{name}\s*=\s*["\']([0-9a-f]{{64}})["\']', text)
    if not matches:
        raise AssertionError(f"SHA pin not found: {name}")
    return matches[0]


if __name__ == "__main__":
    unittest.main()
