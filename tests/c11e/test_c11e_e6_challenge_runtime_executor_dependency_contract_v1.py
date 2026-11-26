from __future__ import annotations
import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HELPER = ROOT / "tools/c11d/d9/c11e_e6_challenge_drill_next_gate_prepare_v1.py"
EXECUTOR = ROOT / "tools/c11d/d9/c11e_e6_challenge_runtime_readback_execute_v1.py"

class ChallengeExecutorDependencyContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.helper_text = HELPER.read_text(encoding="utf-8")
        cls.executor_text = EXECUTOR.read_text(encoding="utf-8")
        cls.helper_ast = ast.parse(cls.helper_text)
        cls.executor_ast = ast.parse(cls.executor_text)

    def test_helper_requires_explicit_pinned_runtime_dependencies(self):
        fn = next(n for n in self.helper_ast.body if isinstance(n, ast.FunctionDef) and n.name == "validate_artifact_scan_exclusion")
        arg_names = [a.arg for a in fn.args.args]
        self.assertEqual(arg_names, ["root", "challenge_runtime_dependencies"])

    def test_executor_passes_manifest_dependency_pins_to_helper(self):
        fn = next(n for n in self.executor_ast.body if isinstance(n, ast.FunctionDef) and n.name == "validate_auth")
        assignments = [n for n in ast.walk(fn) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "active_artifact_exclusion" for t in n.targets)]
        self.assertEqual(len(assignments), 1)
        call = assignments[0].value
        self.assertIsInstance(call, ast.Call)
        self.assertIsInstance(call.func, ast.Name)
        self.assertEqual(call.func.id, "validate_artifact_scan_exclusion")
        self.assertEqual(len(call.args), 2)
        self.assertIsInstance(call.args[0], ast.Name)
        self.assertEqual(call.args[0].id, "project")
        dep_arg = call.args[1]
        self.assertIsInstance(dep_arg, ast.Call)
        self.assertIsInstance(dep_arg.func, ast.Attribute)
        self.assertEqual(dep_arg.func.attr, "get")
        self.assertIsInstance(dep_arg.func.value, ast.Name)
        self.assertEqual(dep_arg.func.value.id, "manifest")
        self.assertEqual(ast.literal_eval(dep_arg.args[0]), "source_dependency_pins")

    def test_collect_and_runtime_validation_use_same_closure_contract(self):
        prep_tree = self.helper_ast
        collect_fn = next(n for n in prep_tree.body if isinstance(n, ast.FunctionDef) and n.name == "collect")
        calls = [n for n in ast.walk(collect_fn) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "validate_artifact_scan_exclusion"]
        self.assertEqual(len(calls), 1)
        self.assertEqual(len(calls[0].args), 2)

    def test_validation_failure_occurs_before_one_shot_consumption(self):
        run_fn = next(n for n in self.executor_ast.body if isinstance(n, ast.FunctionDef) and n.name == "run")
        validate_lines = [n.lineno for n in ast.walk(run_fn) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "validate_auth"]
        marker_lines = [n.lineno for n in ast.walk(run_fn) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "consumed_auth_marker" for t in n.targets)]
        self.assertEqual(len(validate_lines), 1)
        self.assertEqual(len(marker_lines), 1)
        self.assertLess(validate_lines[0], marker_lines[0])

if __name__ == "__main__":
    unittest.main(verbosity=2)
