from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import shutil
import sys
import tempfile
import unittest

SCRATCH = pathlib.Path(__file__).parent
MATERIALIZER_PATH = SCRATCH.parents[1] / "tools" / "c11d" / "e6" / "c11de_challenge_viewport_r43_materializer_v1.py"
CACHE_PATH = SCRATCH.parents[1] / "tools" / "c11d" / "e6" / "c11de_godot_project_cache_redirect_v2.py"

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

mat = load("r43_materializer_test_module", MATERIALIZER_PATH)
cache = load("cache_redirect_test_module_r43", CACHE_PATH)
SNAPSHOT = SCRATCH.parent / "fx"
CANDIDATE_ROOT = SCRATCH.parents[2]
FIXTURE_MAP = CANDIDATE_ROOT / "validation" / "r43.json"
FIXTURE_ROWS = {row["path"]: row for row in json.loads(FIXTURE_MAP.read_text(encoding="utf-8"))["files"]}

class R43MaterializerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = pathlib.Path(self.temp.name)
        self.project = self.base / "project"
        self.project.mkdir()
        (self.project / "project.godot").write_text('[application]\nconfig/name="fixture"\n', encoding="utf-8")
        cdir = self.project / ".godot" / "imported"
        cdir.mkdir(parents=True)
        (cdir / "dummy.ctex").write_bytes(b"complete-cache")
        (self.project / "art").mkdir()
        (self.project / "art" / "dummy.png").write_bytes(b"png")
        (self.project / "art" / "dummy.png.import").write_text('[remap]\npath="res://.godot/imported/dummy.ctex"\n', encoding="utf-8")
        self.external_parent = self.base / "external"
        self.external_parent.mkdir()
        self._copy_r43()
        # The imported sidecars refer to a large existing .godot cache. For this
        # fixture, recreate every referenced target as a small sentinel file.
        import re
        for sidecar in self.project.rglob("*.import"):
            for uri in re.findall(r'"(res://[^"\r\n]+)"', sidecar.read_text(encoding="utf-8-sig")):
                if uri.startswith("res://.godot/imported/"):
                    target = self.project.joinpath(*pathlib.PurePosixPath(uri[len("res://"):]).parts)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    if not target.exists():
                        target.write_bytes(b"fixture-imported-resource")

    def _copy_r43(self):
        def copy_logical(logical_path: str) -> pathlib.Path:
            row = FIXTURE_ROWS[logical_path]
            src = SNAPSHOT.joinpath(*pathlib.PurePosixPath(row["stored_path"]).parts)
            dst = self.project.joinpath(*pathlib.PurePosixPath(logical_path).parts)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            return dst

        receipt_path = copy_logical(mat.R43_RECEIPT_REL)
        copy_logical(mat.R43_RECEIPT_REL + ".sha256")
        receipt = json.loads(receipt_path.read_text(encoding="utf-8-sig"))
        for row in receipt["rows"]:
            for entry in row["payload_entries"]:
                copy_logical(entry["path"])
        for selector in mat.SELECTORS:
            copy_logical(f"challenges/{selector}.json")

    def tearDown(self):
        self.temp.cleanup()

    def test_real_r43_receipt_and_six_historic_payloads_verify(self):
        result = mat.verify_r43_source_set(self.project)
        self.assertEqual(result["status"], "PASS_R43_PREPARE_ONLY_SOURCE_REUSE_6_OF_6")
        self.assertEqual(len(result["rows"]), 6)
        self.assertEqual(result["total_source_frames"], 3600)
        self.assertTrue(all(x["fps"] == 60 and x["viewport_size"] == [540, 960] for x in result["rows"]))
        self.assertEqual(sum(x["expected_frames"] for x in result["rows"]), 3600)

    def test_r43_sidecar_tamper_fails_closed(self):
        r = mat.verify_r43_source_set(self.project)
        p = pathlib.Path(r["rows"][0]["intent_path"] + ".sha256")
        original = p.read_bytes()
        tampered = b"0" * 64 + original[64:]
        self.assertEqual(len(tampered), len(original))
        p.write_bytes(tampered)
        with self.assertRaisesRegex(mat.R43MaterializerError, "PAYLOAD_SHA256"):
            mat.verify_r43_source_set(self.project)

    def test_extra_file_in_r43_row_is_rejected(self):
        r = mat.verify_r43_source_set(self.project)
        row = self.project / r["rows"][0]["output_relative"]
        (row / "unreceipted-extra.txt").write_text("extra", encoding="utf-8")
        with self.assertRaisesRegex(mat.R43MaterializerError, "INVENTORY_MISMATCH"):
            mat.verify_r43_source_set(self.project)

    def test_source_config_seed_fps_or_audio_drift_is_rejected(self):
        p = self.project / "challenges" / "CHALLENGE_001.json"
        v = json.loads(p.read_text(encoding="utf-8"))
        v["generation"]["seed"] = 1
        p.write_text(json.dumps(v), encoding="utf-8")
        with self.assertRaisesRegex(mat.R43MaterializerError, "SOURCE_CONFIG_CONTRACT_MISMATCH"):
            mat.verify_r43_source_set(self.project)

    def test_prepare_descriptor_creates_no_auth_or_d48_files(self):
        verified = mat.verify_r43_source_set(self.project)
        cache_plan = cache.build_cache_redirect_plan(self.project, self.external_parent / "cache-transaction")
        bindings = {}
        for row in verified["rows"]:
            selector = row["selector"]
            record = {
                "schema": "C11DE-E1-CHALLENGE-VIEWPORT-BINDING-V3",
                "status": "CHALLENGE_VIEWPORT_BOUND_PREPARE_ONLY_NOT_DISPATCHED",
                "selection": {"field": "variant_id", "value": selector},
                "intent_hash": row["intent_hash"],
                "source_identity": {"editorial_envelope_sha256": row["envelope_file_sha256"]},
                "governance": {"dispatch_authorized": False, "runtime_authorized": False, "release_authority": "NONE"},
            }
            record["binding_sha256"] = hashlib.sha256(mat.canonical_json({k:v for k,v in record.items() if k != "binding_sha256"})).hexdigest()
            bp = self.external_parent / f"{selector}.binding.json"
            raw = (json.dumps(record, sort_keys=True, indent=2) + "\n").encode()
            bp.write_bytes(raw)
            bindings[selector] = {"binding": record, "binding_path": str(bp), "binding_file_sha256": hashlib.sha256(raw).hexdigest()}
        lock_parent = self.external_parent / "locks"
        lock_parent.mkdir()
        out = self.external_parent / "batch"
        result = mat.write_prepared_batch_descriptor(
            project_root=self.project,
            batch_output_directory=out,
            verified_source_set=verified,
            bindings=bindings,
            source_config_pins={x["selector"]: x["source_config_sha256"] for x in verified["rows"]},
            e1_service_sha256="1"*64,
            process_owner_sha256="2"*64,
            godot_executable_path=self.base / "godot.exe",
            godot_executable_sha256="3"*64,
            godot_version="4.7.1-stable",
            cache_redirect_plan=cache_plan,
            canonical_lock_path=lock_parent / "test.lock",
            wrapper_scene="res://tools/c11d/e6/challenge_viewport_capture_v3/C11DEChallengeViewportCaptureHarnessV3.tscn",
            capture_source_pins={"a":"4"*64},
        )
        self.assertEqual(result["status"], "PASS_CHALLENGE_VIEWPORT_BATCH_PREPARE_ONLY")
        desc = result["descriptor"]
        self.assertFalse(desc["governance"]["runtime_authorized"])
        self.assertFalse(desc["authorization_materialization"]["runtime_authorization_file_created"])
        self.assertFalse(desc["authorization_materialization"]["d4_8_resolution_file_created"])
        self.assertFalse((out / "authorization").exists())
        self.assertEqual(desc["total_frames"], 3600)
        self.assertEqual(len(desc["jobs"]), 6)

    def test_cache_preflight_is_read_only_and_binds_sidecar_manifest(self):
        before = cache._tree_identity(self.project / ".godot")["sha256"]
        plan = cache.build_cache_redirect_plan(self.project, self.external_parent / "cache-plan")
        after = cache._tree_identity(self.project / ".godot")["sha256"]
        self.assertEqual(before, after)
        self.assertEqual(plan["status"], "PREPARED_READ_ONLY_NO_REDIRECT_CREATED")
        self.assertFalse((self.external_parent / "cache-plan").exists())

if __name__ == "__main__":
    unittest.main(verbosity=2)
