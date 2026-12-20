from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import sys
import unittest
from pathlib import Path, PureWindowsPath

ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = ROOT / "tools" / "c11d" / "e6" / "c11de_challenge_c_factory_h1_v2_r4_2.py"
spec = importlib.util.spec_from_file_location("c11de_h1_v2_r4_2", MODULE_PATH)
assert spec and spec.loader
H1R4_2 = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = H1R4_2
spec.loader.exec_module(H1R4_2)

FIXTURE = ROOT / "tools" / "c11d" / "e6" / "fixtures" / "h1_v2_r4_2" / "C11DE_H1_V2_R4_2_CH004_REVIEW_REQUEST_V1.json"


def request_with_id(request_id: str) -> dict:
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    data["request_id"] = request_id
    return data


def write_request(data: dict) -> Path:
    folder = ROOT / "artifacts" / "tests" / "c11de_h1_v2_r4_2_unit_requests"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{data['request_id']}.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path


class H1V2R4_2IdentityAndScopeTests(unittest.TestCase):
    def test_r3_base_module_exact_pin(self):
        path = ROOT / H1R4_2.BASE_MODULE_REL
        self.assertEqual(H1R4_2.sha256_file(path), H1R4_2.BASE_MODULE_SHA256)

    def test_ch004_request_fixture_is_exact_r4_2_namespace(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(data["request_id"], "C11DE-H1-V2-R4-2-CH004-REVIEW")
        self.assertEqual(data["selection"]["variant_id"], "CHALLENGE_004")
        self.assertEqual(data["mode"], "REVIEW")
        self.assertEqual(data["seed"], 314159)
        self.assertEqual(data["music_seed"], 840001)
        self.assertFalse(data["audio_enabled"])

    def test_r4_2_is_ch004_single_canary_only(self):
        data = request_with_id("C11DE-H1-V2-R4-2-CH004-REVIEW")
        req = write_request(data)
        try:
            prepared = H1R4_2.prepare(ROOT, req, "TEST")
            self.assertEqual(prepared["challenge_id"], "CHALLENGE_004")
            self.assertEqual(prepared["source_frames"], 900)
            self.assertEqual(prepared["delivery_frames"], 450)
        finally:
            req.unlink(missing_ok=True)

    def test_non_ch004_selector_is_rejected(self):
        data = request_with_id("C11DE-H1-V2-R4-2-CH004-REVIEW")
        data["selection"]["variant_id"] = "CHALLENGE_001"
        req = write_request(data)
        try:
            with self.assertRaises(H1R4_2.H1R4_2Error) as caught:
                H1R4_2.prepare(ROOT, req, "TEST")
            self.assertIn("R4_2_RUNTIME_CANARY_SCOPE_CHALLENGE_004_ONLY", str(caught.exception))
        finally:
            req.unlink(missing_ok=True)

    def test_r4_2_request_namespace_is_required(self):
        data = request_with_id("C11DE-H1-V2-CH004-OLD-NAMESPACE")
        req = write_request(data)
        try:
            with self.assertRaises(H1R4_2.H1R4_2Error) as caught:
                H1R4_2.prepare(ROOT, req, "TEST")
            self.assertIn("R4_2_REQUEST_ID_MUST_MATCH_FIXED_CH004_REVIEW_CANARY", str(caught.exception))
        finally:
            req.unlink(missing_ok=True)

    def test_original_c_launcher_is_unchanged(self):
        base = H1R4_2._load_base(ROOT)
        before = H1R4_2.sha256_file(ROOT / base.LAUNCHER_REL)
        data = request_with_id("C11DE-H1-V2-R4-2-CH004-REVIEW")
        req = write_request(data)
        try:
            H1R4_2.prepare(ROOT, req, "TEST")
        finally:
            req.unlink(missing_ok=True)
        self.assertEqual(before, base.LAUNCHER_SOURCE_SHA)
        self.assertEqual(H1R4_2.sha256_file(ROOT / base.LAUNCHER_REL), before)


class H1V2R4_2RuntimeBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.data = request_with_id("C11DE-H1-V2-R4-2-CH004-REVIEW")
        self.req = write_request(self.data)

    def tearDown(self):
        self.req.unlink(missing_ok=True)

    def test_toolchain_paths_hashes_and_versions_are_pinned(self):
        self.assertEqual(H1R4_2.TOOLCHAIN["godot"]["sha256"], "8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d")
        self.assertEqual(H1R4_2.TOOLCHAIN["ffmpeg"]["sha256"], "05f4251bce9293c2ab492cb17ca7724a0ffd0d06c881ba2ee83b82a89c2fc740")
        self.assertEqual(H1R4_2.TOOLCHAIN["ffprobe"]["sha256"], "51e0780cd881f83749b029ed716cbb841c2eac6289f418050f2f2961b158896b")
        for tool in H1R4_2.TOOLCHAIN.values():
            self.assertTrue(PureWindowsPath(tool["path"]).is_absolute())
            self.assertEqual(len(tool["sha256"]), 64)

    def test_timeouts_reuse_documented_c11e_limits(self):
        self.assertEqual(H1R4_2.TIMEOUTS_SECONDS, {"godot": 900, "ffmpeg": 900, "ffprobe": 120})

    def test_exact_process_counts_are_bounded(self):
        self.assertEqual(H1R4_2.PROCESS_COUNTS, {"godot": 1, "ffmpeg": 1, "ffprobe": 2})
        self.assertEqual(H1R4_2.FORBIDDEN_COUNTS, {"d3": 0, "audio": 0, "mux": 0, "dispatch": 0, "production": 0})

    def test_authorization_template_is_unapproved_and_sha_bound(self):
        p = H1R4_2.prepare(ROOT, self.req, "TEST")
        auth = p["authorization_template"]
        self.assertEqual(auth["schema"], H1R4_2.AUTH_SCHEMA)
        self.assertEqual(auth["approval_status"], "NOT_APPROVED")
        self.assertEqual(auth["approval_text"], "")
        self.assertFalse(auth["runtime_authorized"])
        self.assertIn(p["derived_sha256"], auth["required_approval_text"])
        self.assertIn(p["e1_intent_file_sha256"], auth["required_approval_text"])
        self.assertEqual(auth["e1_intent_file_sha256"], p["e1_intent_file_sha256"])
        self.assertEqual(auth["gameplay_seed"], 314159)
        self.assertEqual(auth["music_seed"], 840001)
        self.assertEqual(auth["e1_intent_relative_path"], "artifacts/tests/c11e/c11de_challenge_factory_h1_v2_r4_2/C11DE-H1-V2-R4-2-CH004-REVIEW/E1_INTENT_V1.json")
        self.assertIn("GAMEPLAY_SEED=314159;MUSIC_SEED=840001", auth["required_approval_text"])
        self.assertIn(p["envelope_sha256"], auth["required_approval_text"])
        self.assertIn(H1R4_2.TOOLCHAIN["godot"]["sha256"], auth["required_approval_text"])
        self.assertEqual(auth["release_authority"], "NONE")
        self.assertFalse(auth["audio_enabled"])
        self.assertFalse(auth["d3_enabled"])
        self.assertFalse(auth["mux_enabled"])

    def test_runtime_scope_and_toolchain_are_in_launch_spec(self):
        p = H1R4_2.prepare(ROOT, self.req, "TEST")
        launch = p["launch_spec"]
        self.assertEqual(launch["runtime_toolchain"], H1R4_2.TOOLCHAIN)
        self.assertEqual(launch["runtime_timeouts_seconds"], H1R4_2.TIMEOUTS_SECONDS)
        self.assertEqual(launch["runtime_process_counts"], H1R4_2.PROCESS_COUNTS)
        self.assertEqual(launch["e1_intent_relative_path"], p["e1_intent_relative_path"])
        self.assertIn("-NoSound", launch["runner_parameters"])
        self.assertTrue(launch["runtime_authorization_required"])
        self.assertTrue(launch["review_runtime_output_root"].startswith("artifacts/tests/"))
        self.assertNotIn("artifacts/production", launch["review_runtime_output_root"])

    def test_derived_launcher_has_bounded_process_helper(self):
        p = H1R4_2.prepare(ROOT, self.req, "TEST")
        text = p["derived_launcher_bytes"].decode("utf-8-sig")
        self.assertIn("function Invoke-BoundedNativeProcess", text)
        self.assertIn("WaitForExit($TimeoutSeconds*1000)", text)
        self.assertIn("$proc.Kill()", text)
        self.assertIn("ReadToEndAsync()", text)

    def test_derived_launcher_uses_only_pinned_executable_paths(self):
        p = H1R4_2.prepare(ROOT, self.req, "TEST")
        text = p["derived_launcher_bytes"].decode("utf-8-sig")
        self.assertIn(H1R4_2.TOOLCHAIN["godot"]["path"], text)
        self.assertIn(H1R4_2.TOOLCHAIN["ffmpeg"]["path"], text)
        self.assertIn(H1R4_2.TOOLCHAIN["ffprobe"]["path"], text)
        self.assertIn("C11DE_H1_R4_2_TOOLCHAIN_SHA_MISMATCH", text)
        self.assertNotIn("Get-Command godot", text)
        self.assertNotIn("& ffmpeg @ff", text)
        self.assertNotIn("& ffprobe", text)

    def test_derived_launcher_enforces_exact_counts_and_forbidden_scopes(self):
        p = H1R4_2.prepare(ROOT, self.req, "TEST")
        text = p["derived_launcher_bytes"].decode("utf-8-sig")
        self.assertIn("C11DE_H1_R4_2_PROCESS_COUNT_INVALID", text)
        self.assertIn("C11DE_H1_R4_2_FORBIDDEN_PROCESS_COUNT_NONZERO", text)
        self.assertIn("C11DE_H1_R4_2_OPERATOR_APPROVAL_TEXT_MISMATCH", text)
        self.assertIn("C11DE_H1_R4_2_E1_INTENT_FILE_SHA_MISMATCH", text)
        self.assertIn("C11DE_H1_R4_2_E1_INTENT_RELATIVE_PATH_MISMATCH", text)
        self.assertIn("C11DE_H1_R4_2_E1_INTENT_SIDECAR_MISMATCH", text)
        self.assertIn("C11DE_H1_R4_2_E1_INTENT_RECORD_SHA_MISMATCH", text)
        self.assertIn("$authorization.runtime_authorized -ne $true", text)

    def test_derived_launcher_enforces_source_and_delivery_cardinality(self):
        p = H1R4_2.prepare(ROOT, self.req, "TEST")
        text = p["derived_launcher_bytes"].decode("utf-8-sig")
        self.assertIn("C11DE_H1_R4_2_SOURCE_VIDEO_STREAM_COUNT_INVALID", text)
        self.assertIn("C11DE_H1_R4_2_FINAL_STREAM_COUNT_INVALID", text)
        self.assertIn("C11DE_H1_R4_2_VIDEO_STREAM_COUNT_INVALID", text)
        self.assertIn("C11DE_H1_R4_2_AUDIO_STREAM_COUNT_INVALID", text)
        self.assertIn("Final H.264 profile is not High", text)
        self.assertIn("C11DE_H1_R4_2_FINAL_DURATION_MISMATCH", text)
        self.assertIn("$v.color_range -ne 'tv'", text)
        self.assertIn("color_range='tv'", text)
        self.assertIn("video_profile='high'", text)
        self.assertIn("$v.pix_fmt -ne 'yuv420p'", text)

    def test_derived_launcher_has_exactly_one_manifest_color_range_key(self):
        p = H1R4_2.prepare(ROOT, self.req, "TEST")
        text = p["derived_launcher_bytes"].decode("utf-8-sig")
        self.assertEqual(text.count("        color_range='tv'\r\n"), 1)
        self.assertEqual(text.count("        video_profile='high'\r\n"), 1)

    def test_derived_launcher_keeps_exact_60_to_30_mapping_and_silent_output(self):
        p = H1R4_2.prepare(ROOT, self.req, "TEST")
        text = p["derived_launcher_bytes"].decode("utf-8-sig")
        self.assertIn("select=not(mod(n\\,2))", text)
        self.assertIn("source_index=2*output_index", text)
        self.assertIn("'-map','0:v:0','-an'", text)
        self.assertIn("$deliveryFps=30", text)
        self.assertIn("$deliveryFrames=[int]($frames/2)", text)

    def test_derived_launcher_preserves_operational_logs_and_authorization_evidence(self):
        p = H1R4_2.prepare(ROOT, self.req, "TEST")
        text = p["derived_launcher_bytes"].decode("utf-8-sig")
        self.assertIn("RUNTIME_AUTHORIZATION_V2.json", text)
        self.assertIn("D_EDITORIAL_ENVELOPE_V1.json", text)
        self.assertIn("ffmpeg_command.txt", text)
        self.assertIn("ffprobe_final_command.txt", text)

    def test_r4_2_module_never_launches_any_process(self):
        source = MODULE_PATH.read_text(encoding="utf-8")
        for token in ("subprocess.Popen", "subprocess.run", "os.system(", "Popen(", "ProcessStartInfo("):
            self.assertNotIn(token, source)
        self.assertIn('choices=("ValidateOnly", "PrepareOnly")', source)


class H1V2R4_2PrepareTests(unittest.TestCase):
    def test_validate_only_does_not_write(self):
        data = request_with_id("C11DE-H1-V2-R4-2-CH004-REVIEW")
        req = write_request(data)
        out = ROOT / H1R4_2.OUTPUT_BASE / data["request_id"]
        try:
            self.assertEqual(H1R4_2.run(ROOT, req, "ValidateOnly", "TEST"), 0)
            self.assertFalse(out.exists())
        finally:
            req.unlink(missing_ok=True)
            shutil.rmtree(out, ignore_errors=True)

    def test_prepare_only_writes_fourteen_metadata_files_and_is_idempotent(self):
        data = request_with_id("C11DE-H1-V2-R4-2-CH004-REVIEW")
        req = write_request(data)
        out = ROOT / H1R4_2.OUTPUT_BASE / data["request_id"]
        try:
            p = H1R4_2.prepare(ROOT, req, "TEST")
            first = H1R4_2._install_outputs(ROOT, p)
            self.assertEqual(first["files_written_or_identical"], 14)
            self.assertEqual(len(list(out.iterdir())), 14)
            second = H1R4_2._install_outputs(ROOT, p)
            self.assertTrue(second["identical"])
            self.assertEqual(len(list(out.iterdir())), 14)
            receipt = json.loads((out / "PREPARE_RECEIPT_V2_R4_2.json").read_text(encoding="utf-8"))
            self.assertFalse(receipt["runtime_authorized"])
            self.assertFalse(receipt["media_created"])
            self.assertEqual(receipt["runtime_invocations"], {"godot": 0, "ffmpeg": 0, "ffprobe": 0, "d3": 0, "audio": 0, "mux": 0})
        finally:
            req.unlink(missing_ok=True)
            shutil.rmtree(out, ignore_errors=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
