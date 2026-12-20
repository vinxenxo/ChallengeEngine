from __future__ import annotations
import ast
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROPOSAL = ROOT / "proposal" / "c11c-suite" / "c11c-producer"
MAIN = (PROPOSAL / "main.py").read_text(encoding="utf-8")
CLI = (PROPOSAL / "c11e_production_cli.py").read_text(encoding="utf-8")


def method_source(source: str, method_name: str) -> str:
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == method_name:
            return ast.get_source_segment(source, node) or ""
    raise AssertionError(f"Method not found: {method_name}")


class H2GuiCliWiringCandidateTests(unittest.TestCase):
    def test_candidate_python_files_parse(self):
        ast.parse(MAIN)
        ast.parse(CLI)

    def test_gui_uses_shared_h2_facade_for_gui_origin(self):
        method = method_source(MAIN, "_run_d9_universal_plan")
        self.assertIn("prepare_family_route(", method)
        self.assertIn('origin="GUI"', method)
        self.assertIn('h2_route_parity = h2_dispatcher.validate_gui_cli_parity(', method)

    def test_cli_uses_same_h2_facade_and_returns_route_plan(self):
        self.assertIn("prepare_family_route(raw, root, origin=args.origin)", CLI)
        self.assertIn('"route_plan": route_plan', CLI)
        self.assertIn("_assert_h2_route_plan_integrity(route_plan, h2_dispatcher)", CLI)

    def test_gui_loop_selection_preserves_explicit_subtype_id(self):
        method = method_source(MAIN, "_d9_universal_selection_input")
        self.assertIn('if content_type == "visual_loops":', method)
        self.assertIn('selection["subtype_id"] = str(subtype_id)', method)
        self.assertIn('if subtype_id not in (None, ""):', method)

    def test_gui_persists_both_route_plans_and_receipt(self):
        method = method_source(MAIN, "_run_d9_universal_plan")
        self.assertIn('"h2_gui_route_plan.json"', method)
        self.assertIn('"h2_cli_route_plan.json"', method)
        self.assertIn('"h2_gui_cli_route_parity.json"', method)
        self.assertIn('"h2_family_dispatch_receipt.json"', method)

    def test_both_callers_pin_h2_resolver_and_enforce_project_containment(self):
        expected = "36f7b866a079ada7753b0d6c865d99796b05e95bdcd21623e442dab84a63b597"
        self.assertIn(expected, MAIN)
        self.assertIn(expected, CLI)
        self.assertIn("resolved.relative_to(PROJECT.resolve(strict=True))", MAIN)
        self.assertIn("resolved.relative_to(root.resolve(strict=True))", CLI)

    def test_route_plan_integrity_enforces_self_hash_and_fail_closed_flags(self):
        for source in (MAIN, CLI):
            self.assertIn("dispatcher.canonical_hash(unsigned)", source)
            self.assertIn('"dispatch_authorized"', source)
            self.assertIn('"adapter_invoked"', source)
            self.assertIn('"media_created"', source)
            self.assertIn('"release_authority"', source)

    def test_h2_parity_is_a_gate_for_gui_cli_overall_pass(self):
        method = method_source(MAIN, "_run_d9_universal_plan")
        self.assertIn('h2_route_parity["status"] == "PASS_H2_GUI_CLI_ROUTE_PARITY_PREPARE_ONLY"', method)
        self.assertIn('parity["h2_family_route"]', method)

    def test_legacy_drill_av_branch_remains_present_and_separate(self):
        self.assertIn('"--execute-drill-av"', CLI)
        self.assertIn("execute_drill_av_request", CLI)
        self.assertIn('if args.execute_drill_av:', CLI)

    def test_no_service_or_h2_resolver_replacement_is_proposed(self):
        forbidden = [
            ROOT / "proposal" / "c11c-suite" / "c11c-producer" / "c11e_production_service.py",
            ROOT / "proposal" / "tools" / "c11d" / "e6" / "c11de_family_dispatcher_h2_v1.py",
        ]
        self.assertTrue(all(not path.exists() for path in forbidden))


if __name__ == "__main__":
    unittest.main(verbosity=2)
