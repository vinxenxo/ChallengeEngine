from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SERVICE_DIR = ROOT / "c11c-suite" / "c11c-producer"
if str(SERVICE_DIR) not in sys.path:
    sys.path.insert(0, str(SERVICE_DIR))

MODULE_PATH = ROOT / "tools" / "c11d" / "e6" / "c11de_challenge_c_factory_h1_v2.py"
spec = importlib.util.spec_from_file_location("c11de_h1_v2", MODULE_PATH)
assert spec and spec.loader
H1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H1)

import c11e_production_service as E1

EXPECTED_FRAMES = {
    "CHALLENGE_001": (540, 270),
    "CHALLENGE_002": (600, 300),
    "CHALLENGE_004": (900, 450),
    "CHALLENGE_005": (420, 210),
    "CHALLENGE_006": (540, 270),
    "CHALLENGE_007": (600, 300),
}


def make_request(challenge_id: str = "CHALLENGE_004", request_id: str = "H1V2-UNIT-CH004") -> dict:
    return {
        "schema": "C11-D-D9.9-UNIVERSAL-PRODUCER-REQUEST-V1",
        "schema_version": "1.0",
        "request_id": request_id,
        "mode": "REVIEW",
        "selection": {"content_type": "challenges", "variant_id": challenge_id},
        "seed": 314159,
        "music_seed": 840001,
        "delivery_profile_id": "REVIEW_720",
        "presentation_profile_id": "social_default_v1",
        "variation_index": 0,
        "audio_enabled": False,
        "personalization_enabled": True,
        "editorial_profile": {},
        "production_override": {
            "title": "H1 V2 REVIEW TITLE",
            "subtitle": "C factory with D+E editorial",
            "player_name": "PLAYER NOT DRAWN UNDER CURRENT APPROVED GEOMETRY",
            "challenge_label": "LABEL NOT DRAWN UNDER CURRENT APPROVED GEOMETRY",
            "call_to_action": "FOLLOW NOW",
            "language": "es",
        },
        "presentation_options": {"show_hook_countdown": True},
        "provenance": {"source_revision": "C11DE_H1_V2_UNIT_TEST", "request_origin": "TEST"},
    }


class H1V2SourceIdentityTests(unittest.TestCase):
    def test_exact_c_launcher_and_protected_source_pins(self):
        pins = H1._verify_pins(ROOT)
        self.assertEqual(len(pins), len(H1.EXPECTED_PINS) + 1)
        self.assertEqual(pins[H1.LAUNCHER_REL], H1.LAUNCHER_SOURCE_SHA)
        self.assertEqual(pins[H1.CHALLENGE_SOURCE], H1.CHALLENGE_BUILDER_SHA)

    def test_derived_launcher_has_exactly_eleven_anchor_transformations(self):
        before = H1.sha256_file(ROOT / H1.LAUNCHER_REL)
        derived, report = H1.derive_c_launcher(ROOT)
        after = H1.sha256_file(ROOT / H1.LAUNCHER_REL)
        self.assertEqual(before, after)
        self.assertEqual(before, H1.LAUNCHER_SOURCE_SHA)
        self.assertEqual(len(report["changes"]), 11)
        self.assertTrue(report["temporary_derivative_only"])
        self.assertFalse(report["original_c_launcher_modified"])
        self.assertFalse(report["persistent_second_runner"])
        self.assertEqual(report["source_launcher_sha256"], before)
        self.assertEqual(report["derived_launcher_sha256"], hashlib.sha256(derived).hexdigest())
        self.assertTrue(report["runtime_execution"].startswith("NOT_INVOKED"))

    def test_derived_c_script_preserves_movie_maker_and_adds_only_d_delivery_bridge(self):
        derived, _ = H1.derive_c_launcher(ROOT)
        text = derived.decode("utf-8-sig")
        self.assertIn("--write-movie", text)
        self.assertIn("--fixed-fps',([string]$fps)", text)
        self.assertIn("--c11e-editorial-envelope={0}", text)
        self.assertIn("--config={0}", text)
        self.assertIn("select=not(mod(n\\,2))", text)
        self.assertIn("setpts=N/($deliveryFps*TB)", text)
        self.assertIn("$deliveryFps=30", text)
        self.assertIn("$deliveryFrames=[int]($frames/2)", text)
        self.assertIn("'-map','0:v:0','-an'", text)
        self.assertIn("$unexpectedAudio.Count -ne 0", text)
        self.assertIn("$v.color_range -ne 'tv'", text)
        self.assertIn("$C11ERuntimeAuthorizationFile", text)
        self.assertIn("C11DE_H1_RUNTIME_HELD_NO_AUTHORIZATION_FILE", text)
        self.assertIn("C11DE_H1_UNEXPECTED_OPTIONAL_OUTPUT_OR_FORCE", text)
        self.assertNotIn("Start-Process", text[text.find("function Invoke-GodotMovieProcess"):text.find("function Invoke-FFmpegProcess")])

    def test_derived_source_is_not_a_persistent_c_runner_replacement(self):
        derived, report = H1.derive_c_launcher(ROOT)
        self.assertTrue(report["temporary_derivative_only"])
        self.assertEqual(H1.sha256_file(ROOT / H1.LAUNCHER_REL), H1.LAUNCHER_SOURCE_SHA)
        self.assertNotIn("tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1", [x.get("path") for x in report.get("writes", [])])
        self.assertIn(b"C11DE_H1_DERIVED_C_LAUNCHER", derived)


class H1V2ChallengeEnvelopeTests(unittest.TestCase):
    def test_all_six_challenge_selectors_bind_correct_source_timebase(self):
        builder = H1._load_envelope_builder(ROOT)
        for selector, (source_frames, delivery_frames) in EXPECTED_FRAMES.items():
            raw = make_request(selector, f"H1V2-ENV-{selector}")
            intent = E1.prepare_c11e_production_intent(raw, ROOT, request_origin="TEST")["intent"]
            self.assertEqual(E1.validate_c11e_production_intent(intent, ROOT)["status"], "PASS_E1_PREPARATION_ONLY")
            envelope = builder.build_envelope(ROOT, intent)
            self.assertEqual(envelope["challenge_id"], selector)
            self.assertEqual(envelope["source_timebase"], {"fps": 60, "total_frames": source_frames, "kind": "SOURCE_FRAME_INDEX"})
            self.assertEqual(envelope["status"], "PREPARED_E1_NOT_DISPATCHED")
            self.assertEqual(envelope["e1_intent"]["seed_domains"]["gameplay"]["value"], 314159)
            self.assertEqual(envelope["e1_intent"]["seed_domains"]["music"]["value"], 840001)
            self.assertEqual(delivery_frames, source_frames // 2)
            for phase in envelope["source_phase_ranges"]:
                self.assertEqual(phase["start_frame"] % 2, 0, (selector, phase))
                self.assertEqual(phase["end_frame"] % 2, 0, (selector, phase))

    def test_player_and_label_remain_blocked_and_language_metadata_only(self):
        builder = H1._load_envelope_builder(ROOT)
        intent = E1.prepare_c11e_production_intent(make_request(), ROOT, request_origin="TEST")["intent"]
        envelope = builder.build_envelope(ROOT, intent)
        fields = {x["field"]: x for x in envelope["fields"]}
        self.assertEqual(fields["title"]["disposition"], "READY_FOR_ISOLATED_TEST_PIXEL_DRAW")
        self.assertEqual(fields["subtitle"]["disposition"], "READY_FOR_ISOLATED_TEST_PIXEL_DRAW")
        self.assertEqual(fields["call_to_action"]["disposition"], "READY_FOR_ISOLATED_TEST_PIXEL_DRAW")
        self.assertEqual(fields["player_name"]["disposition"], "BLOCKED_GEOMETRY_UNRESOLVED")
        self.assertEqual(fields["challenge_label"]["disposition"], "BLOCKED_GEOMETRY_UNRESOLVED")
        self.assertEqual(fields["language"]["disposition"], "METADATA_ONLY")

    def test_music_seed_changes_do_not_change_challenge_visual_projection(self):
        builder = H1._load_envelope_builder(ROOT)
        a = make_request("CHALLENGE_004", "H1V2-ABC-A")
        b = make_request("CHALLENGE_004", "H1V2-ABC-B")
        c = make_request("CHALLENGE_004", "H1V2-ABC-C")
        b["music_seed"] = 840001
        c["music_seed"] = 840002
        envelopes = []
        for raw in (a, b, c):
            intent = E1.prepare_c11e_production_intent(raw, ROOT, request_origin="TEST")["intent"]
            envelopes.append(builder.build_envelope(ROOT, intent))
        visual_projection = lambda e: (e["challenge_id"], e["source_timebase"], e["source_phase_ranges"], e["fields"], e["presentation_options"])
        self.assertEqual(visual_projection(envelopes[0]), visual_projection(envelopes[1]))
        self.assertEqual(visual_projection(envelopes[0]), visual_projection(envelopes[2]))
        self.assertNotEqual(envelopes[0]["e1_intent"]["intent_sha256"], envelopes[2]["e1_intent"]["intent_sha256"])
        self.assertEqual(envelopes[0]["e1_intent"]["seed_domains"]["gameplay"]["value"], envelopes[2]["e1_intent"]["seed_domains"]["gameplay"]["value"])
        self.assertNotEqual(envelopes[0]["e1_intent"]["seed_domains"]["music"]["value"], envelopes[2]["e1_intent"]["seed_domains"]["music"]["value"])

    def test_non_smoke18_selector_is_rejected(self):
        builder = H1._load_envelope_builder(ROOT)
        intent = E1.prepare_c11e_production_intent(make_request("CHALLENGE_001"), ROOT, request_origin="TEST")["intent"]
        intent["request"]["selection"]["variant_id"] = "CHALLENGE_003"
        with self.assertRaises(builder.EnvelopeError):
            builder.build_envelope(ROOT, intent)


class H1V2PrepareTests(unittest.TestCase):
    def _write_request(self, root: Path, payload: dict) -> Path:
        folder = root / "artifacts" / "tests" / "c11de_h1_v2_unit_requests"
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{payload['request_id']}.json"
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return path

    def test_prepare_ch004_validates_without_writes_or_runtime(self):
        payload = make_request()
        req = self._write_request(ROOT, payload)
        try:
            prepared = H1.prepare(ROOT, req, "TEST")
            self.assertEqual(prepared["challenge_id"], "CHALLENGE_004")
            self.assertEqual(prepared["source_frames"], 900)
            self.assertEqual(prepared["delivery_frames"], 450)
            self.assertEqual(prepared["launch_spec"]["delivery"]["fps"], 30)
            self.assertEqual(prepared["launch_spec"]["execution_boundary"]["media_created"], False)
            self.assertEqual(prepared["launch_spec"]["runtime_authorization_required"], True)
            self.assertTrue(prepared["authorization_template"]["approval_status"], "NOT_APPROVED")
            self.assertEqual(prepared["authorization_template"]["runtime_scopes"], ["GODOT_MOVIE_MAKER", "FFMPEG_FINAL_VIDEO", "FFPROBE_FINAL_QC"])
            self.assertFalse((ROOT / Path(prepared["output_relative"])).exists())
            self.assertFalse((ROOT / "artifacts" / "production" / "c11e" / payload["request_id"]).exists())
        finally:
            req.unlink(missing_ok=True)

    def test_validate_only_does_not_write(self):
        payload = make_request(request_id="H1V2-VALIDATE-NO-WRITE")
        req = self._write_request(ROOT, payload)
        try:
            code = H1.run(ROOT, req, "ValidateOnly", "TEST")
            self.assertEqual(code, 0)
            self.assertFalse((ROOT / H1.OUTPUT_BASE / payload["request_id"]).exists())
        finally:
            req.unlink(missing_ok=True)

    def test_prepare_only_writes_exactly_fourteen_metadata_files_and_is_idempotent(self):
        payload = make_request(request_id="H1V2-PREPARE-IDEMPOTENT")
        req = self._write_request(ROOT, payload)
        try:
            prepared = H1.prepare(ROOT, req, "TEST")
            first = H1._install_outputs(ROOT, prepared)
            out = ROOT / Path(prepared["output_relative"])
            self.assertEqual(len(list(out.iterdir())), 14)
            self.assertEqual(first["files_written_or_identical"], 14)
            self.assertFalse((out / "media").exists())
            second = H1._install_outputs(ROOT, prepared)
            self.assertTrue(second["identical"])
            self.assertEqual(len(list(out.iterdir())), 14)
        finally:
            req.unlink(missing_ok=True)
            shutil.rmtree(ROOT / H1.OUTPUT_BASE / payload["request_id"], ignore_errors=True)

    def test_unknown_challenge_selector_is_normalized_to_h1_error(self):
        payload = make_request(challenge_id="CHALLENGE_003", request_id="H1V2-UNKNOWN-SELECTOR")
        req = self._write_request(ROOT, payload)
        try:
            with self.assertRaises(H1.H1Error) as caught:
                H1.prepare(ROOT, req, "TEST")
            self.assertIn("UNSUPPORTED_CHALLENGE_SELECTOR", str(caught.exception))
        finally:
            req.unlink(missing_ok=True)

    def test_production_mode_and_audio_enabled_requests_are_rejected(self):
        payload = make_request(request_id="H1V2-PROD-MODE")
        payload["mode"] = "PRODUCTION"
        req = self._write_request(ROOT, payload)
        try:
            with self.assertRaises(H1.H1Error):
                H1.prepare(ROOT, req, "TEST")
        finally:
            req.unlink(missing_ok=True)
        payload = make_request(request_id="H1V2-AUDIO-ON")
        payload["audio_enabled"] = True
        req = self._write_request(ROOT, payload)
        try:
            with self.assertRaises(H1.H1Error):
                H1.prepare(ROOT, req, "TEST")
        finally:
            req.unlink(missing_ok=True)

    def test_unsupported_profile_and_path_outside_project_are_rejected(self):
        payload = make_request(request_id="H1V2-BAD-PROFILE")
        payload["delivery_profile_id"] = "MASTER_1080"
        req = self._write_request(ROOT, payload)
        try:
            with self.assertRaises(H1.H1Error):
                H1.prepare(ROOT, req, "TEST")
        finally:
            req.unlink(missing_ok=True)
        outside = Path(tempfile.gettempdir()) / "H1V2_OUTSIDE_REQUEST.json"
        outside.write_text(json.dumps(make_request()), encoding="utf-8")
        try:
            with self.assertRaises(H1.H1Error):
                H1.prepare(ROOT, outside, "TEST")
        finally:
            outside.unlink(missing_ok=True)

    def test_module_has_no_process_launch_or_media_execution_api(self):
        source = MODULE_PATH.read_text(encoding="utf-8")
        for forbidden in ("subprocess", "Popen(", "os.system", "CreateProcess", "ffmpeg.exe", "godot.exe"):
            self.assertNotIn(forbidden, source)
        self.assertIn('choices=("ValidateOnly", "PrepareOnly")', source)


if __name__ == "__main__":
    unittest.main(verbosity=2)
