from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "tools" / "c11d" / "e6" / "c11de_e1_family_adapter_binding_v1.py"
SPEC = importlib.util.spec_from_file_location("e1_family_binding_under_test", MODULE_PATH)
assert SPEC and SPEC.loader
binding_module = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = binding_module
SPEC.loader.exec_module(binding_module)


def sealed_intent(content_type: str, origin: str = "GUI") -> dict:
    selector = {"content_type": content_type}
    if content_type == "challenges":
        selector["variant_id"] = "CHALLENGE_004"
    else:
        selector["family_id"] = "loop_family_01" if content_type == "visual_loops" else "tracking"
    intent = {
        "schema": "C11-E-PRODUCTION-INTENT-V1",
        "schema_version": "1.1" if content_type == "challenges" else ("1.2" if content_type == "visual_loops" else "1.3"),
        "status": "PREPARED_E1_NOT_DISPATCHED",
        "service_version": "0.4.0-E4C",
        "request_origin": origin,
        "request": {"request_id": "BINDING-TEST-REQ", "content_type": content_type, "selection": selector},
        "identity": {"request_hash": "a" * 64, "editorial_hash": "b" * 64, "plan_hash": "c" * 64},
        "family_adapter": {
            "adapter_id": f"c11e_{content_type}_adapter",
            "status": "NOT_CONNECTED_E1",
            "target_gate": "E2" if content_type == "challenges" else "E4",
            "renderer_input_emitted": False,
        },
        "execution_boundary": {
            "dispatch_authorized": False, "renderer_input_emitted": False,
            "renderer_dispatch_invoked": False, "renderer_activation": False,
            "production_execution": False, "media_created": False,
            "d4_8": "BLOCKED", "release_authority": "NONE",
        },
    }
    if content_type != "challenges":
        preparation = {
            "schema": "C11E-E4B-SHARED-LOOP-BOUNDARY-PREPARATION-V1" if content_type == "visual_loops" else "C11E-E4C-SHARED-DRILL-BOUNDARY-PREPARATION-V1",
            "status": "TEST_PREPARED_NOT_EXECUTED",
            "family": content_type,
        }
        preparation["preparation_sha256"] = binding_module.canonical_hash(preparation)
        intent["d9_boundary_preparation"] = preparation
    intent["intent_sha256"] = binding_module.canonical_hash(intent)
    return intent


class E1FamilyAdapterBindingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.saved_routes = binding_module.ROUTES
        self.test_routes = {}
        for family in binding_module.SUPPORTED:
            rel = f"test_sources/{family}_prepare.py"
            file_path = self.root / rel
            file_path.parent.mkdir(parents=True, exist_ok=True)
            payload = (f"# synthetic test source for {family}\n").encode()
            file_path.write_bytes(payload)
            self.test_routes[family] = {
                "adapter_id": f"TEST_{family.upper()}_ADAPTER",
                "route_status": "TEST_PREPARE_ONLY",
                "target_gate": "E2" if family == "challenges" else "E4",
                "selector_field": "variant_id" if family == "challenges" else "family_id",
                "prepare_entrypoint": rel,
                "prepare_entrypoint_sha256": hashlib.sha256(payload).hexdigest(),
                "runtime_path": "SYNTHETIC_TEST_ONLY",
                "supporting_sources": [],
                "preparation_reference_field": None if family == "challenges" else "preparation_sha256",
                "audio_mux_enabled_here": False,
            }
        binding_module.ROUTES = self.test_routes

    def tearDown(self):
        binding_module.ROUTES = self.saved_routes
        self.temp.cleanup()

    def test_builds_all_three_family_bindings(self):
        for family in binding_module.SUPPORTED:
            with self.subTest(family=family):
                intent = sealed_intent(family)
                result = binding_module.build_family_adapter_binding(intent, self.root)
                self.assertEqual(result["status"], "FAMILY_ADAPTER_BOUND_PREPARE_ONLY_NOT_DISPATCHED")
                self.assertEqual(result["content_type"], family)
                self.assertFalse(result["adapter"]["family_binding_may_invoke_entrypoint"])
                self.assertEqual(result["adapter"]["entrypoint_activation_status"], "DECLARATIVE_REFERENCE_ONLY_NOT_INVOKED")
                self.assertFalse(result["governance"]["adapter_invoked"])
                self.assertEqual(result["e1_intent_identity"]["signed_family_adapter_status_preserved"], "NOT_CONNECTED_E1")

    def test_challenge_uses_variant_selector(self):
        result = binding_module.build_family_adapter_binding(sealed_intent("challenges"), self.root)
        self.assertEqual(result["selection"], {"field": "variant_id", "value": "CHALLENGE_004"})

    def test_loop_uses_family_selector_and_links_preparation_hash(self):
        intent = sealed_intent("visual_loops")
        result = binding_module.build_family_adapter_binding(intent, self.root)
        self.assertEqual(result["selection"], {"field": "family_id", "value": "loop_family_01"})
        self.assertEqual(result["family_preparation_reference"]["preparation_sha256"], intent["d9_boundary_preparation"]["preparation_sha256"])

    def test_drill_uses_family_selector(self):
        result = binding_module.build_family_adapter_binding(sealed_intent("visual_drills"), self.root)
        self.assertEqual(result["selection"], {"field": "family_id", "value": "tracking"})

    def test_e1_signed_adapter_state_is_not_mutated(self):
        intent = sealed_intent("challenges")
        before = json.dumps(intent, sort_keys=True)
        binding_module.build_family_adapter_binding(intent, self.root)
        self.assertEqual(json.dumps(intent, sort_keys=True), before)
        self.assertEqual(intent["family_adapter"]["status"], "NOT_CONNECTED_E1")

    def test_rejects_bad_intent_self_hash(self):
        intent = sealed_intent("challenges")
        intent["request"]["request_id"] = "tampered"
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "E1_INTENT_SELF_HASH_MISMATCH"):
            binding_module.build_family_adapter_binding(intent, self.root)

    def test_rejects_runtime_authorization(self):
        intent = sealed_intent("challenges")
        intent["execution_boundary"]["dispatch_authorized"] = True
        intent["intent_sha256"] = binding_module.canonical_hash({k: v for k, v in intent.items() if k != "intent_sha256"})
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "E1_BOUNDARY_NOT_FAIL_CLOSED:dispatch_authorized"):
            binding_module.build_family_adapter_binding(intent, self.root)

    def test_rejects_changed_signed_adapter_status(self):
        intent = sealed_intent("challenges")
        intent["family_adapter"]["status"] = "CONNECTED"
        intent["intent_sha256"] = binding_module.canonical_hash({k: v for k, v in intent.items() if k != "intent_sha256"})
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "E1_SIGNED_ADAPTER_STATE_MUST_REMAIN_NOT_CONNECTED"):
            binding_module.build_family_adapter_binding(intent, self.root)

    def test_rejects_wrong_target_gate(self):
        intent = sealed_intent("visual_loops")
        intent["family_adapter"]["target_gate"] = "E2"
        intent["intent_sha256"] = binding_module.canonical_hash({k: v for k, v in intent.items() if k != "intent_sha256"})
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "E1_FAMILY_ADAPTER_GATE_OR_BOUNDARY_MISMATCH"):
            binding_module.build_family_adapter_binding(intent, self.root)

    def test_rejects_missing_family_selector(self):
        intent = sealed_intent("challenges")
        del intent["request"]["selection"]["variant_id"]
        intent["intent_sha256"] = binding_module.canonical_hash({k: v for k, v in intent.items() if k != "intent_sha256"})
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "E1_SELECTOR_MISSING:variant_id"):
            binding_module.build_family_adapter_binding(intent, self.root)

    def test_rejects_unknown_family(self):
        intent = sealed_intent("challenges")
        intent["request"]["content_type"] = "unknown"
        intent["request"]["selection"]["content_type"] = "unknown"
        intent["intent_sha256"] = binding_module.canonical_hash({k: v for k, v in intent.items() if k != "intent_sha256"})
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "UNSUPPORTED_CONTENT_TYPE"):
            binding_module.build_family_adapter_binding(intent, self.root)

    def test_rejects_source_sha_drift(self):
        intent = sealed_intent("challenges")
        path = self.root / self.test_routes["challenges"]["prepare_entrypoint"]
        path.write_text("changed source\n", encoding="utf-8")
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "SOURCE_SHA_MISMATCH"):
            binding_module.build_family_adapter_binding(intent, self.root)

    def test_rejects_missing_source(self):
        intent = sealed_intent("challenges")
        (self.root / self.test_routes["challenges"]["prepare_entrypoint"]).unlink()
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "SOURCE_MISSING_OR_ESCAPES_ROOT"):
            binding_module.build_family_adapter_binding(intent, self.root)

    def test_rejects_unsafe_traversal_source(self):
        intent = sealed_intent("challenges")
        route = dict(self.test_routes["challenges"])
        route["prepare_entrypoint"] = "../outside.py"
        binding_module.ROUTES = dict(self.test_routes, challenges=route)
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "UNSAFE_SOURCE_PATH"):
            binding_module.build_family_adapter_binding(intent, self.root)

    def test_binding_validation_detects_mutation(self):
        intent = sealed_intent("challenges")
        binding = binding_module.build_family_adapter_binding(intent, self.root)
        verdict = binding_module.validate_family_adapter_binding(binding, intent, self.root)
        self.assertEqual(verdict["status"], "PASS_FAMILY_ADAPTER_BINDING_PREPARE_ONLY")
        changed = dict(binding)
        changed["adapter"] = dict(binding["adapter"], adapter_id="TAMPERED")
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "FAMILY_ADAPTER_BINDING_SELF_HASH_MISMATCH"):
            binding_module.validate_family_adapter_binding(changed, intent, self.root)

    def test_binding_is_deterministic_for_same_origin(self):
        intent = sealed_intent("challenges")
        a = binding_module.build_family_adapter_binding(intent, self.root)
        b = binding_module.build_family_adapter_binding(intent, self.root)
        self.assertEqual(a["binding_sha256"], b["binding_sha256"])

    def test_gui_cli_parity_ignores_only_origin_and_intent_hash(self):
        gui = binding_module.build_family_adapter_binding(sealed_intent("challenges", "GUI"), self.root)
        cli = binding_module.build_family_adapter_binding(sealed_intent("challenges", "CLI"), self.root)
        parity = binding_module.validate_gui_cli_binding_parity(gui, cli)
        self.assertTrue(parity["semantic_binding_equal"])
        self.assertNotEqual(gui["binding_sha256"], cli["binding_sha256"])

    def test_gui_cli_semantic_mismatch_rejected(self):
        gui = binding_module.build_family_adapter_binding(sealed_intent("challenges", "GUI"), self.root)
        cli = binding_module.build_family_adapter_binding(sealed_intent("challenges", "CLI"), self.root)
        cli["selection"] = {"field": "variant_id", "value": "CHALLENGE_005"}
        cli_unsigned = dict(cli)
        cli_unsigned.pop("binding_sha256", None)
        cli["binding_sha256"] = binding_module.canonical_hash(cli_unsigned)
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "GUI_CLI_FAMILY_BINDING_PARITY_MISMATCH:selection"):
            binding_module.validate_gui_cli_binding_parity(gui, cli)

    def test_gui_cli_parity_rejects_audio_governance_even_when_both_match(self):
        gui = binding_module.build_family_adapter_binding(sealed_intent("challenges", "GUI"), self.root)
        cli = binding_module.build_family_adapter_binding(sealed_intent("challenges", "CLI"), self.root)
        for item in (gui, cli):
            item["governance"]["audio_generated"] = True
            unsigned = dict(item)
            unsigned.pop("binding_sha256", None)
            item["binding_sha256"] = binding_module.canonical_hash(unsigned)
        with self.assertRaisesRegex(binding_module.FamilyAdapterBindingError, "BINDING_CROSSED_PREPARE_ONLY_BOUNDARY:audio_generated"):
            binding_module.validate_gui_cli_binding_parity(gui, cli)

    def test_governance_explicitly_disables_audio_mux_and_media(self):
        for family in binding_module.SUPPORTED:
            result = binding_module.build_family_adapter_binding(sealed_intent(family), self.root)
            governance = result["governance"]
            for field in ("dispatch_authorized", "adapter_invoked", "renderer_input_emitted", "renderer_dispatch_invoked", "godot_invoked", "ffmpeg_invoked", "ffprobe_invoked", "d3_invoked", "audio_generated", "mux_invoked", "media_created"):
                self.assertIs(governance[field], False, field)
            self.assertEqual(governance["release_authority"], "NONE")

    def test_drill_binding_excludes_mixed_av_executor(self):
        drill = binding_module.ROUTES["visual_drills"]
        paths = {r["path"] for r in drill["supporting_sources"]} | {drill["prepare_entrypoint"]}
        self.assertNotIn("tools/c11d/d9/c11e_e4c_drill_execution.py", paths)


if __name__ == "__main__":
    unittest.main(verbosity=2)
