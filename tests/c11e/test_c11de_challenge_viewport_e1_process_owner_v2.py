from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import shutil
import struct
import sys
import tempfile
import unittest
import zlib
from unittest.mock import patch

PAYLOAD = pathlib.Path(__file__).resolve().parents[2]
FIXTURE = PAYLOAD / "tests" / "fx"
FIXTURE_MAP = PAYLOAD.parent / "validation" / "r43.json"
FIXTURE_ROWS = json.loads(FIXTURE_MAP.read_text(encoding="utf-8"))["files"]
TOOLS = PAYLOAD / "tools" / "c11d" / "e6"
PROCESS_OWNER_PATH = TOOLS / "c11de_challenge_viewport_e1_process_owner_v2.py"
MATERIALIZER_PATH = TOOLS / "c11de_challenge_viewport_r43_materializer_v1.py"
CACHE_PATH = TOOLS / "c11de_godot_project_cache_redirect_v2.py"


def load_module(name: str, path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def sha_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_sha(value) -> str:
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def write_json(path: pathlib.Path, value) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest()


def png_chunk(kind: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)


def tiny_png(width: int = 540, height: int = 960) -> bytes:
    # The supervisor checks PNG chunk integrity and IHDR dimensions. This synthetic
    # fixture is deliberately not a rendered frame and never leaves the test tempdir.
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", ihdr)
        + png_chunk(b"IDAT", zlib.compress(b"\x00"))
        + png_chunk(b"IEND", b"")
    )


owner = load_module("viewport_process_owner_v2_test_module", PROCESS_OWNER_PATH)
materializer = load_module("viewport_r43_materializer_v2_test_module", MATERIALIZER_PATH)
cache = load_module("viewport_cache_redirect_v2_test_module", CACHE_PATH)


class FakeCompletedProcess:
    def __init__(self, pid: int, return_code: int = 0):
        self.pid = pid
        self.return_code = return_code
        self.args = []

    def wait(self, timeout=None):
        return self.return_code

    def terminate(self):
        return None

    def kill(self):
        return None


class FakeUnkillableProcess:
    def __init__(self, pid: int, args):
        import subprocess
        self.pid = pid
        self.args = args
        self._timeout = subprocess.TimeoutExpired(args, 1)

    def wait(self, timeout=None):
        import subprocess
        raise subprocess.TimeoutExpired(self.args, timeout)

    def terminate(self):
        return None

    def kill(self):
        return None


class FakeInterruptedProcess:
    def __init__(self, pid: int, args):
        self.pid = pid
        self.args = args
        self.terminated = False

    def wait(self, timeout=None):
        if not self.terminated:
            raise KeyboardInterrupt("synthetic operator interrupt")
        return -15

    def terminate(self):
        self.terminated = True

    def kill(self):
        self.terminated = True


class E1ViewportProcessOwnerV2Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = pathlib.Path(self.temp.name)
        self.processes = []
        self.project = self.base / "project"
        self.project.mkdir()
        for fixture_row in FIXTURE_ROWS:
            src = FIXTURE.joinpath(*pathlib.PurePosixPath(fixture_row["stored_path"]).parts)
            dst = self.project.joinpath(*pathlib.PurePosixPath(fixture_row["path"]).parts)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        (self.project / "project.godot").write_text('[application]\nconfig/name="viewport-v2-test"\n', encoding="utf-8")
        (self.project / "art").mkdir(exist_ok=True)
        (self.project / "art" / "dummy.png").write_bytes(b"png-fixture")
        (self.project / "art" / "dummy.png.import").write_text(
            '[remap]\npath="res://.godot/imported/dummy.ctex"\n[deps]\ndest_files=["res://.godot/imported/dummy.ctex"]\n',
            encoding="utf-8",
        )
        (self.project / ".godot" / "imported").mkdir(parents=True, exist_ok=True)
        (self.project / ".godot" / "imported" / "dummy.ctex").write_bytes(b"import-cache-fixture")

        tool_dir = self.project / "tools" / "c11d" / "e6"
        tool_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(MATERIALIZER_PATH, tool_dir / MATERIALIZER_PATH.name)
        shutil.copy2(CACHE_PATH, tool_dir / CACHE_PATH.name)

        service_dir = self.project / "c11c-suite" / "c11c-producer"
        service_dir.mkdir(parents=True, exist_ok=True)
        self.service_path = service_dir / "c11e_production_service.py"
        self.service_path.write_text("# synthetic pinned E1 service for process-owner boundary tests\n", encoding="utf-8")
        self.service_sha = sha_file(self.service_path)

        self.external_parent = self.base / "external"
        self.external_parent.mkdir()
        self.binding_dir = self.external_parent / "bindings"
        self.binding_dir.mkdir()
        self.batch_dir = self.external_parent / "batch"
        self.cache_transaction_root = self.external_parent / "cache-transaction"
        self.lock_path = owner.canonical_project_lock_path(self.project)

        self.godot = self.external_parent / "godot.exe"
        self.godot.write_bytes(b"synthetic-pinned-godot-test-fixture")
        self.godot_sha = sha_file(self.godot)

        self.verified = materializer.verify_r43_source_set(self.project)
        self.cache_plan = cache.build_cache_redirect_plan(self.project, self.cache_transaction_root)
        self.bindings = self._build_bindings()
        self.descriptor_path = self._build_descriptor()
        self._install_runtime_authorization()

        owner.EXPECTED_GODOT_SHA256 = self.godot_sha
        owner.R43_MATERIALIZER_SHA256 = sha_file(MATERIALIZER_PATH)
        owner.CACHE_REDIRECT_SHA256 = sha_file(CACHE_PATH)
        owner.CAPTURE_RUNTIME_SOURCE_PINS = {"test_only/runtime_pin.txt": hashlib.sha256(b"runtime-pin").hexdigest()}
        (self.project / "test_only").mkdir()
        (self.project / "test_only" / "runtime_pin.txt").write_bytes(b"runtime-pin")

    def tearDown(self):
        self.temp.cleanup()

    def _build_bindings(self):
        result = {}
        for row in self.verified["rows"]:
            selector = row["selector"]
            binding = {
                "schema": "C11DE-E1-CHALLENGE-VIEWPORT-BINDING-V3",
                "schema_version": "1.0",
                "status": "CHALLENGE_VIEWPORT_BOUND_PREPARE_ONLY_NOT_DISPATCHED",
                "builder": "E1_SERVICE_ONLY",
                "builder_service_sha256": self.service_sha,
                "content_type": "challenges",
                "intent_sha256": row["intent_sha256"],
                "intent_hash": row["intent_hash"],
                "selection": {"field": "variant_id", "value": selector},
                "source_identity": {
                    "source_config_sha256": row["source_config_sha256"],
                    "editorial_envelope_sha256": row["envelope_file_sha256"],
                },
                "capture_route": {
                    "route_id": owner.ROUTE_ID,
                    "manifest_schema": owner.CAPTURE_MANIFEST_SCHEMA,
                    "fps": 60,
                    "sampling": "ALL_NATIVE_FRAMES_NO_DOWNSAMPLE",
                    "movie_writer": False,
                    "audio_output": False,
                },
                "lifecycle": {
                    "process_owner": "E1_SERVICE_ONLY",
                    "max_concurrent_godot_processes": 1,
                    "lock_scope": "OS_INTERPROCESS_EXCLUSIVE",
                },
                "d_editorial_gate": {
                    "validated_by": "C11E_CHALLENGE_ENVELOPE_CONTRACT_NOT_D9_10_GENERIC_ADAPTER",
                    "envelope_validation_status": "PASS_C11E_CHALLENGE_ENVELOPE",
                },
                "governance": {
                    "runtime_authorized": False,
                    "dispatch_authorized": False,
                    "media_created": False,
                    "movie_writer": False,
                    "audio_output": False,
                    "pcm_artifacts": False,
                    "ffmpeg": False,
                    "ffprobe": False,
                    "mux": False,
                    "release_authority": "NONE",
                },
            }
            binding["binding_sha256"] = canonical_sha(binding)
            binding_path = self.binding_dir / f"{selector}.json"
            raw = (json.dumps(binding, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
            binding_path.write_bytes(raw)
            result[selector] = {
                "binding": binding,
                "binding_path": str(binding_path),
                "binding_file_sha256": hashlib.sha256(raw).hexdigest(),
            }
        return result

    def _build_descriptor(self):
        result = materializer.write_prepared_batch_descriptor(
            project_root=self.project,
            batch_output_directory=self.batch_dir,
            verified_source_set=self.verified,
            bindings=self.bindings,
            source_config_pins={x["selector"]: x["source_config_sha256"] for x in self.verified["rows"]},
            e1_service_sha256=self.service_sha,
            process_owner_sha256=sha_file(PROCESS_OWNER_PATH),
            godot_executable_path=self.godot,
            godot_executable_sha256=self.godot_sha,
            godot_version=owner.EXPECTED_GODOT_VERSION,
            cache_redirect_plan=self.cache_plan,
            canonical_lock_path=self.lock_path,
            wrapper_scene=owner.WRAPPER_SCENE,
            capture_source_pins={"test_only/runtime_pin.txt": hashlib.sha256(b"runtime-pin").hexdigest()},
        )
        return pathlib.Path(result["descriptor_path"])

    def _install_runtime_authorization(self):
        descriptor = json.loads(self.descriptor_path.read_text(encoding="utf-8"))
        auth_path = pathlib.Path(descriptor["runtime_authorization_path"])
        d48_path = pathlib.Path(descriptor["d4_8_resolution_path"])
        auth_path.parent.mkdir(parents=True, exist_ok=True)
        auth_id = "AUTH-VIEWPORT-V2-TEST-0001"
        d48 = {
            "schema": owner.D48_SCHEMA,
            "status": "APPROVED_TEST_ONLY_ONE_SHOT",
            "scope": owner.ROUTE_ID,
            "authorization_id": auth_id,
            "protected_d4_8_policy_sha256": owner.EXPECTED_D4_8_POLICY_SHA256,
            "cache_redirect_authorized": True,
            "project_reparse_point_authorized": True,
            "cache_redirect_plan_sha256": descriptor["cache_redirect_plan_sha256"],
            "release_authority": "NONE",
        }
        d48_sha = write_json(d48_path, d48)
        descriptor["d4_8_resolution_sha256"] = d48_sha
        descriptor.pop("descriptor_sha256", None)
        descriptor["descriptor_sha256"] = canonical_sha(descriptor)
        descriptor_payload = (json.dumps(descriptor, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
        self.descriptor_path.write_bytes(descriptor_payload)
        descriptor_sha = hashlib.sha256(descriptor_payload).hexdigest()
        auth = {
            "schema": owner.AUTH_SCHEMA,
            "status": "AUTHORIZED_ONE_SHOT",
            "one_shot": True,
            "runtime_authorized": True,
            "dispatch_authorized": True,
            "release_authority": "NONE",
            "authorization_id": auth_id,
            "batch_descriptor_sha256": descriptor_sha,
            "e1_service_sha256": self.service_sha,
            "project_root": str(self.project.resolve()),
            "godot_executable_sha256": self.godot_sha,
            "d4_8_resolution_sha256": d48_sha,
            "selectors": list(owner.SELECTORS),
            "total_frames": 3600,
            "process_count": 6,
            "max_concurrent_godot_processes": 1,
            "capture_route_id": owner.ROUTE_ID,
            "process_timeout_seconds": 300,
            "expires_utc": "2999-01-01T00:00:00+00:00",
            "cache_redirect_authorized": True,
            "project_reparse_point_authorized": True,
            "cache_redirect_plan_sha256": descriptor["cache_redirect_plan_sha256"],
        }
        write_json(auth_path, auth)
        self.descriptor = descriptor
        self.authorization_id = auth_id
        self.d48_sha = d48_sha

    def _fake_process_factory(self, *, unkillable=False, fail_start=False, interrupt_wait=False):
        def factory(args, **kwargs):
            if fail_start:
                raise OSError("synthetic process start failure")
            manifest_arg = next(x for x in args if x.startswith("--c11e-frame-capture-manifest="))
            manifest_path = pathlib.Path(manifest_arg.split("=", 1)[1])
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            selector = manifest["selector"]
            output = pathlib.Path(manifest["output_dir"])
            output.mkdir(parents=True, exist_ok=False)
            for index in range(manifest["expected_frames"]):
                (output / f"frame_{index:06d}.png").write_bytes(tiny_png())
            auth_path = pathlib.Path(manifest["runtime_authorization_path"])
            consumption_path = pathlib.Path(manifest["authorization_consumption_receipt_path"])
            receipt = {
                "schema": owner.CAPTURE_RECEIPT_SCHEMA,
                "status": "PASS_FRAME_POST_DRAW_PNG_CAPTURE_WITH_D_CONSUMER",
                "selector": selector,
                "gameplay_seed": manifest["expected_gameplay_seed"],
                "fps": 60,
                "expected_frames": manifest["expected_frames"],
                "captured_frames": manifest["expected_frames"],
                "first_frame_index": 0,
                "last_frame_index": manifest["expected_frames"] - 1,
                "viewport_width": 540,
                "viewport_height": 960,
                "capture_method": "ROOT_VIEWPORT_TEXTURE_GET_IMAGE_AFTER_FRAME_POST_DRAW",
                "writer": "Image.save_png",
                "downsample": False,
                "process_owner": "E1_SERVICE_ONLY",
                "release_authority": "NONE",
                "canonical_audio_absent_or_null": True,
                "audio_output_argument_absent": True,
                "movie_writer_argument_absent": True,
                "first_post_draw_timeline_cursor": 1,
                "last_post_draw_timeline_cursor": manifest["expected_frames"],
                "frame_index_rule": "frame_index = timeline_cursor_after_advance - 1",
                "frame_time_rational": "frame_index/fps",
                "runtime_authorization_id": self.authorization_id,
                "runtime_authorization_file_sha256": manifest["runtime_authorization_file_sha256"],
                "authorization_consumption_receipt_sha256": manifest["authorization_consumption_receipt_sha256"],
                "d4_8_resolution_sha256": self.d48_sha,
                "config_sha256": manifest["source_config_sha256"],
                "editorial_envelope_sha256": manifest["editorial_envelope_sha256"],
                "e1_intent_file_sha256": manifest["e1_intent_file_sha256"],
                "e1_intent_sha256": manifest["e1_intent_sha256"],
                "e1_intent_hash": manifest["e1_intent_hash"],
                "e1_family_binding_file_sha256": manifest["e1_family_binding_file_sha256"],
                "e1_family_binding_sha256": manifest["e1_family_binding_sha256"],
                "d_consumer_summary": {
                    "enabled": True,
                    "failed": False,
                    "frames_seen": manifest["expected_frames"],
                    "mount_count": 1,
                },
            }
            write_json(output / "FRAME_CAPTURE_RECEIPT_V2.json", receipt)
            if unkillable:
                return FakeUnkillableProcess(5000 + len(self.processes), args)
            if interrupt_wait:
                proc = FakeInterruptedProcess(5000 + len(self.processes), args)
                self.processes.append(proc)
                return proc
            proc = FakeCompletedProcess(5000 + len(self.processes), 0)
            proc.args = args
            self.processes.append(proc)
            return proc
        return factory

    def test_r43_batch_provenance_accepts_all_six_historic_rows(self):
        descriptor = self.descriptor
        rows = descriptor["jobs"]
        _module, verified = owner._validate_r43_batch_provenance(self.project, descriptor, rows)
        self.assertEqual(len(verified["rows"]), 6)
        self.assertEqual(verified["total_source_frames"], 3600)

    def test_descriptor_self_hash_is_checked_before_authorization_or_process(self):
        descriptor = json.loads(self.descriptor_path.read_text(encoding="utf-8"))
        descriptor["descriptor_sha256"] = "0" * 64
        self.descriptor_path.write_text(json.dumps(descriptor), encoding="utf-8")
        started = []
        with patch.object(owner, "CAPTURE_RUNTIME_SOURCE_PINS", {"test_only/runtime_pin.txt": hashlib.sha256(b"runtime-pin").hexdigest()}), patch.object(owner, "EXPECTED_GODOT_SHA256", self.godot_sha):
            with self.assertRaisesRegex(owner.ViewportExecutionError, "DESCRIPTOR_SELF_HASH_MISMATCH"):
                owner.execute_batch(self.project, self.descriptor_path, service_path=self.service_path, _process_factory=lambda *a, **k: started.append(True))
        self.assertEqual(started, [])

    def test_cache_permission_missing_fails_before_process_and_consumption(self):
        auth_path = pathlib.Path(self.descriptor["runtime_authorization_path"])
        auth = json.loads(auth_path.read_text(encoding="utf-8"))
        auth["cache_redirect_authorized"] = False
        write_json(auth_path, auth)
        # The descriptor's original auth hash is intentionally not pinned; the
        # runtime gate verifies scope fields before consuming the batch.
        started = []
        with patch.object(owner, "CAPTURE_RUNTIME_SOURCE_PINS", {"test_only/runtime_pin.txt": hashlib.sha256(b"runtime-pin").hexdigest()}), patch.object(owner, "EXPECTED_GODOT_SHA256", self.godot_sha):
            with self.assertRaisesRegex(owner.ViewportExecutionError, "CACHE_REDIRECT_SCOPE_MISSING"):
                owner.execute_batch(self.project, self.descriptor_path, service_path=self.service_path, _process_factory=lambda *a, **k: started.append(True))
        self.assertEqual(started, [])
        self.assertFalse(pathlib.Path(self.descriptor["batch_consumption_receipt_path"]).exists())

    def test_descriptor_and_cache_plan_are_rechecked_before_one_shot(self):
        descriptor = json.loads(self.descriptor_path.read_text(encoding="utf-8"))
        descriptor["cache_redirect_plan"]["project_cache_entry_manifest_sha256"] = "0" * 64
        descriptor["cache_redirect_plan_sha256"] = "0" * 64
        unsigned = dict(descriptor)
        unsigned.pop("descriptor_sha256", None)
        descriptor["descriptor_sha256"] = canonical_sha(unsigned)
        # The cache plan's own self-hash is now invalid. No child process may start.
        self.descriptor_path.write_text(json.dumps(descriptor), encoding="utf-8")
        started = []
        with patch.object(owner, "CAPTURE_RUNTIME_SOURCE_PINS", {"test_only/runtime_pin.txt": hashlib.sha256(b"runtime-pin").hexdigest()}), patch.object(owner, "EXPECTED_GODOT_SHA256", self.godot_sha):
            with self.assertRaisesRegex(owner.ViewportExecutionError, "CACHE_REDIRECT_PLAN_SELF_HASH"):
                owner.execute_batch(self.project, self.descriptor_path, service_path=self.service_path, _process_factory=lambda *a, **k: started.append(True))
        self.assertEqual(started, [])

    def test_six_fake_children_validate_3600_synthetic_pngs_and_restore_cache(self):
        self.processes = []
        original_cache_sha = cache._tree_identity(self.project / ".godot")["sha256"]
        with patch.object(owner, "CAPTURE_RUNTIME_SOURCE_PINS", {"test_only/runtime_pin.txt": hashlib.sha256(b"runtime-pin").hexdigest()}), patch.object(owner, "EXPECTED_GODOT_SHA256", self.godot_sha):
            result = owner.execute_batch(
                self.project,
                self.descriptor_path,
                service_path=self.service_path,
                _process_factory=self._fake_process_factory(),
                _cache_backend=cache.FakeJunctionBackend(),
            )
        self.assertEqual(result["status"], "PASS_E1_OWNED_CHALLENGE_VIEWPORT_BATCH_CAPTURE")
        self.assertEqual(result["total_frames"], 3600)
        self.assertEqual(result["godot_processes_started"], 6)
        self.assertEqual(result["max_concurrent_godot_processes"], 1)
        self.assertEqual(len(self.processes), 6)
        self.assertTrue(result["project_cache_original_restored_byte_identically"])
        self.assertEqual(cache._tree_identity(self.project / ".godot")["sha256"], original_cache_sha)
        self.assertFalse((self.project / ".godot").is_symlink())

    def test_keyboard_interrupt_stops_child_restores_cache_and_writes_terminal_receipt(self):
        original_cache_sha = cache._tree_identity(self.project / ".godot")["sha256"]
        with patch.object(owner, "CAPTURE_RUNTIME_SOURCE_PINS", {"test_only/runtime_pin.txt": hashlib.sha256(b"runtime-pin").hexdigest()}), patch.object(owner, "EXPECTED_GODOT_SHA256", self.godot_sha):
            with self.assertRaisesRegex(owner.ViewportExecutionError, "PROCESS_INTERRUPTED_CHILD_STOPPED"):
                owner.execute_batch(
                    self.project, self.descriptor_path, service_path=self.service_path,
                    _process_factory=self._fake_process_factory(interrupt_wait=True),
                    _cache_backend=cache.FakeJunctionBackend(),
                )
        self.assertEqual(len(self.processes), 1)
        self.assertTrue(self.processes[0].terminated)
        self.assertEqual(cache._tree_identity(self.project / ".godot")["sha256"], original_cache_sha)
        failure = json.loads(pathlib.Path(self.descriptor["batch_receipt_path"]).read_text(encoding="utf-8"))
        self.assertEqual(failure["status"], "FAILED_ONE_SHOT_CONSUMED_NO_RESUME")
        self.assertFalse(failure["cache_redirect_poisoned"])
        self.assertTrue(pathlib.Path(self.descriptor["batch_consumption_receipt_path"]).is_file())

    def test_failed_process_start_consumes_batch_and_restores_cache(self):
        original_cache_sha = cache._tree_identity(self.project / ".godot")["sha256"]
        with patch.object(owner, "CAPTURE_RUNTIME_SOURCE_PINS", {"test_only/runtime_pin.txt": hashlib.sha256(b"runtime-pin").hexdigest()}), patch.object(owner, "EXPECTED_GODOT_SHA256", self.godot_sha):
            with self.assertRaisesRegex(owner.ViewportExecutionError, "synthetic process start failure"):
                owner.execute_batch(
                    self.project,
                    self.descriptor_path,
                    service_path=self.service_path,
                    _process_factory=self._fake_process_factory(fail_start=True),
                    _cache_backend=cache.FakeJunctionBackend(),
                )
        receipt = pathlib.Path(self.descriptor["batch_receipt_path"])
        failure = json.loads(receipt.read_text(encoding="utf-8"))
        self.assertEqual(failure["status"], "FAILED_ONE_SHOT_CONSUMED_NO_RESUME")
        self.assertEqual(failure["godot_processes_started"], 0)
        self.assertEqual(cache._tree_identity(self.project / ".godot")["sha256"], original_cache_sha)
        self.assertTrue(pathlib.Path(self.descriptor["batch_consumption_receipt_path"]).is_file())

    def test_one_shot_replay_is_rejected_without_second_process(self):
        self.processes = []
        with patch.object(owner, "CAPTURE_RUNTIME_SOURCE_PINS", {"test_only/runtime_pin.txt": hashlib.sha256(b"runtime-pin").hexdigest()}), patch.object(owner, "EXPECTED_GODOT_SHA256", self.godot_sha):
            owner.execute_batch(
                self.project,
                self.descriptor_path,
                service_path=self.service_path,
                _process_factory=self._fake_process_factory(),
                _cache_backend=cache.FakeJunctionBackend(),
            )
            with self.assertRaisesRegex(owner.ViewportExecutionError, "ONE_SHOT_ALREADY_CONSUMED"):
                owner.execute_batch(
                    self.project,
                    self.descriptor_path,
                    service_path=self.service_path,
                    _process_factory=self._fake_process_factory(),
                    _cache_backend=cache.FakeJunctionBackend(),
                )
        self.assertEqual(len(self.processes), 6)

    def test_unconfirmed_termination_poisoned_project_lock_and_cache_redirect(self):
        fake_backend = cache.FakeJunctionBackend()
        with patch.object(owner, "CAPTURE_RUNTIME_SOURCE_PINS", {"test_only/runtime_pin.txt": hashlib.sha256(b"runtime-pin").hexdigest()}), patch.object(owner, "EXPECTED_GODOT_SHA256", self.godot_sha):
            with self.assertRaisesRegex(owner.ViewportExecutionError, "TERMINATION_UNCONFIRMED"):
                owner.execute_batch(
                    self.project,
                    self.descriptor_path,
                    service_path=self.service_path,
                    _process_factory=self._fake_process_factory(unkillable=True),
                    _cache_backend=fake_backend,
                )
        lock_bytes = owner.canonical_project_lock_path(self.project).read_bytes()
        self.assertIn(b"POISONED:", lock_bytes)
        poison_files = list(self.cache_transaction_root.glob("POISONED.json"))
        self.assertEqual(len(poison_files), 1)
        self.assertTrue(fake_backend.is_junction(self.project / ".godot"))
        failure = json.loads(pathlib.Path(self.descriptor["batch_receipt_path"]).read_text(encoding="utf-8"))
        self.assertEqual(failure["status"], "FAILED_ONE_SHOT_CONSUMED_NO_RESUME")
        self.assertTrue(failure["cache_redirect_poisoned"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
