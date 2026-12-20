from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = PROJECT_ROOT / "tools" / "c11d" / "e6" / "c11de_family_dispatcher_h2_v1.py"
SPEC = importlib.util.spec_from_file_location("h2_dispatcher_under_test", MODULE_PATH)
assert SPEC and SPEC.loader
h2 = importlib.util.module_from_spec(SPEC)
import sys
sys.modules[SPEC.name] = h2
SPEC.loader.exec_module(h2)


def fake_intent(content_type: str, selection_field: str, selection_key: str, origin: str = "GUI") -> dict:
    intent = {
        "schema": "C11-E-PRODUCTION-INTENT-V1",
        "schema_version": "1.1",
        "status": "PREPARED_E1_NOT_DISPATCHED",
        "request_origin": origin,
        "request": {"request_id": "H2-TEST-REQ", "content_type": content_type, "selection": {"content_type": content_type, selection_field: selection_key}},
        "identity": {"request_hash": "a" * 64, "editorial_hash": "b" * 64, "plan_hash": "c" * 64},
        "family_adapter": {"status": "NOT_CONNECTED_E1"},
        "execution_boundary": {
            "dispatch_authorized": False, "renderer_input_emitted": False,
            "renderer_dispatch_invoked": False, "renderer_activation": False,
            "production_execution": False, "media_created": False,
            "d4_8": "BLOCKED", "release_authority": "NONE",
        },
    }
    unsigned = dict(intent)
    intent["intent_sha256"] = h2.canonical_hash(unsigned)
    return intent


class H2DispatcherTests(unittest.TestCase):
    def test_exact_three_family_registry(self):
        self.assertEqual(set(h2.ROUTES), {"challenges", "visual_loops", "visual_drills"})

    def test_family_plan_for_each_route(self):
        cases = [("challenges", "variant_id", "CHALLENGE_004"),
                 ("visual_loops", "family_id", "loop_family_01"),
                 ("visual_drills", "family_id", "tracking")]
        for content_type, field, key in cases:
            with self.subTest(content_type=content_type):
                intent = fake_intent(content_type, field, key)
                route = h2.ROUTES[content_type]
                pins = [{"path": "fake", "sha256": "0" * 64}]
                original = h2.verify_route_sources
                h2.verify_route_sources = lambda _root, _content, pins=pins: pins
                try:
                    plan = h2.resolve_family_dispatch_plan({"intent": intent}, PROJECT_ROOT)
                finally:
                    h2.verify_route_sources = original
                self.assertEqual(plan["content_type"], content_type)
                self.assertEqual(plan["selection_key"], key)
                self.assertEqual(plan["adapter"]["adapter_id"], route["adapter_id"])
                self.assertFalse(plan["governance"]["dispatch_authorized"])
                self.assertFalse(plan["governance"]["adapter_invoked"])
                self.assertFalse(plan["governance"]["media_created"])
                self.assertEqual(plan["e1_preparation_identity"]["family_adapter_status_preserved"], "NOT_CONNECTED_E1")

    def test_gui_cli_semantic_parity_ignores_origin(self):
        base = {
            "schema": h2.SCHEMA, "content_type": "challenges", "selection_key": "CHALLENGE_001",
            "adapter": {"adapter_id": "H1"}, "semantic_identity": {"request_hash": "a", "editorial_hash": "b", "plan_hash": "c"},
            "source_pins": [], "governance": {"dispatch_authorized": False},
        }
        gui = dict(base, e1_preparation_identity={"request_origin": "GUI"})
        cli = dict(base, e1_preparation_identity={"request_origin": "CLI"})
        self.assertEqual(h2.validate_gui_cli_parity(gui, cli)["status"], "PASS_H2_GUI_CLI_ROUTE_PARITY_PREPARE_ONLY")

    def test_gui_cli_mismatch_rejected(self):
        gui = {"schema": h2.SCHEMA, "content_type": "challenges", "selection_key": "CHALLENGE_001", "adapter": {}, "semantic_identity": {}, "source_pins": [], "governance": {"dispatch_authorized": False}}
        cli = dict(gui, selection_key="CHALLENGE_002")
        with self.assertRaisesRegex(h2.DispatcherError, "GUI_CLI_ROUTE_PARITY_MISMATCH:selection_key"):
            h2.validate_gui_cli_parity(gui, cli)

    def test_runtime_boundary_violation_rejected(self):
        intent = fake_intent("challenges", "variant_id", "CHALLENGE_001")
        intent["execution_boundary"]["dispatch_authorized"] = True
        unsigned = dict(intent)
        unsigned.pop("intent_sha256", None)
        intent["intent_sha256"] = h2.canonical_hash(unsigned)
        with self.assertRaisesRegex(h2.DispatcherError, "E1_BOUNDARY_NOT_FAIL_CLOSED:dispatch_authorized"):
            h2.resolve_family_dispatch_plan({"intent": intent}, PROJECT_ROOT)

    def test_intent_self_hash_mismatch_rejected(self):
        intent = fake_intent("challenges", "variant_id", "CHALLENGE_001")
        intent["request"]["request_id"] = "tampered"
        with self.assertRaisesRegex(h2.DispatcherError, "E1_INTENT_SELF_HASH_MISMATCH"):
            h2.resolve_family_dispatch_plan({"intent": intent}, PROJECT_ROOT)

    def test_family_adapter_state_change_rejected(self):
        intent = fake_intent("challenges", "variant_id", "CHALLENGE_001")
        intent["family_adapter"]["status"] = "CONNECTED"
        unsigned = dict(intent)
        unsigned.pop("intent_sha256", None)
        intent["intent_sha256"] = h2.canonical_hash(unsigned)
        with self.assertRaisesRegex(h2.DispatcherError, "E1_FAMILY_ADAPTER_STATE_NOT_PRESERVED"):
            h2.resolve_family_dispatch_plan({"intent": intent}, PROJECT_ROOT)

    def test_unknown_family_rejected(self):
        intent = fake_intent("unknown", "family_id", "x")
        with self.assertRaisesRegex(h2.DispatcherError, "UNSUPPORTED_CONTENT_TYPE"):
            h2.resolve_family_dispatch_plan({"intent": intent}, PROJECT_ROOT)

    def test_missing_selector_rejected(self):
        intent = fake_intent("challenges", "other", "CHALLENGE_001")
        with self.assertRaisesRegex(h2.DispatcherError, "E1_SELECTION_FIELD_MISSING:variant_id"):
            h2.resolve_family_dispatch_plan({"intent": intent}, PROJECT_ROOT)

    def test_plan_is_deterministic(self):
        intent = fake_intent("challenges", "variant_id", "CHALLENGE_004")
        original = h2.verify_route_sources
        h2.verify_route_sources = lambda *_: []
        try:
            plan_a = h2.resolve_family_dispatch_plan({"intent": intent}, PROJECT_ROOT)
            plan_b = h2.resolve_family_dispatch_plan({"intent": intent}, PROJECT_ROOT)
        finally:
            h2.verify_route_sources = original
        self.assertEqual(plan_a["plan_sha256"], plan_b["plan_sha256"])

    def test_e1_service_and_compositor_pins_are_sha256(self):
        self.assertEqual(len(h2.EXPECTED_E1_SERVICE_SHA256), 64)
        self.assertEqual(len(h2.EXPECTED_P09_V3_SHA256), 64)
        for route in h2.ROUTES.values():
            self.assertEqual(len(route["prepare_entrypoint_sha256"]), 64)
            for source in route["supporting_sources"]:
                self.assertEqual(len(source["sha256"]), 64)


if __name__ == "__main__":
    unittest.main(verbosity=2)
