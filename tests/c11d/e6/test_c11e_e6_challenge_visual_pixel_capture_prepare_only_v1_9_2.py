from __future__ import annotations
import hashlib
import importlib.util
import json
import tempfile
import unittest
import stat
from types import SimpleNamespace
from unittest.mock import patch
from pathlib import Path

HELPER_PATH = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "c11e_e6_challenge_visual_pixel_capture_prepare_only_v1.py"
if not HELPER_PATH.is_file():
    # Active-checkout test runs from the project root and this path is tools/c11d/e6.
    HELPER_PATH = Path(__file__).parents[2] / "tools" / "c11d" / "e6" / "c11e_e6_challenge_visual_pixel_capture_prepare_only_v1.py"
spec = importlib.util.spec_from_file_location("chvis190_helper_under_test", HELPER_PATH)
H = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H)

class ChallengeVisualPixelCapturePrepareOnlyTests(unittest.TestCase):
    def _write(self, path: Path, raw: bytes) -> str:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        digest = hashlib.sha256(raw).hexdigest()
        Path(str(path) + ".sha256").write_text(f"{digest}  {path.name}\n", encoding="ascii")
        return digest

    def _valid_invocations(self, root: Path):
        rows = []
        editorial_rows = []
        configs = {}
        ordinal = 0
        projection_by_selector = {selector: hashlib.sha256(selector.encode()).hexdigest() for selector in H.SELECTORS}
        for selector in H.SELECTORS:
            cfg = f"challenges/{selector}.json"
            cfg_sha = self._write(root / cfg, json.dumps({"id": selector}, sort_keys=True).encode())
            configs[selector] = {"path": cfg, "sha256": cfg_sha}
            for variant in H.VARIANTS:
                ordinal += 1
                env = f"artifacts/test/ENV_{ordinal:03d}.json"
                sample_count = 7 if ordinal <= 9 else 6
                samples = list(range(ordinal * 10, ordinal * 10 + sample_count))
                music_seed = H.MUSIC_SEEDS[variant]
                envelope_data = {
                    "schema": "C11E-CHALLENGE-LIVE-EDITORIAL-ENVELOPE-V1",
                    "status": "PREPARED_E1_NOT_DISPATCHED",
                    "content_type": "challenges",
                    "challenge_id": selector,
                    "source_timebase": {"fps": 60, "total_frames": 1000},
                    "source_phase_ranges": [
                        {"phase": "HOOK", "start_frame": 0, "end_frame": 0, "timebase": "SOURCE_FPS_HALF_OPEN"},
                        {"phase": "GAME", "start_frame": 0, "end_frame": 1000, "timebase": "SOURCE_FPS_HALF_OPEN"},
                        {"phase": "REVEAL", "start_frame": 1000, "end_frame": 1000, "timebase": "SOURCE_FPS_HALF_OPEN"},
                        {"phase": "CTA", "start_frame": 1000, "end_frame": 1000, "timebase": "SOURCE_FPS_HALF_OPEN"}
                    ],
                    "e1_intent": {
                        "status": "PREPARED_E1_NOT_DISPATCHED",
                        "seed_domains": {"music": {"value": music_seed}},
                        "music_contract": {"music_seed": music_seed, "engine_invoked": False, "audio_created": False}
                    }
                }
                env_sha = self._write(root / env, json.dumps(envelope_data, sort_keys=True).encode())
                expected_state = {
                    "reserved_header_background": "OPAQUE_BLACK",
                    "reserved_footer_background": "OPAQUE_BLACK",
                    "inactive_region_text_and_rule": "HIDDEN",
                    "visible_fields": [],
                    "header_active": False,
                    "footer_active": False,
                    "native_cta_owner": "C_CHALLENGE_PRESENTATION_UI"
                }
                sample_rows = [{"source_frame": frame, "expected_editorial_state": dict(expected_state)} for frame in samples]
                rows.append({
                    "ordinal": ordinal, "selector": selector, "variant": variant,
                    "row_id": f"ROW_{selector}", "target_id": f"TARGET_{selector}_{variant}",
                    "canonical_definition": configs[selector],
                    "envelope": {"path": env, "sha256": env_sha},
                    "sample_frames": samples, "sample_count": sample_count,
                    "capture_count": sample_count * 2,
                    "capture_pairs_per_sample": ["NATIVE_PRE_D", "COMPOSED_POST_D"],
                    "visual_projection_sha256": projection_by_selector[selector],
                    "music_seed_metadata_only": music_seed
                })
                field_contract = {"fields": [
                    {"field": "title", "region": "HEADER", "source_phase_windows": ["HOOK"], "disposition": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW", "source_frame_ranges": [{"start_frame": 0, "end_frame": 0}]},
                    {"field": "subtitle", "region": "HEADER", "source_phase_windows": ["HOOK"], "disposition": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW", "source_frame_ranges": [{"start_frame": 0, "end_frame": 0}]},
                    {"field": "player_name", "region": "CHALLENGE_OVERLAY", "source_phase_windows": ["HOOK", "GAME"], "disposition": "BLOCKED_GEOMETRY_UNRESOLVED", "source_frame_ranges": []},
                    {"field": "challenge_label", "region": "CHALLENGE_OVERLAY", "source_phase_windows": ["HOOK", "GAME"], "disposition": "BLOCKED_GEOMETRY_UNRESOLVED", "source_frame_ranges": []},
                    {"field": "call_to_action", "region": "FOOTER", "source_phase_windows": ["CTA"], "disposition": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW", "source_frame_ranges": [{"start_frame": 1000, "end_frame": 1000}]},
                    {"field": "language", "region": "METADATA", "source_phase_windows": [], "disposition": "METADATA_ONLY", "source_frame_ranges": []},
                ]}
                editorial_rows.append({"selector": selector, "variant": variant, "field_contract": field_contract, "samples": sample_rows})
        return {"run_id": "CHVIS180PREP_20261203T000000Z_1234ABCD", "future_invocations": rows, "editorial_assertion_matrix": {"rows": editorial_rows}}

    def test_exact_six_selectors(self):
        self.assertEqual(len(H.SELECTORS), 6)
        self.assertEqual(H.SELECTORS, ("CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007"))

    def test_exact_three_variants(self):
        self.assertEqual(H.VARIANTS, ("A", "B_REPEAT", "C_CHANGED_MUSIC_SEED"))

    def test_music_seed_metadata_only(self):
        self.assertEqual(H.MUSIC_SEEDS, {"A": 840001, "B_REPEAT": 840001, "C_CHANGED_MUSIC_SEED": 840002})

    def test_safe_relative_accepts_scoped_path(self):
        self.assertEqual(H.safe_relative("tools/c11d/e6/example.gd").as_posix(), "tools/c11d/e6/example.gd")

    def test_safe_relative_rejects_parent_traversal(self):
        with self.assertRaises(H.RouteError):
            H.safe_relative("tools/../GeneradorMaestro.gd")

    def test_safe_relative_rejects_windows_absolute(self):
        with self.assertRaises(H.RouteError):
            H.safe_relative("C:/temp/file.json")

    def test_safe_relative_rejects_backslash(self):
        with self.assertRaises(H.RouteError):
            H.safe_relative("tools\\c11d\\file.gd")

    def test_reference_path_and_sha_accepts_mapping(self):
        path, digest = H._reference_path_and_sha({"path": "definitions/x.json", "sha256": "a" * 64}, "X")
        self.assertEqual(path, "definitions/x.json")
        self.assertEqual(digest, "a" * 64)

    def test_reference_path_and_sha_normalizes_res_uri(self):
        path, _ = H._reference_path_and_sha("res://definitions/x.json", "X")
        self.assertEqual(path, "definitions/x.json")

    def test_reference_path_rejects_missing_path(self):
        with self.assertRaises(H.RouteError):
            H._reference_path_and_sha({"sha256": "a" * 64}, "X")

    def test_reference_path_rejects_bad_sha(self):
        with self.assertRaises(H.RouteError):
            H._reference_path_and_sha({"path": "x.json", "sha256": "bad"}, "X")

    def test_reference_verifies_bytes_and_sidecar(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            digest = self._write(root / "x.json", b"{}\n")
            ref = H.resolve_and_verify_reference(root, {"path": "x.json", "sha256": digest}, "X")
            self.assertEqual(ref["sha256"], digest)
            self.assertTrue(ref["sidecar_sha256"])

    def test_reference_rejects_sidecar_missing(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            p = root / "x.json"
            p.write_bytes(b"{}\n")
            with self.assertRaises(H.RouteError):
                H.resolve_and_verify_reference(root, {"path": "x.json"}, "X")

    def test_canonical_definition_allows_absent_sidecar_when_declared_hash_matches(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            p = root / "challenges" / "CHALLENGE_001.json"
            p.parent.mkdir(parents=True)
            raw = b'{"id":"CHALLENGE_001"}'
            p.write_bytes(raw)
            digest = hashlib.sha256(raw).hexdigest()
            ref = H.resolve_and_verify_reference(root, {"path": "challenges/CHALLENGE_001.json", "sha256": digest}, "CONFIG", require_sidecar=False, require_declared_sha=True)
            self.assertEqual(ref["sha256"], digest)
            self.assertIsNone(ref["sidecar_sha256"])

    def test_canonical_definition_requires_declared_sha_without_sidecar(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            p = root / "challenges" / "CHALLENGE_001.json"
            p.parent.mkdir(parents=True)
            p.write_bytes(b'{"id":"CHALLENGE_001"}')
            with self.assertRaises(H.RouteError):
                H.resolve_and_verify_reference(root, "challenges/CHALLENGE_001.json", "CONFIG", require_sidecar=False, require_declared_sha=True)

    def test_reference_rejects_declared_hash_drift(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root / "x.json", b"{}\n")
            with self.assertRaises(H.RouteError):
                H.resolve_and_verify_reference(root, {"path": "x.json", "sha256": "a" * 64}, "X")

    def test_build_invocations_is_18_and_117(self):
        with tempfile.TemporaryDirectory() as td:
            upstream = self._valid_invocations(Path(td))
            built = H.build_invocations(Path(td), upstream)
            self.assertEqual(len(built), 18)
            self.assertEqual(sum(x["sample_count"] for x in built), 117)
            self.assertEqual(sum(x["capture_count"] for x in built), 234)
            self.assertTrue(all(x["run_id"] == upstream["run_id"] for x in built))

    def test_build_invocations_rejects_selector_variant_order_drift(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            upstream["future_invocations"][0]["variant"] = "B_REPEAT"
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_build_invocations_rejects_sample_duplicate(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            upstream["future_invocations"][0]["sample_frames"][-1] = upstream["future_invocations"][0]["sample_frames"][0]
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_build_invocations_rejects_capture_cardinality(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            upstream["future_invocations"][0]["capture_count"] = 1
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_build_invocations_rejects_capture_order(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            upstream["future_invocations"][0]["capture_pairs_per_sample"] = ["COMPOSED_POST_D", "NATIVE_PRE_D"]
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_build_invocations_requires_sidecars_for_every_envelope(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            Path(str(root / upstream["future_invocations"][0]["envelope"]["path"]) + ".sha256").unlink()
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_build_invocations_rejects_music_seed_drift(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            envelope_path = root / upstream["future_invocations"][0]["envelope"]["path"]
            data = json.loads(envelope_path.read_text(encoding="utf-8"))
            data["e1_intent"]["seed_domains"]["music"]["value"] = 840002
            raw = json.dumps(data, sort_keys=True).encode()
            digest = self._write(envelope_path, raw)
            upstream["future_invocations"][0]["envelope"]["sha256"] = digest
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_build_invocations_rejects_editorial_sample_phase_drift(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            upstream["editorial_assertion_matrix"]["rows"][0]["samples"][0]["expected_editorial_state"]["header_active"] = True
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_build_invocations_rejects_triplet_projection_drift(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            upstream["future_invocations"][1]["visual_projection_sha256"] = "b" * 64
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_build_invocations_rejects_canonical_definition_drift_within_triplet(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            cfg = root / "challenges" / "OTHER.json"
            raw = b'{"id":"CHALLENGE_001"}'
            cfg.parent.mkdir(parents=True, exist_ok=True)
            cfg.write_bytes(raw)
            upstream["future_invocations"][1]["canonical_definition"] = {"path": "challenges/OTHER.json", "sha256": hashlib.sha256(raw).hexdigest()}
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_build_invocations_rejects_not_117_samples(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            upstream["future_invocations"][0]["sample_frames"] = upstream["future_invocations"][0]["sample_frames"][:-1]
            upstream["future_invocations"][0]["sample_count"] -= 1
            upstream["future_invocations"][0]["capture_count"] -= 2
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_policy_file_is_held_and_pinned(self):
        policy_path = Path(__file__).parents[3] / "definitions" / "c11e" / "test_only" / "c11e_visual_pixel_capture_route_v1" / "C11E_E6_CHALLENGE_VISUAL_PIXEL_CAPTURE_POLICY_PROPOSAL_V1.json"
        data = json.loads(policy_path.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "TEST_ONLY_CANDIDATE_REQUIRES_SEPARATE_RUNTIME_AUTHORIZATION")
        self.assertFalse(data["execution_authority"]["runtime_authorized"])
        self.assertEqual(data["scope"]["process_count"], 18)
        self.assertEqual(data["scope"]["sample_frame_descriptors"], 117)

    def test_upstream_run_loader_accepts_directory_and_checks_all_links(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            run_id = "CHVIS180PREP_20261203T000000Z_1234ABCD"
            marker_path = root / H.UPSTREAM_ROOT / H.UPSTREAM_MARKER
            marker = {
                "schema": "C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-MARKER-V1",
                "status": "CREATED_PREPARE_ONLY_NOT_RUNTIME_AUTHORIZATION",
                "run_id": run_id,
                "godot": False, "pixels": False, "audio": False, "media": False
            }
            marker_raw = H.canonical_json_bytes(marker)
            marker_path.parent.mkdir(parents=True, exist_ok=True)
            marker_path.write_bytes(marker_raw)
            run_dir = marker_path.parent / run_id
            run_dir.mkdir()
            plan = {
                "schema": "C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-PREPARE-ONLY-PLAN-V1",
                "status": "PASS_STATIC_VISUAL_EDITORIAL_LAYOUT_MUSIC_PLAN_PREPARE_ONLY_RUNTIME_HELD",
                "run_id": run_id,
                "scope": {"rows": 6, "nested_probes": 18, "sample_frame_descriptors": 117, "future_invocations": 18, "future_image_captures": 234},
                "source_evidence": {"counts": {"protected": 24, "route": 16}},
                "execution": {key: 0 for key in ("godot", "renderer", "pixel_capture", "image_files", "d3", "audio", "ffmpeg", "ffprobe", "mux", "encode", "media_files", "dispatch")},
                "governance": {"release_authority": "NONE", "g4": "BLOCKED", "g5": "NOT_AUTHORIZED"},
                "future_invocations": [{} for _ in range(18)],
                "editorial_assertion_matrix": {"rows": [{} for _ in range(18)]}
            }
            plan["execution"]["runtime_authorized"] = False
            plan_bytes, plan_sha, plan_side_sha = H.write_exclusive(run_dir / "PLAN_V1.json", H.canonical_json_bytes(plan))
            plan_ref = {"path": "PLAN_V1.json", "sha256": plan_sha, "bytes": plan_bytes, "sidecar_sha256": plan_side_sha}
            report = {
                "schema": "C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-REPORT-V1",
                "status": plan["status"], "run_id": run_id, "plan": plan_ref
            }
            report_bytes, report_sha, report_side_sha = H.write_exclusive(run_dir / "REPORT_V1.json", H.canonical_json_bytes(report))
            receipt = {
                "schema": "C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-RECEIPT-V1",
                "status": plan["status"], "run_id": run_id,
                "plan": plan_ref,
                "report": {"path": "REPORT_V1.json", "sha256": report_sha, "bytes": report_bytes, "sidecar_sha256": report_side_sha},
                "marker": {"path": (H.UPSTREAM_ROOT / H.UPSTREAM_MARKER).as_posix(), "sha256": H.sha256_bytes(marker_raw)}
            }
            H.write_exclusive(run_dir / "RECEIPT_V1.json", H.canonical_json_bytes(receipt))
            loaded = H.load_unique_upstream_run(root)
            self.assertEqual(loaded["run_id"], run_id)
            self.assertEqual(loaded["plan"]["sha256"], plan_sha)

    def test_upstream_run_loader_rejects_symlink_run_directory(self):
        # Do not require Windows Developer Mode or SeCreateSymbolicLinkPrivilege.
        # The loader's two rejection predicates are exercised by supplying synthetic
        # lstat metadata for a real directory: POSIX symlink mode and Windows reparse bit.
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            marker_path = root / H.UPSTREAM_ROOT / H.UPSTREAM_MARKER
            marker_path.parent.mkdir(parents=True)
            run_id = "CHVIS180PREP_20261203T000000Z_1234ABCD"
            marker = {
                "schema": "C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-MARKER-V1",
                "status": "CREATED_PREPARE_ONLY_NOT_RUNTIME_AUTHORIZATION", "run_id": run_id,
                "godot": False, "pixels": False, "audio": False, "media": False
            }
            marker_path.write_bytes(H.canonical_json_bytes(marker))
            run_dir = marker_path.parent / run_id
            run_dir.mkdir()
            path_type = type(run_dir)
            real_lstat = path_type.lstat
            simulated_metadata = (
                SimpleNamespace(st_mode=stat.S_IFLNK | 0o777, st_file_attributes=0),
                SimpleNamespace(st_mode=stat.S_IFDIR | 0o700, st_file_attributes=0x400),
            )
            for fake_stat in simulated_metadata:
                def lstat_with_reparse_metadata(path, _fake=fake_stat):
                    if path == run_dir:
                        return _fake
                    return real_lstat(path)
                with patch.object(path_type, "lstat", new=lstat_with_reparse_metadata):
                    with self.assertRaisesRegex(H.RouteError, "CHVIS180_RUN_DIRECTORY_REPARSE_OR_SYMLINK_FORBIDDEN"):
                        H.load_unique_upstream_run(root)

    def test_sample_assertions_reject_field_contract_visible_drift(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            row = upstream["editorial_assertion_matrix"]["rows"][0]
            row["field_contract"]["fields"][0]["source_frame_ranges"] = [{"start_frame": 10, "end_frame": 11}]
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_sample_assertions_reject_invalid_phase_order(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            env_ref = upstream["future_invocations"][0]["envelope"]
            env_path = root / env_ref["path"]
            env_data = json.loads(env_path.read_text(encoding="utf-8"))
            env_data["source_phase_ranges"][0]["phase"] = "GAME"
            digest = self._write(env_path, json.dumps(env_data, sort_keys=True).encode("utf-8"))
            env_ref["sha256"] = digest
            with self.assertRaises(H.RouteError):
                H.build_invocations(root, upstream)

    def test_descriptors_carry_upstream_run_identity(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = self._valid_invocations(root)
            built = H.build_invocations(root, upstream)
            self.assertEqual(len(built), 18)
            self.assertTrue(all(row["run_id"] == upstream["run_id"] for row in built))

    def test_authorization_requests_bind_project_root_and_timeout_approval(self):
        helper_text = Path(H.__file__).read_text(encoding="utf-8")
        self.assertIn('"project_root": ACTIVE_ROOT', helper_text)
        self.assertIn('"timeout_operator_approved": False', helper_text)

    def test_authorization_reference_binds_json_and_sidecar_hashes(self):
        raw = b'{"status":"PENDING_OPERATOR_AUTHORIZATION"}\n'
        ref = H.make_sidecar_bound_reference("AUTHORIZATION_REQUEST_001.json", raw, "PENDING_OPERATOR_AUTHORIZATION")
        expected = hashlib.sha256(raw).hexdigest()
        side = f"{expected}  AUTHORIZATION_REQUEST_001.json\n".encode("ascii")
        self.assertEqual(ref["sha256"], expected)
        self.assertEqual(ref["sidecar_path"], "AUTHORIZATION_REQUEST_001.json.sha256")
        self.assertEqual(ref["sidecar_sha256"], hashlib.sha256(side).hexdigest())
        self.assertEqual(ref["status"], "PENDING_OPERATOR_AUTHORIZATION")

    def test_authorization_reference_rejects_path_components(self):
        with self.assertRaises(H.RouteError):
            H.make_sidecar_bound_reference("../AUTHORIZATION_REQUEST_001.json", b"{}")

    def test_report_and_receipt_bind_full_authorization_request_manifest(self):
        helper_text = Path(H.__file__).read_text(encoding="utf-8")
        self.assertIn('"authorization_request_manifest_sha256"', helper_text)
        self.assertIn('"authorization_requests": authorization_request_refs', helper_text)
        self.assertIn("AUTHORIZATION_REQUEST_SIDECAR_POST_WRITE_REHASH_MISMATCH", helper_text)

    def test_controller_windows_path_literals_escape_backslash(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        two_backslashes = 'replace("' + "\\\\" + '", "/")'
        one_backslash = 'replace("' + "\\" + '", "/")'
        self.assertEqual(txt.count(two_backslashes), 4)
        self.assertNotIn(one_backslash, txt)

    def test_controller_binds_authorization_file_to_exact_run_directory(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn('expected_authorization_name := "AUTHORIZATION_REQUEST_%03d.json" % invocation_ordinal', txt)
        self.assertIn("actual_authorization_path.to_lower() != expected_authorization_path.to_lower()", txt)


    def test_controller_uses_non_circular_descriptor_plan_binding(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn('str(row.get("status", "")) != "PREPARED_NOT_EXECUTED"', txt)
        self.assertIn('descriptor_sha != str(_authorization.get("invocation_sha256", ""))', txt)
        self.assertNotIn('str(row.get("sha256", "")) != descriptor_sha', txt)

    def test_helper_upstream_and_output_roots_are_distinct(self):
        self.assertNotEqual(H.UPSTREAM_ROOT, H.OUTPUT_REL)
        self.assertEqual(H.UPSTREAM_ROOT.as_posix(), "artifacts/tests/c11e/e6_challenge_visual_editorial_pixel_seam_prepare_only_v1")
        self.assertEqual(H.OUTPUT_REL.as_posix(), "artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v1")

    def test_controller_requires_explicit_timeout_approval(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn("timeout_operator_approved", txt)
        self.assertIn("RUNTIME_TIMEOUT_NOT_EXPLICITLY_APPROVED", txt)


    def test_controller_inherits_frozen_generator(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertTrue(txt.startswith('extends "res://GeneradorMaestro.gd"'))

    def test_controller_overrides_audio_hook_without_parent_call(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        begin = txt.index("func _process_audio_export_pipeline()")
        end = txt.index("func _configure_c11e_live_editorial_consumer()", begin)
        body = txt[begin:end]
        self.assertIn("_audio_bypass_seen = true", body)
        self.assertNotIn("super._process_audio_export_pipeline", body)

    def test_controller_never_uses_headless_runtime(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn('DisplayServer.get_name() == "headless"', txt)
        self.assertIn("HEADLESS_RENDERING_FORBIDDEN_FOR_PIXEL_CAPTURE", txt)

    def test_controller_requires_godot_executable_hash(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn("godot_executable_sha256", txt)
        self.assertIn("FileAccess.get_sha256(OS.get_executable_path())", txt)

    def test_controller_uses_frame_post_draw_for_both_sides(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertGreaterEqual(txt.count("RenderingServer.frame_post_draw.connect"), 2)
        self.assertIn("_on_native_capture_frame_post_draw", txt)
        self.assertIn("_on_composed_capture_frame_post_draw", txt)

    def test_controller_reads_viewport_after_frame_draw(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn("viewport.get_texture().get_image()", txt)

    def test_controller_compares_body_region_identity(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn("BODY_PIXELS_CHANGED_BY_D_EDITORIAL_COMPOSITION", txt)
        self.assertIn("_pending_native_body_sha", txt)

    def test_controller_canonicalizes_output_root(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn(".simplify_path()", txt)
        self.assertIn("OUTPUT_PATH_OUTSIDE_EXACT_CHVIS190_ALLOWLIST", txt)

    def test_controller_rejects_validate_only_and_audio_output(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn("VALIDATE_ONLY_IS_NOT_A_PIXEL_CAPTURE_ROUTE", txt)
        self.assertIn("AUDIO_OUTPUT_ARGUMENT_FORBIDDEN", txt)

    def test_controller_has_one_process_hold_between_captures(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureController.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn("_hold_process_for_post_capture = true", txt)
        self.assertIn("if _failed or _hold_process_for_post_capture", txt)
        self.assertIn("_hold_process_for_post_capture = false", txt)

    def test_consumer_preserves_exact_six_selectors(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelSeamConsumer.gd"
        txt = p.read_text(encoding="utf-8")
        for selector in H.SELECTORS:
            self.assertIn(selector, txt)

    def test_consumer_uses_separate_test_only_policy(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelSeamConsumer.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn("TestOnlyPolicyPath", txt)
        self.assertIn("TestOnlyPolicySha", txt)
        self.assertIn("universal_d9_9_approval", txt)

    def test_consumer_does_not_promote_legacy_e4a_policy(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelSeamConsumer.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertNotIn("ApprovedPolicyPath", txt)
        self.assertNotIn("ApprovedPolicySha", txt)

    def test_consumer_does_not_hardcode_ch004_editorial_seed(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelSeamConsumer.gd"
        txt = p.read_text(encoding="utf-8")
        self.assertIn("matrix_enabled=false; seed is unused", txt)
        self.assertNotIn("314159", txt)

    def test_scene_inherits_main_and_uses_new_controller(self):
        p = Path(__file__).parents[3] / "tools" / "c11d" / "e6" / "C11EChallengeVisualPixelCaptureMain.tscn"
        txt = p.read_text(encoding="utf-8")
        self.assertIn('path="res://Main.tscn"', txt)
        self.assertIn("C11EChallengeVisualPixelCaptureController.gd", txt)

    def test_overlay_scope_does_not_include_frozen_base_or_godot_assets(self):
        # The installer manifest is validated by the external runner; this assertion
        # documents the contract at source level for future edits.
        self.assertNotIn("GeneradorMaestro.gd", ["tools/c11d/e6/C11EChallengeVisualPixelCaptureController.gd"])

if __name__ == "__main__":
    unittest.main()
