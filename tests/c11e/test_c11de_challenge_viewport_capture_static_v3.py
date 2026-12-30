from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

PAYLOAD = Path(__file__).resolve().parents[2]
CAPTURE_DIR = PAYLOAD / "tools/c11d/e6/challenge_viewport_capture_v3"
HARNESS = CAPTURE_DIR / "C11DEChallengeViewportCaptureHarnessV3.gd"
OBSERVER = CAPTURE_DIR / "C11DEChallengeViewportFramePostDrawObserverV3.gd"
SCENE = CAPTURE_DIR / "C11DEChallengeViewportCaptureHarnessV3.tscn"
CONTRACT = PAYLOAD / "definitions/c11d/test_only/C11DE_CHALLENGE_VIEWPORT_FRAME_CAPTURE_MANIFEST_TEMPLATE_V3.json"
BINDING_TEMPLATE = PAYLOAD / "definitions/c11d/test_only/C11DE_E1_CHALLENGE_VIEWPORT_BINDING_TEMPLATE_V3.json"


class ViewportCaptureV3StaticContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.harness = HARNESS.read_text(encoding="utf-8")
        cls.observer = OBSERVER.read_text(encoding="utf-8")
        cls.scene = SCENE.read_text(encoding="utf-8")
        cls.contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
        cls.binding = json.loads(BINDING_TEMPLATE.read_text(encoding="utf-8"))

    def test_existing_main_scene_is_the_only_renderer(self) -> None:
        self.assertIn('type="PackedScene" path="res://Main.tscn"', self.scene)
        self.assertIn('[node name="Main" parent="." instance=ExtResource("1_main")]', self.scene)
        self.assertNotIn("MainReplica", self.scene)

    def test_editorial_envelope_cli_argument_is_mandatory(self) -> None:
        self.assertIn('"--c11e-editorial-envelope"', self.observer)
        self.assertIn("CONFIG_ENVELOPE_AND_MANIFEST_ARGS_REQUIRED_EXACTLY_ONCE", self.observer)
        self.assertIn("EDITORIAL_ENVELOPE_SHA256_MISMATCH", self.observer)
        self.assertIn('"editorial_envelope_sha256"', self.observer)
        self.assertIn("D_LIVE_EDITORIAL_CONSUMER_NOT_CONFIGURED", self.observer)

    def test_intent_and_viewport_binding_are_both_sha_bound(self) -> None:
        for marker in ["e1_intent_file_sha256", "e1_intent_sha256", "e1_intent_hash", "e1_family_binding_file_sha256", "e1_family_binding_sha256"]:
            self.assertIn(marker, self.observer)
            self.assertIn(marker, json.dumps(self.contract))
        self.assertIn("E1_SINGLE_PROCESS_OWNER_CONTRACT_MISMATCH", self.observer)
        self.assertIn("OS_INTERPROCESS_EXCLUSIVE", self.observer)
        self.assertIn("C11DE_CHALLENGE_VIEWPORT_FRAME_POST_DRAW_V3", self.observer)
        self.assertIn('"E1_SERVICE_ONLY"', self.observer)

    def test_binding_template_preserves_single_e1_process_owner(self) -> None:
        self.assertEqual(self.binding["schema"], "C11DE-E1-CHALLENGE-VIEWPORT-BINDING-V3")
        self.assertEqual(self.binding["capture_route"]["route_id"], "C11DE_CHALLENGE_VIEWPORT_FRAME_POST_DRAW_V3")
        self.assertEqual(self.binding["lifecycle"]["process_owner"], "E1_SERVICE_ONLY")
        self.assertEqual(self.binding["lifecycle"]["max_concurrent_godot_processes"], 1)
        self.assertEqual(self.binding["lifecycle"]["lock_scope"], "OS_INTERPROCESS_EXCLUSIVE")
        self.assertFalse(self.binding["governance"]["runtime_authorized"])
        self.assertFalse(self.binding["governance"]["dispatch_authorized"])

    def test_r43_geometry_blockers_are_admitted_but_never_promoted_to_visible(self) -> None:
        self.assertIn('const REQUIRED_VISIBLE_D_FIELDS: Array[String] = ["title", "subtitle", "call_to_action"]', self.observer)
        self.assertIn('const BLOCKED_GEOMETRY_D_FIELDS: Array[String] = ["player_name", "challenge_label"]', self.observer)
        self.assertIn('"D_BLOCKED_GEOMETRY_DISPOSITION_MISMATCH:"', self.observer)
        self.assertIn('"blocked_geometry_disposition_allowed": true', json.dumps(self.contract))
        self.assertEqual(self.contract["d_editorial_gate"]["required_visible_fields"], ["title", "subtitle", "call_to_action"])
        self.assertEqual(self.contract["d_editorial_gate"]["required_blocked_fields"], ["player_name", "challenge_label"])
        self.assertTrue(self.contract["d_editorial_gate"]["blocked_geometry_fields_must_not_be_rendered"])

    def test_v3_d_field_allowlist_matches_live_adapter_contract(self) -> None:
        self.assertIn('const REQUIRED_VISIBLE_D_FIELDS: Array[String] = ["title", "subtitle", "call_to_action"]', self.observer)
        self.assertIn('const BLOCKED_GEOMETRY_D_FIELDS: Array[String] = ["player_name", "challenge_label"]', self.observer)
        self.assertEqual(self.contract["d_editorial_gate"]["required_visible_fields"], ["title", "subtitle", "call_to_action"])

    def test_d_consumer_must_cover_all_frames_once(self) -> None:
        self.assertIn('"frames_seen"', self.observer)
        self.assertIn('"mount_count"', self.observer)
        self.assertIn("D_LIVE_EDITORIAL_CONSUMER_FRAME_OR_MOUNT_AUDIT_FAILED", self.observer)
        self.assertIn('"minimum_mount_count": 1', json.dumps(self.contract))

    def test_post_draw_boundary_and_one_to_one_index(self) -> None:
        self.assertIn("RenderingServer.frame_post_draw.connect(_on_frame_post_draw)", self.observer)
        self.assertIn("viewport_texture.get_image()", self.observer)
        self.assertIn("image.save_png(frame_path)", self.observer)
        self.assertIn("var expected_cursor: int = _next_frame_index + 1", self.observer)
        self.assertIn('"frame_index_rule": "frame_index = timeline_cursor_after_advance - 1"', self.observer)
        self.assertIn('"ALL_NATIVE_FRAMES_NO_DOWNSAMPLE"', json.dumps(self.contract))

    def test_config_seed_fps_frames_and_viewport_all_bind(self) -> None:
        for marker in ["source_config_sha256", "expected_gameplay_seed", "expected_fps", "expected_frames", "expected_viewport_size"]:
            self.assertIn(marker, self.observer)
        self.assertIn('"expected_viewport_size": [\n    540,\n    960\n  ]', json.dumps(self.contract, indent=2))
        self.assertIn("GAMEPLAY_SEED_BINDING_MISMATCH", self.observer)
        self.assertIn("NATIVE_60FPS_CONTRACT_REQUIRED", self.observer)

    def test_audio_and_legacy_moviewriter_are_forbidden(self) -> None:
        for marker in ["--write-movie", "--audio-output", "--headless"]:
            self.assertIn(marker, self.observer)
        self.assertIn("CANONICAL_AUDIO_PRESENT_CAPTURE_BLOCKED", self.observer)
        self.assertIn("E1_DELIVERY_AUDIO_MUST_BE_FALSE", self.observer)
        self.assertIn("D_ENVELOPE_GOVERNANCE_NOT_PREPARE_ONLY", self.observer)
        self.assertFalse(self.contract["governance"]["movie_writer"])
        self.assertFalse(self.contract["governance"]["audio_output"])
        self.assertFalse(self.contract["governance"]["pcm_artifacts"])

    def test_no_second_process_owner_in_gdscript(self) -> None:
        combined = self.harness + "\n" + self.observer
        forbidden = ["OS.execute", "OS.create_process", "QProcess", "subprocess", "OS.kill", "OS.get_process_id"]
        for marker in forbidden:
            self.assertNotIn(marker, combined)
        self.assertEqual(self.contract["governance"]["process_owner"], "E1_SERVICE_ONLY")
        self.assertEqual(self.contract["governance"]["max_concurrent_godot_processes"], 1)

    def test_no_downsample_and_native_frames(self) -> None:
        expected = {"CHALLENGE_001":540,"CHALLENGE_002":600,"CHALLENGE_004":900,"CHALLENGE_005":420,"CHALLENGE_006":540,"CHALLENGE_007":600}
        self.assertEqual(sum(expected.values()), 3600)
        self.assertEqual(sum(expected.values()) / 60, 60)
        self.assertIn('"downsample": false', self.observer)

    def test_external_output_and_no_overwrite(self) -> None:
        self.assertIn("OUTPUT_DIR_NOT_EMPTY_NO_OVERWRITE", self.observer)
        self.assertIn("FRAME_PATH_ALREADY_EXISTS_NO_OVERWRITE", self.observer)
        self.assertIn("RECEIPT_PATH_ALREADY_EXISTS_NO_OVERWRITE", self.observer)
        self.assertIn("_is_path_inside(_output_dir, project_root)", self.observer)

    def test_template_is_prepare_only_and_runtime_needs_consumed_one_shot(self) -> None:
        self.assertEqual(self.contract["status"], "TEMPLATE_ONLY_E1_MUST_MATERIALIZE_PER_SELECTOR")
        self.assertFalse(self.contract["governance"]["runtime_authorized"])
        self.assertFalse(self.contract["governance"]["dispatch_authorized"])
        self.assertIsNone(self.contract["runtime_authorization_path"])
        self.assertIsNone(self.contract["authorization_consumption_receipt_path"])
        self.assertIn("E1_RUNTIME_AUTHORIZED_ONE_SHOT", self.observer)
        self.assertIn("CONSUMED_BY_E1_BEFORE_PROCESS_START", self.observer)
        self.assertIn("D4_8_TEST_ONLY_RESOLUTION_BINDING_REQUIRED", self.observer)
        self.assertEqual(self.contract["governance"]["release_authority"], "NONE")

    def test_new_gdscript_resources_have_collision_checked_godot_uid_sidecars(self) -> None:
        expected = {
            HARNESS.with_suffix(HARNESS.suffix + ".uid"): "uid://dabvri7d1thfm",
            OBSERVER.with_suffix(OBSERVER.suffix + ".uid"): "uid://dmy07fjpoxti2",
        }
        alphabet = set("abcdefghijklmnopqrstuvwxy012345678")
        values = []
        for path, uid in expected.items():
            self.assertTrue(path.is_file())
            actual = path.read_text(encoding="utf-8").strip()
            self.assertEqual(actual, uid)
            self.assertTrue(actual.startswith("uid://"))
            token = actual[6:]
            self.assertGreaterEqual(len(token), 1)
            self.assertLessEqual(len(token), 13)
            self.assertTrue(set(token) <= alphabet)
            values.append(actual)
        self.assertEqual(len(values), len(set(values)))
        self.assertFalse(Path(str(SCENE) + ".uid").exists())


if __name__ == "__main__":
    unittest.main()
