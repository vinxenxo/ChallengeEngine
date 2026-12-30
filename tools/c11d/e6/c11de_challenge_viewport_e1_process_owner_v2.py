from __future__ import annotations

import contextlib
import datetime as _dt
import hashlib
import importlib.util
import json
import os
import re
import struct
import subprocess
import zlib
import sys
import time
from pathlib import Path
from typing import Any, Callable, Mapping

SCHEMA = "C11DE-E1-CHALLENGE-VIEWPORT-BATCH-DESCRIPTOR-V2"
AUTH_SCHEMA = "C11DE-E6-TEST-ONLY-CHALLENGE-VIEWPORT-RUNTIME-AUTHORIZATION-V1"
D48_SCHEMA = "C11DE-D4_8-TEST-ONLY-RESOLUTION-V1"
CONSUMPTION_SCHEMA = "C11DE-E1-VIEWPORT-AUTH-CONSUMPTION-RECEIPT-V1"
CHILD_AUTH_SCHEMA = AUTH_SCHEMA
CAPTURE_MANIFEST_SCHEMA = "C11DE-CHALLENGE-VIEWPORT-FRAME-CAPTURE-MANIFEST-V3"
CAPTURE_RECEIPT_SCHEMA = "C11DE-CHALLENGE-VIEWPORT-FRAME-CAPTURE-RECEIPT-V3"
ROUTE_ID = "C11DE_CHALLENGE_VIEWPORT_FRAME_POST_DRAW_V3"
WRAPPER_SCENE = "res://tools/c11d/e6/challenge_viewport_capture_v3/C11DEChallengeViewportCaptureHarnessV3.tscn"
EXPECTED_GODOT_SHA256 = "8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d"
EXPECTED_GODOT_VERSION = "4.7.1-stable_mono"
EXPECTED_D4_8_POLICY_SHA256 = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
SELECTORS = ("CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007")
SELECTOR_CONTRACT = {
    "CHALLENGE_001": {"seed": 193847, "frames": 540},
    "CHALLENGE_002": {"seed": 987654, "frames": 600},
    "CHALLENGE_004": {"seed": 314159, "frames": 900},
    "CHALLENGE_005": {"seed": 998877, "frames": 420},
    "CHALLENGE_006": {"seed": 884422, "frames": 540},
    "CHALLENGE_007": {"seed": 7770001, "frames": 600},
}
MAX_TIMEOUT_SECONDS = 1800
MIN_TIMEOUT_SECONDS = 60
R43_MATERIALIZER_REL = "tools/c11d/e6/c11de_challenge_viewport_r43_materializer_v1.py"
R43_MATERIALIZER_SHA256 = "565fa832e0ff873d79297a54f7a735c2e529267104c9f2198ee200cce0513fe8"
CACHE_REDIRECT_REL = "tools/c11d/e6/c11de_godot_project_cache_redirect_v2.py"
CACHE_REDIRECT_SHA256 = "b114a2e8aac55e8a4fc2275ddb0f214884415947124076dc92420f0b2b049923"
CAPTURE_RUNTIME_SOURCE_PINS = {'GeneradorMaestro.gd': 'd42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82', 'Main.tscn': '5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7', 'challenges/CHALLENGE_001.json': 'ec8925fa5b4ab996a791c8cf7f5b139470774720f57880c5b01b2d0aa5b57bea', 'challenges/CHALLENGE_002.json': 'db5d70a28c460e986e785c6787447529372ac5ea3b5a7ff0507667decbe2a160', 'challenges/CHALLENGE_004.json': '6a674c02c2d8831a872691954f1cc40e2492193f9b136f60656730a7be686b71', 'challenges/CHALLENGE_005.json': 'e173736fcbb0e340cd250be1111fa9d38489934d55cc0e0c93835c66f9596e30', 'challenges/CHALLENGE_006.json': '2d7d7397cbb0a2109f300859a5d7c0830ded0553522a5120f61750f5bc0b5694', 'challenges/CHALLENGE_007.json': '269f9588e5a6b7d253e2e944440cc41dc3a9db8967775ffa819edebe729a3a61', 'core/authoring/ChallengeTimeLiine.gd': 'a0276e86ac27389f4abd0d5cd9b998e97a32162de44e2f917d7158255892ce71', 'core/authoring/TemporalCore.gd': 'f076e9090c3d13be63b7ccda91a5861576a4d32eb673380a95272b3b3fa27966', 'core/execution/ChallengeTimelineBuilder.gd': '35a47ad126a2e11577933a03b251f47732e580693e5c08e45d3b6af047c8c9af', 'core/presentation/C11CVisualEditorialLayer.gd': 'f8f718c067a4d7a088cc16f244cc40209e7183bec93e44d8cb66eb6dd404cf7d', 'core/presentation/PresentationTheme.gd': 'dd5f6ba9a9222e0012933637b7dae89c069f4fc296925f490f961e4098b6af7a', 'core/presentation/UnifiedSocialFrame.gd': 'd80c07103f56a2abfe34be60547285e61b0d03b50a5ed93c3c72d4241f6585ba', 'core/timeline/VideoTimeline.gd': '0887364e8ca682e729908cef337c5d7877343d9b85e27954312ca1d104450114', 'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json': '0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07', 'definitions/c11d/production/C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json': '764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5', 'definitions/c11d/test_only/C11DE_CHALLENGE_VIEWPORT_FRAME_CAPTURE_MANIFEST_TEMPLATE_V3.json': 'adcc4105a434cad1e21714bea66763f086466128d5ec762dc75192b430b41ea6', 'definitions/c11d/test_only/C11DE_E1_CHALLENGE_VIEWPORT_BINDING_TEMPLATE_V3.json': 'b2086c2b270fc9fbacfec4108be33e445933544b011b2794297e89898752d880', 'docs/current/d/D1.5_PLATFORM_LAYOUT_TEMPLATE_CONTRACT.md': '3a8e7bfc13a369acaf9d5abe9583f3e93e0990a3b1262b8a839e81ee873c6461', 'docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json': 'aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f', 'docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json.sha256': 'e08e5ba27ebf42e18012dcfbaf6ca78042b184170871df2d82c442cf1fe0e2fc', 'project.godot': 'd20b0f275c58a34881420705bb1990564d719427c550478c434345ced72805d3', 'release/C11C_FREEZE_PACKAGE_MANIFEST.json': 'e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953', 'tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd': 'c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc', 'tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd': 'd17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846', 'tools/c11d/d9/c11e_e6_challenge_capture_route_audit_v1.py': '288fdf5b9bc579e766d6a57e07ee2199c6eaea9054ab8b355f9a38db3fab978d', 'tools/c11d/e6/c11de_challenge_c_factory_h1_v2.py': '2f5df412207ceb6c3428161914ee790ca41d51fa6c7f95da2d12643587aa066c', 'tools/c11d/e6/c11de_challenge_c_factory_h1_v2_r4_3_prepare_only.py': 'da5ec39cc1b3e9c6e493fe327d79431a9db4a45b42684305a7a5f2f1a97dd20c', 'tools/c11d/e6/c11de_e1_family_adapter_binding_v1.py': 'fe533734fc118efbbcaec18a2c26578ab66a2683c2de5521efb904a273c0b37f', 'tools/c11d/e6/c11de_family_dispatcher_h2_v1.py': '36f7b866a079ada7753b0d6c865d99796b05e95bdcd21623e442dab84a63b597', 'tools/c11d/e6/c11e_e6_challenge_visual_pixel_capture_prepare_only_v1.py': 'a4d9d18828f6db2f7f879ac75f2d705f5efabf5d80917b8b472bca1b06888847', 'tools/c11d/e6/challenge_viewport_capture_v3/C11DEChallengeViewportCaptureHarnessV3.gd': '695bfb89b008157a32f1d7430cd34ce2bf2cc1ffd89e69f41dd2ef8d1dd831d2', 'tools/c11d/e6/challenge_viewport_capture_v3/C11DEChallengeViewportCaptureHarnessV3.gd.uid': 'e35c930d6d8b90f5bd84d3583e1665ebbb36d3499b0edd6516d15626ac183f05', 'tools/c11d/e6/challenge_viewport_capture_v3/C11DEChallengeViewportCaptureHarnessV3.tscn': '78d07a35a5da63c18a04b6e62707b663e6b0645b79e3db50ea69ea90d34ffad4', 'tools/c11d/e6/challenge_viewport_capture_v3/C11DEChallengeViewportFramePostDrawObserverV3.gd': '6c986e6d61cfd783051326239522b800f8ef40b92497ae60e104b723e7c46086', 'tools/c11d/e6/challenge_viewport_capture_v3/C11DEChallengeViewportFramePostDrawObserverV3.gd.uid': 'd331fdcee1a611a3f6212a8c5dd9f4333a7707518906371eb9c4ab14f86e3a67'}

class ViewportExecutionError(RuntimeError):
    pass

def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def _sha_file(path: Path) -> str:
    return _sha(path.read_bytes())

def _canonical(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): _canonical(value[k]) for k in sorted(value, key=lambda x: str(x))}
    if isinstance(value, (list, tuple)):
        return [_canonical(x) for x in value]
    return value

def canonical_json(value: Any) -> str:
    return json.dumps(_canonical(value), ensure_ascii=False, separators=(",", ":"), allow_nan=False)

def canonical_sha(value: Any) -> str:
    return _sha(canonical_json(value).encode("utf-8"))

def _is_reparse(path: Path) -> bool:
    is_junction = getattr(path, "is_junction", None)
    return path.is_symlink() or bool(is_junction() if callable(is_junction) else False)

def _absolute_path(value: Any, label: str) -> Path:
    if not isinstance(value, str) or not value.strip():
        raise ViewportExecutionError(f"{label}_PATH_REQUIRED")
    path = Path(value)
    if not path.is_absolute():
        raise ViewportExecutionError(f"{label}_PATH_MUST_BE_ABSOLUTE")
    return path

def _safe_existing_file(value: Any, label: str, *, root: Path | None = None, expected_sha: str | None = None) -> Path:
    path = _absolute_path(value, label)
    current = Path(path.anchor)
    for part in path.parts[1:]:
        current = current / part
        if _is_reparse(current):
            raise ViewportExecutionError(f"{label}_REPARSE_POINT_REFUSED")
    try:
        resolved = path.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise ViewportExecutionError(f"{label}_MISSING_OR_UNRESOLVABLE") from exc
    if not resolved.is_file():
        raise ViewportExecutionError(f"{label}_NOT_REGULAR_FILE")
    if root is not None:
        try:
            resolved.relative_to(root.resolve(strict=True))
        except ValueError as exc:
            raise ViewportExecutionError(f"{label}_ESCAPES_PROJECT_ROOT") from exc
    actual = _sha_file(resolved)
    if expected_sha is not None and actual != expected_sha:
        raise ViewportExecutionError(f"{label}_SHA256_MISMATCH:{actual}")
    return resolved

def _safe_existing_external_file(value: Any, label: str, project_root: Path) -> Path:
    path = _safe_existing_file(value, label)
    try:
        path.relative_to(project_root.resolve(strict=True))
    except ValueError:
        return path
    raise ViewportExecutionError(f"{label}_MUST_BE_OUTSIDE_PROJECT")

def _safe_new_external_path(value: Any, label: str, project_root: Path) -> Path:
    path = _absolute_path(value, label)
    parent = path.parent.resolve(strict=False)
    try:
        parent.relative_to(project_root.resolve(strict=True))
    except ValueError:
        pass
    else:
        raise ViewportExecutionError(f"{label}_MUST_BE_OUTSIDE_PROJECT")
    current = Path(path.anchor)
    for part in path.parts[1:]:
        current = current / part
        if _is_reparse(current):
            raise ViewportExecutionError(f"{label}_REPARSE_POINT_REFUSED")
    if path.exists():
        raise ViewportExecutionError(f"{label}_ALREADY_EXISTS_NO_OVERWRITE")
    return path

def _validate_external_receipt_target(value: Any, label: str, project_root: Path) -> Path:
    """Validate an external receipt target while permitting replay detection."""
    path = _absolute_path(value, label)
    parent = path.parent.resolve(strict=False)
    try:
        parent.relative_to(project_root.resolve(strict=True))
    except ValueError:
        pass
    else:
        raise ViewportExecutionError(f"{label}_MUST_BE_OUTSIDE_PROJECT")
    current = Path(path.anchor)
    for part in path.parts[1:]:
        current = current / part
        if _is_reparse(current):
            raise ViewportExecutionError(f"{label}_REPARSE_POINT_REFUSED")
    if path.exists():
        if not path.is_file():
            raise ViewportExecutionError(f"{label}_EXISTING_TARGET_NOT_REGULAR_FILE")
        raise ViewportExecutionError("BATCH_ONE_SHOT_ALREADY_CONSUMED_OR_RECEIPTED")
    return path

def _read_json(path: Path, label: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise ViewportExecutionError(f"{label}_JSON_INVALID") from exc
    if not isinstance(value, dict):
        raise ViewportExecutionError(f"{label}_MUST_BE_JSON_OBJECT")
    return value

def _require_sha(value: Any, label: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value):
        raise ViewportExecutionError(f"{label}_SHA256_MALFORMED")
    return value

def _write_json_exclusive(path: Path, value: Mapping[str, Any]) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    fd = os.open(str(path), flags, 0o600)
    try:
        with os.fdopen(fd, "wb", closefd=False) as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        os.close(fd)
    return _sha(payload)

def canonical_project_lock_path(project_root: Path) -> Path:
    """Return one deterministic lock path per checkout, independent of descriptor input."""
    root = project_root.resolve(strict=True)
    canonical_root = os.path.normcase(str(root))
    identity = _sha(canonical_root.encode("utf-8"))
    return root.parent / ".c11de_e1_challenge_viewport_locks" / f"{identity}.lock"


class OSInterProcessLock:
    """One OS-level exclusive lock shared by every E1 caller for this checkout."""
    def __init__(self, path: Path):
        self.path = path
        self.stream = None
        self.locked = False
    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.stream = open(self.path, "a+b")
        self.stream.seek(0, os.SEEK_END)
        if self.stream.tell() == 0:
            self.stream.write(b"\0")
            self.stream.flush()
            os.fsync(self.stream.fileno())
        self.stream.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(self.stream.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except (OSError, BlockingIOError) as exc:
            self.stream.close()
            self.stream = None
            raise ViewportExecutionError("E1_VIEWPORT_PROCESS_LOCK_ALREADY_HELD") from exc
        self.locked = True
        self.stream.seek(0)
        lock_state = self.stream.read()
        if b"POISONED:" in lock_state:
            self._unlock_and_close()
            raise ViewportExecutionError("E1_VIEWPORT_PROCESS_LOCK_POISONED_OPERATOR_REVIEW_REQUIRED")
        return self
    def poison(self, reason: str) -> None:
        if self.stream is None or not self.locked:
            raise ViewportExecutionError("E1_VIEWPORT_LOCK_POISON_REQUIRES_HELD_LOCK")
        marker = b"\nPOISONED:" + _sha(reason.encode("utf-8", errors="replace")).encode("ascii") + b"\n"
        self.stream.seek(0, os.SEEK_END)
        self.stream.write(marker)
        self.stream.flush()
        os.fsync(self.stream.fileno())
    def _unlock_and_close(self) -> None:
        if self.stream is not None:
            try:
                if self.locked:
                    self.stream.seek(0)
                    if os.name == "nt":
                        import msvcrt
                        msvcrt.locking(self.stream.fileno(), msvcrt.LK_UNLCK, 1)
                    else:
                        import fcntl
                        fcntl.flock(self.stream.fileno(), fcntl.LOCK_UN)
            finally:
                self.stream.close()
                self.stream = None
                self.locked = False
    def __exit__(self, exc_type, exc, tb):
        self._unlock_and_close()


def _validate_intent(path: Path, row: Mapping[str, Any], selector: str, seed: int) -> dict[str, Any]:
    intent = _read_json(path, "E1_INTENT")
    supplied = intent.get("intent_sha256")
    unsigned = dict(intent)
    unsigned.pop("intent_sha256", None)
    if not isinstance(supplied, str) or canonical_sha(unsigned) != supplied:
        raise ViewportExecutionError(f"E1_INTENT_SELF_HASH_MISMATCH:{selector}")
    if intent.get("schema") != "C11-E-PRODUCTION-INTENT-V1" or intent.get("status") != "PREPARED_E1_NOT_DISPATCHED" or intent.get("service_version") != "0.4.0-E4C":
        raise ViewportExecutionError(f"E1_INTENT_NOT_PREPARE_ONLY_R43_HISTORICAL:{selector}")
    if row.get("r43_provenance", {}).get("legacy_service_version") != "0.4.0-E4C":
        raise ViewportExecutionError(f"E1_INTENT_R43_LEGACY_PROVENANCE_MISSING:{selector}")
    request = intent.get("request")
    selection = request.get("selection") if isinstance(request, dict) else None
    if not isinstance(selection, dict) or selection.get("content_type") != "challenges" or selection.get("variant_id") != selector:
        raise ViewportExecutionError(f"E1_INTENT_SELECTOR_MISMATCH:{selector}")
    if intent.get("seed_domains", {}).get("gameplay", {}).get("value") != seed:
        raise ViewportExecutionError(f"E1_INTENT_SEED_MISMATCH:{selector}")
    if intent.get("delivery", {}).get("audio_enabled") is not False:
        raise ViewportExecutionError(f"E1_DELIVERY_AUDIO_MUST_BE_FALSE:{selector}")
    if intent.get("family_adapter", {}).get("status") != "NOT_CONNECTED_E1":
        raise ViewportExecutionError(f"E1_SEALED_ADAPTER_STATE_CHANGED:{selector}")
    boundary = intent.get("execution_boundary", {})
    if boundary.get("dispatch_authorized") is not False or boundary.get("renderer_input_emitted") is not False or boundary.get("media_created") is not False or boundary.get("d4_8") != "BLOCKED" or boundary.get("release_authority") != "NONE":
        raise ViewportExecutionError(f"E1_INTENT_GOVERNANCE_NOT_FAIL_CLOSED:{selector}")
    expected_intent_sha = row.get("e1_intent_sha256")
    expected_intent_hash = row.get("e1_intent_hash")
    if not isinstance(expected_intent_sha, str) or supplied != expected_intent_sha:
        raise ViewportExecutionError(f"E1_INTENT_HASH_BINDING_MISMATCH:{selector}")
    if intent.get("identity", {}).get("intent_hash") != expected_intent_hash:
        raise ViewportExecutionError(f"E1_INTENT_CANONICAL_IDENTITY_HASH_MISMATCH:{selector}")
    return intent


def _validate_envelope(path: Path, selector: str, intent: Mapping[str, Any], expected_sha: str) -> dict[str, Any]:
    actual = _sha_file(path)
    if actual != expected_sha:
        raise ViewportExecutionError(f"D_ENVELOPE_SHA256_MISMATCH:{selector}")
    sidecar = _safe_existing_file(str(Path(str(path) + ".sha256")), "D_ENVELOPE_SIDECAR")
    sidecar_value = sidecar.read_text(encoding="ascii", errors="strict").strip().split()[0].lower()
    if sidecar_value != actual:
        raise ViewportExecutionError(f"D_ENVELOPE_SHA256_SIDECAR_MISMATCH:{selector}")
    envelope = _read_json(path, "D_ENVELOPE")
    if envelope.get("schema") != "C11E-CHALLENGE-LIVE-EDITORIAL-ENVELOPE-V1" or envelope.get("status") != "PREPARED_E1_NOT_DISPATCHED":
        raise ViewportExecutionError(f"D_ENVELOPE_NOT_PREPARE_ONLY:{selector}")
    if envelope.get("content_type") != "challenges" or envelope.get("challenge_id") != selector:
        raise ViewportExecutionError(f"D_ENVELOPE_SELECTOR_MISMATCH:{selector}")
    identity = intent.get("identity", {})
    if envelope.get("intent_hash") != identity.get("intent_hash") or envelope.get("request_id") != intent.get("request", {}).get("request_id"):
        raise ViewportExecutionError(f"D_ENVELOPE_E1_IDENTITY_MISMATCH:{selector}")
    fields = envelope.get("fields")
    expected = {
        "title": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW",
        "subtitle": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW",
        "player_name": "BLOCKED_GEOMETRY_UNRESOLVED",
        "challenge_label": "BLOCKED_GEOMETRY_UNRESOLVED",
        "call_to_action": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW",
        "language": "METADATA_ONLY",
    }
    if not isinstance(fields, list):
        raise ViewportExecutionError(f"D_ENVELOPE_FIELD_LIST_MISSING:{selector}")
    seen = {}
    for item in fields:
        if not isinstance(item, dict):
            raise ViewportExecutionError(f"D_ENVELOPE_FIELD_ROW_INVALID:{selector}")
        key = item.get("field")
        if key in seen:
            raise ViewportExecutionError(f"D_ENVELOPE_FIELD_DUPLICATE:{selector}:{key}")
        seen[key] = item.get("disposition")
    if seen != expected:
        raise ViewportExecutionError(f"D_ENVELOPE_FIELD_POLICY_MISMATCH:{selector}")
    return envelope


def _validate_viewport_binding(path: Path, selector: str, intent: Mapping[str, Any], expected_file_sha: str, expected_service_sha: str) -> dict[str, Any]:
    if _sha_file(path) != expected_file_sha:
        raise ViewportExecutionError(f"VIEWPORT_BINDING_FILE_SHA_MISMATCH:{selector}")
    binding = _read_json(path, "VIEWPORT_BINDING")
    supplied = binding.get("binding_sha256")
    unsigned = dict(binding)
    unsigned.pop("binding_sha256", None)
    if binding.get("schema") != "C11DE-E1-CHALLENGE-VIEWPORT-BINDING-V3" or binding.get("status") != "CHALLENGE_VIEWPORT_BOUND_PREPARE_ONLY_NOT_DISPATCHED":
        raise ViewportExecutionError(f"VIEWPORT_BINDING_SCHEMA_OR_STATUS_MISMATCH:{selector}")
    if supplied != canonical_sha(unsigned):
        raise ViewportExecutionError(f"VIEWPORT_BINDING_SELF_HASH_MISMATCH:{selector}")
    if binding.get("builder") != "E1_SERVICE_ONLY" or binding.get("builder_service_sha256") != expected_service_sha:
        raise ViewportExecutionError(f"VIEWPORT_BINDING_NOT_BUILT_BY_PINNED_E1:{selector}")
    d_gate = binding.get("d_editorial_gate", {})
    if d_gate.get("validated_by") != "C11E_CHALLENGE_ENVELOPE_CONTRACT_NOT_D9_10_GENERIC_ADAPTER" or d_gate.get("envelope_validation_status") != "PASS_C11E_CHALLENGE_ENVELOPE":
        raise ViewportExecutionError(f"VIEWPORT_BINDING_D_ENVELOPE_VALIDATOR_IDENTITY_MISMATCH:{selector}")
    if binding.get("intent_sha256") != intent.get("intent_sha256") or binding.get("intent_hash") != intent.get("identity", {}).get("intent_hash"):
        raise ViewportExecutionError(f"VIEWPORT_BINDING_INTENT_MISMATCH:{selector}")
    selection = binding.get("selection", {})
    if binding.get("content_type") != "challenges" or selection.get("field") != "variant_id" or selection.get("value") != selector:
        raise ViewportExecutionError(f"VIEWPORT_BINDING_SELECTOR_MISMATCH:{selector}")
    life = binding.get("lifecycle", {})
    if life.get("process_owner") != "E1_SERVICE_ONLY" or life.get("max_concurrent_godot_processes") != 1 or life.get("lock_scope") != "OS_INTERPROCESS_EXCLUSIVE":
        raise ViewportExecutionError(f"VIEWPORT_BINDING_LIFECYCLE_MISMATCH:{selector}")
    route = binding.get("capture_route", {})
    if route.get("route_id") != ROUTE_ID or route.get("manifest_schema") != CAPTURE_MANIFEST_SCHEMA or route.get("fps") != 60 or route.get("sampling") != "ALL_NATIVE_FRAMES_NO_DOWNSAMPLE" or route.get("movie_writer") is not False or route.get("audio_output") is not False:
        raise ViewportExecutionError(f"VIEWPORT_BINDING_CAPTURE_ROUTE_MISMATCH:{selector}")
    gov = binding.get("governance", {})
    if any(gov.get(k) is not False for k in ("runtime_authorized", "dispatch_authorized", "media_created", "movie_writer", "audio_output", "pcm_artifacts", "ffmpeg", "ffprobe", "mux")) or gov.get("release_authority") != "NONE":
        raise ViewportExecutionError(f"VIEWPORT_BINDING_GOVERNANCE_NOT_PREPARE_ONLY:{selector}")
    return binding


def _validate_capture_runtime_sources(root: Path, descriptor: Mapping[str, Any]) -> None:
    supplied = descriptor.get("capture_source_pins")
    if not isinstance(supplied, dict) or supplied != CAPTURE_RUNTIME_SOURCE_PINS:
        raise ViewportExecutionError("CAPTURE_RUNTIME_SOURCE_PIN_SET_MISMATCH")
    for relative, expected in CAPTURE_RUNTIME_SOURCE_PINS.items():
        pin = _safe_existing_file(str(root / Path(*relative.split("/"))), "CAPTURE_RUNTIME_SOURCE", root=root, expected_sha=expected)
        if not pin.is_file():
            raise ViewportExecutionError(f"CAPTURE_RUNTIME_SOURCE_MISSING:{relative}")


def _load_pinned_project_module(root: Path, relative: str, expected_sha: str, module_name: str):
    module_path = root / Path(*relative.split("/"))
    _safe_existing_file(str(module_path), "PINNED_RUNTIME_HELPER", root=root, expected_sha=expected_sha)
    existing = sys.modules.get(module_name)
    if existing is not None:
        return existing
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    if spec is None or spec.loader is None:
        raise ViewportExecutionError(f"PINNED_RUNTIME_HELPER_IMPORT_SPEC_INVALID:{relative}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    try:
        spec.loader.exec_module(module)
    except Exception:
        sys.modules.pop(module_name, None)
        raise
    return module


def _validate_r43_batch_provenance(root: Path, descriptor: Mapping[str, Any], rows: list[Mapping[str, Any]]) -> tuple[Any, dict[str, Any]]:
    source_set = descriptor.get("r43_source_set")
    if not isinstance(source_set, Mapping):
        raise ViewportExecutionError("R43_SOURCE_SET_PROVENANCE_MISSING")
    materializer = _load_pinned_project_module(
        root, R43_MATERIALIZER_REL, R43_MATERIALIZER_SHA256, "c11de_viewport_r43_materializer_owner_v2"
    )
    verified = materializer.verify_r43_source_set(root, source_set.get("receipt_path"))
    if verified.get("receipt_sha256") != source_set.get("receipt_sha256") or verified.get("receipt_sidecar_sha256") != source_set.get("receipt_sidecar_sha256"):
        raise ViewportExecutionError("R43_MASTER_RECEIPT_OR_SIDECAR_BINDING_MISMATCH")
    by_selector = {item["selector"]: item for item in verified["rows"]}
    if set(by_selector) != set(SELECTORS):
        raise ViewportExecutionError("R43_VERIFIED_SELECTOR_SET_MISMATCH")
    for row in rows:
        selector = row.get("selector")
        observed = by_selector.get(selector)
        provenance = row.get("r43_provenance")
        if observed is None or not isinstance(provenance, Mapping):
            raise ViewportExecutionError(f"R43_ROW_PROVENANCE_MISSING:{selector}")
        expected = {
            "receipt_path": verified["receipt_path"],
            "receipt_sha256": verified["receipt_sha256"],
            "row_identity_sha256": observed["r43_row_identity_sha256"],
            "legacy_service_version": "0.4.0-E4C",
            "intent_payload_sha256": observed["intent_file_sha256"],
            "envelope_payload_sha256": observed["envelope_file_sha256"],
        }
        if dict(provenance) != expected:
            raise ViewportExecutionError(f"R43_ROW_PROVENANCE_IDENTITY_MISMATCH:{selector}")
        if row.get("e1_intent_path") != observed["intent_path"] or row.get("e1_intent_file_sha256") != observed["intent_file_sha256"] or row.get("editorial_envelope_path") != observed["envelope_path"] or row.get("editorial_envelope_sha256") != observed["envelope_file_sha256"]:
            raise ViewportExecutionError(f"R43_ROW_PAYLOAD_PATH_OR_HASH_MISMATCH:{selector}")
        if row.get("source_config_sha256") != observed["source_config_sha256"] or row.get("source_config_path") != observed["source_config_path"]:
            raise ViewportExecutionError(f"R43_ROW_SOURCE_CONFIG_MISMATCH:{selector}")
    return materializer, verified


def _validate_cache_redirect_plan(root: Path, descriptor: Mapping[str, Any], cache_module) -> dict[str, Any]:
    plan = descriptor.get("cache_redirect_plan")
    if not isinstance(plan, Mapping) or plan.get("schema") != cache_module.SCHEMA or plan.get("status") != "PREPARED_READ_ONLY_NO_REDIRECT_CREATED":
        raise ViewportExecutionError("CACHE_REDIRECT_PLAN_SCHEMA_OR_STATUS_INVALID")
    unsigned = dict(plan)
    supplied = unsigned.pop("plan_sha256", None)
    if supplied != canonical_sha(unsigned) or supplied != descriptor.get("cache_redirect_plan_sha256"):
        raise ViewportExecutionError("CACHE_REDIRECT_PLAN_SELF_HASH_OR_DESCRIPTOR_BINDING_INVALID")
    if plan.get("project_root") != str(root) or plan.get("external_transaction_root") != descriptor.get("cache_redirect_transaction_root"):
        raise ViewportExecutionError("CACHE_REDIRECT_PLAN_PROJECT_OR_OUTPUT_ROOT_MISMATCH")
    if descriptor.get("governance", {}).get("project_cache_redirect_runtime_authorized") is not False:
        raise ViewportExecutionError("CACHE_REDIRECT_DESCRIPTOR_MUST_REMAIN_PREPARE_ONLY")
    fresh = cache_module.build_cache_redirect_plan(root, plan.get("external_transaction_root"))
    if fresh.get("plan_sha256") != supplied:
        raise ViewportExecutionError("CACHE_REDIRECT_PREFLIGHT_PLAN_DRIFT")
    return dict(plan)


def _future_expiry(auth: Mapping[str, Any]) -> None:
    expiry = auth.get("expires_utc")
    try:
        expiry_dt = _dt.datetime.fromisoformat(str(expiry).replace("Z", "+00:00"))
        if expiry_dt.tzinfo is None or expiry_dt <= _dt.datetime.now(_dt.timezone.utc):
            raise ViewportExecutionError("RUNTIME_AUTHORIZATION_EXPIRED_OR_TIMEZONE_MISSING")
    except ValueError as exc:
        raise ViewportExecutionError("RUNTIME_AUTHORIZATION_EXPIRY_INVALID") from exc


def _validate_job(root: Path, row: Mapping[str, Any], service_sha: str) -> dict[str, Any]:
    selector = row.get("selector")
    if selector not in SELECTOR_CONTRACT:
        raise ViewportExecutionError(f"UNSUPPORTED_CHALLENGE_SELECTOR:{selector}")
    spec = SELECTOR_CONTRACT[selector]
    if row.get("gameplay_seed") != spec["seed"] or row.get("expected_frames") != spec["frames"] or row.get("fps") != 60 or row.get("viewport_size") != [540, 960]:
        raise ViewportExecutionError(f"CHALLENGE_FRAME_CONTRACT_MISMATCH:{selector}")
    config = _safe_existing_file(row.get("source_config_path"), "SOURCE_CONFIG", root=root, expected_sha=_require_sha(row.get("source_config_sha256"), "SOURCE_CONFIG"))
    envelope_path = _safe_existing_file(row.get("editorial_envelope_path"), "D_ENVELOPE", root=root, expected_sha=_require_sha(row.get("editorial_envelope_sha256"), "D_ENVELOPE"))
    intent_path = _safe_existing_file(row.get("e1_intent_path"), "E1_INTENT", root=root, expected_sha=_require_sha(row.get("e1_intent_file_sha256"), "E1_INTENT_FILE"))
    binding_path = _safe_existing_external_file(row.get("e1_viewport_binding_path"), "VIEWPORT_BINDING", root)
    if _sha_file(binding_path) != _require_sha(row.get("e1_viewport_binding_file_sha256"), "VIEWPORT_BINDING_FILE"):
        raise ViewportExecutionError("VIEWPORT_BINDING_SHA256_MISMATCH")
    config_obj = _read_json(config, "SOURCE_CONFIG")
    if config_obj.get("challenge_id", config_obj.get("id")) != selector or config_obj.get("generation", {}).get("seed") != spec["seed"]:
        raise ViewportExecutionError(f"SOURCE_CONFIG_SELECTOR_OR_SEED_MISMATCH:{selector}")
    # The canonical v2 config must have audio absent/null. No audio writer is used.
    if config_obj.get("audio") not in (None, {}, False):
        raise ViewportExecutionError(f"CANONICAL_AUDIO_PRESENT_CAPTURE_BLOCKED:{selector}")
    intent = _validate_intent(intent_path, row, selector, spec["seed"])
    envelope = _validate_envelope(envelope_path, selector, intent, row["editorial_envelope_sha256"])
    binding = _validate_viewport_binding(binding_path, selector, intent, row["e1_viewport_binding_file_sha256"], service_sha)
    binding_sources = binding.get("source_identity", {})
    if binding_sources.get("source_config_sha256") != row["source_config_sha256"] or binding_sources.get("editorial_envelope_sha256") != row["editorial_envelope_sha256"]:
        raise ViewportExecutionError(f"VIEWPORT_BINDING_SOURCE_IDENTITY_MISMATCH:{selector}")
    # All generated runtime evidence and output paths must be fresh and outside the checkout.
    out = _safe_new_external_path(row.get("output_dir"), "OUTPUT_DIR", root)
    capture_manifest = _safe_new_external_path(row.get("capture_manifest_path"), "CAPTURE_MANIFEST", root)
    child_auth = _safe_new_external_path(row.get("child_runtime_authorization_path"), "CHILD_RUNTIME_AUTH", root)
    child_consumption = _safe_new_external_path(row.get("child_consumption_receipt_path"), "CHILD_CONSUMPTION_RECEIPT", root)
    log_path = _safe_new_external_path(row.get("log_path"), "PROCESS_LOG", root)
    return {
        "selector": selector,
        "gameplay_seed": spec["seed"],
        "expected_frames": spec["frames"],
        "fps": 60,
        "viewport_size": [540, 960],
        "source_config_path": str(config),
        "source_config_sha256": row["source_config_sha256"],
        "editorial_envelope_path": str(envelope_path),
        "editorial_envelope_sha256": row["editorial_envelope_sha256"],
        "e1_intent_path": str(intent_path),
        "e1_intent_file_sha256": row["e1_intent_file_sha256"],
        "e1_intent_sha256": intent["intent_sha256"],
        "e1_intent_hash": intent["identity"]["intent_hash"],
        "e1_viewport_binding_path": str(binding_path),
        "e1_viewport_binding_file_sha256": row["e1_viewport_binding_file_sha256"],
        "e1_viewport_binding_sha256": binding["binding_sha256"],
        "output_dir": str(out),
        "capture_manifest_path": str(capture_manifest),
        "child_runtime_authorization_path": str(child_auth),
        "child_consumption_receipt_path": str(child_consumption),
        "log_path": str(log_path),
    }


def _png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    signature = b"\x89PNG\r\n\x1a\n"
    if not data.startswith(signature):
        raise ViewportExecutionError(f"PNG_SIGNATURE_INVALID:{path.name}")
    offset = len(signature)
    width = height = None
    saw_idat = saw_iend = False
    while offset + 12 <= len(data):
        length = struct.unpack(">I", data[offset:offset+4])[0]
        chunk_type = data[offset+4:offset+8]
        chunk_end = offset + 8 + length
        if chunk_end + 4 > len(data):
            raise ViewportExecutionError(f"PNG_CHUNK_TRUNCATED:{path.name}")
        chunk_data = data[offset+8:chunk_end]
        expected_crc = struct.unpack(">I", data[chunk_end:chunk_end+4])[0]
        actual_crc = zlib.crc32(chunk_type + chunk_data) & 0xFFFFFFFF
        if actual_crc != expected_crc:
            raise ViewportExecutionError(f"PNG_CHUNK_CRC_MISMATCH:{path.name}")
        if chunk_type == b"IHDR":
            if width is not None or length != 13:
                raise ViewportExecutionError(f"PNG_IHDR_INVALID:{path.name}")
            width, height = struct.unpack(">II", chunk_data[:8])
        elif chunk_type == b"IDAT":
            saw_idat = True
        elif chunk_type == b"IEND":
            if length != 0 or chunk_end + 4 != len(data):
                raise ViewportExecutionError(f"PNG_IEND_INVALID:{path.name}")
            saw_iend = True
            break
        offset = chunk_end + 4
    if width is None or height is None or not saw_idat or not saw_iend:
        raise ViewportExecutionError(f"PNG_STRUCTURE_INCOMPLETE:{path.name}")
    return width, height


def _validate_capture_output(job: Mapping[str, Any], child: Mapping[str, Any], d4_8_sha: str) -> dict[str, Any]:
    out = Path(job["output_dir"])
    if not out.is_dir() or _is_reparse(out):
        raise ViewportExecutionError(f"CAPTURE_OUTPUT_DIR_MISSING_OR_REPARSE:{job['selector']}")
    receipt_path = out / "FRAME_CAPTURE_RECEIPT_V2.json"
    if not receipt_path.is_file() or receipt_path.is_symlink():
        raise ViewportExecutionError(f"CAPTURE_RECEIPT_MISSING:{job['selector']}")
    receipt = _read_json(receipt_path, "CAPTURE_RECEIPT")
    if receipt.get("schema") != CAPTURE_RECEIPT_SCHEMA or receipt.get("status") != "PASS_FRAME_POST_DRAW_PNG_CAPTURE_WITH_D_CONSUMER":
        raise ViewportExecutionError(f"CAPTURE_RECEIPT_STATUS_INVALID:{job['selector']}")
    checks = {
        "selector": job["selector"], "gameplay_seed": job["gameplay_seed"], "fps": 60,
        "expected_frames": job["expected_frames"], "captured_frames": job["expected_frames"],
        "first_frame_index": 0, "last_frame_index": job["expected_frames"] - 1,
        "viewport_width": 540, "viewport_height": 960,
        "capture_method": "ROOT_VIEWPORT_TEXTURE_GET_IMAGE_AFTER_FRAME_POST_DRAW",
        "writer": "Image.save_png", "downsample": False, "process_owner": "E1_SERVICE_ONLY",
        "release_authority": "NONE", "canonical_audio_absent_or_null": True,
        "audio_output_argument_absent": True, "movie_writer_argument_absent": True,
        "first_post_draw_timeline_cursor": 1,
        "last_post_draw_timeline_cursor": job["expected_frames"],
        "frame_index_rule": "frame_index = timeline_cursor_after_advance - 1",
        "frame_time_rational": "frame_index/fps",
        "runtime_authorization_id": child["authorization_id"],
        "runtime_authorization_file_sha256": child["auth_sha"],
        "authorization_consumption_receipt_sha256": child["consumption_sha"],
        "d4_8_resolution_sha256": d4_8_sha,
    }
    for key, expected in checks.items():
        if receipt.get(key) != expected:
            raise ViewportExecutionError(f"CAPTURE_RECEIPT_FIELD_MISMATCH:{job['selector']}:{key}")
    identity_checks = {
        "config_sha256": job["source_config_sha256"],
        "editorial_envelope_sha256": job["editorial_envelope_sha256"],
        "e1_intent_file_sha256": job["e1_intent_file_sha256"],
        "e1_intent_sha256": job["e1_intent_sha256"],
        "e1_intent_hash": job["e1_intent_hash"],
        "e1_family_binding_file_sha256": job["e1_viewport_binding_file_sha256"],
        "e1_family_binding_sha256": job["e1_viewport_binding_sha256"],
    }
    for key, expected in identity_checks.items():
        if receipt.get(key) != expected:
            raise ViewportExecutionError(f"CAPTURE_RECEIPT_INPUT_IDENTITY_MISMATCH:{job['selector']}:{key}")
    d_summary = receipt.get("d_consumer_summary", {})
    if d_summary.get("enabled") is not True or d_summary.get("failed") is not False or d_summary.get("frames_seen") != job["expected_frames"] or d_summary.get("mount_count") != 1:
        raise ViewportExecutionError(f"CAPTURE_RECEIPT_D_CONSUMER_AUDIT_FAILED:{job['selector']}")
    expected_names = {f"frame_{index:06d}.png" for index in range(job["expected_frames"])} | {receipt_path.name}
    actual_names = {p.name for p in out.iterdir()}
    if actual_names != expected_names:
        raise ViewportExecutionError(f"CAPTURE_OUTPUT_INVENTORY_MISMATCH:{job['selector']}")
    hashes = []
    for index in range(job["expected_frames"]):
        path = out / f"frame_{index:06d}.png"
        if not path.is_file() or path.is_symlink() or _png_dimensions(path) != (540, 960):
            raise ViewportExecutionError(f"CAPTURE_PNG_INVALID:{job['selector']}:{index}")
        hashes.append({"name": path.name, "bytes": path.stat().st_size, "sha256": _sha_file(path)})
    return {"selector": job["selector"], "frames": job["expected_frames"], "capture_receipt_sha256": _sha_file(receipt_path), "frame_hashes": hashes}


def _capture_manifest(job: Mapping[str, Any], *, runtime_auth_path: Path, runtime_auth_sha: str, consumption_path: Path, consumption_sha: str, d4_8_sha: str) -> dict[str, Any]:
    return {
        "schema": CAPTURE_MANIFEST_SCHEMA,
        "status": "E1_RUNTIME_AUTHORIZED_ONE_SHOT",
        "selector": job["selector"],
        "expected_gameplay_seed": job["gameplay_seed"],
        "expected_fps": 60,
        "expected_frames": job["expected_frames"],
        "expected_viewport_size": [540, 960],
        "source_config_path": job["source_config_path"],
        "source_config_sha256": job["source_config_sha256"],
        "editorial_envelope_path": job["editorial_envelope_path"],
        "editorial_envelope_sha256": job["editorial_envelope_sha256"],
        "e1_intent_path": job["e1_intent_path"],
        "e1_intent_file_sha256": job["e1_intent_file_sha256"],
        "e1_intent_sha256": job["e1_intent_sha256"],
        "e1_intent_hash": job["e1_intent_hash"],
        "e1_family_binding_path": job["e1_viewport_binding_path"],
        "e1_family_binding_file_sha256": job["e1_viewport_binding_file_sha256"],
        "e1_family_binding_sha256": job["e1_viewport_binding_sha256"],
        "output_dir": job["output_dir"],
        "runtime_authorization_path": str(runtime_auth_path),
        "runtime_authorization_file_sha256": runtime_auth_sha,
        "authorization_consumption_receipt_path": str(consumption_path),
        "authorization_consumption_receipt_sha256": consumption_sha,
        "d4_8_resolution_sha256": d4_8_sha,
        "expected_frame_names": f"frame_000000.png through frame_{job['expected_frames']-1:06d}.png",
        "required_cli_user_arguments": [
            "--config=<absolute source config>",
            "--c11e-editorial-envelope=<absolute D envelope>",
            "--c11e-frame-capture-manifest=<absolute E1 manifest>",
        ],
        "d_editorial_gate": {
            "consumer_required": True,
            "required_visible_fields": ["title", "subtitle", "call_to_action"],
            "required_blocked_fields": ["player_name", "challenge_label"],
            "blocked_geometry_disposition_allowed": True,
            "blocked_geometry_fields_must_not_be_rendered": True,
            "minimum_mount_count": 1,
        },
        "frame_mapping": {
            "main_process_action_order": ["apply_state_k", "d_consumer_apply_state_k", "timeline.advance_to_k_plus_1", "render", "frame_post_draw"],
            "captured_timeline_cursor_first": 1,
            "captured_timeline_cursor_last": job["expected_frames"],
            "frame_index_rule": "frame_index = timeline_cursor_after_advance - 1",
            "frame_time_rational": "frame_index/60",
            "sampling": "ALL_NATIVE_FRAMES_NO_DOWNSAMPLE",
        },
        "governance": {
            "process_owner": "E1_SERVICE_ONLY", "max_concurrent_godot_processes": 1,
            "movie_writer": False, "headless": False, "audio_output": False,
            "pcm_artifacts": False, "ffmpeg": False, "ffprobe": False, "mux": False,
            "project_output_writes": False, "dispatch_authorized": True,
            "runtime_authorized": True, "release_authority": "NONE",
        },
    }


def execute_batch(project_root: Path | str, descriptor_path: Path | str, *, service_path: Path | str, _process_factory: Callable[..., Any] | None = None, _lock_factory: Callable[[Path], Any] = OSInterProcessLock, _cache_backend: Any = None) -> dict[str, Any]:
    """E1-only entry point: consume one TEST_ONLY batch once, run six Godot children sequentially, validate PNGs."""
    root = Path(project_root).resolve(strict=True)
    descriptor_file = _safe_existing_file(str(descriptor_path), "BATCH_DESCRIPTOR")
    try:
        descriptor_file.relative_to(root)
    except ValueError:
        pass
    else:
        raise ViewportExecutionError("BATCH_DESCRIPTOR_MUST_BE_OUTSIDE_PROJECT")
    descriptor_sha = _sha_file(descriptor_file)
    descriptor = _read_json(descriptor_file, "BATCH_DESCRIPTOR")
    if descriptor.get("schema") != SCHEMA or descriptor.get("status") != "PREPARED_E1_NOT_DISPATCHED":
        raise ViewportExecutionError("BATCH_DESCRIPTOR_SCHEMA_OR_STATUS_INVALID")
    descriptor_unsigned = dict(descriptor)
    supplied_descriptor_sha = descriptor_unsigned.pop("descriptor_sha256", None)
    if supplied_descriptor_sha != canonical_sha(descriptor_unsigned):
        raise ViewportExecutionError("BATCH_DESCRIPTOR_SELF_HASH_MISMATCH")
    if descriptor.get("capture_route_id") != ROUTE_ID or descriptor.get("selectors") != list(SELECTORS):
        raise ViewportExecutionError("BATCH_DESCRIPTOR_CAPTURE_ROUTE_OR_SELECTOR_SET_MISMATCH")
    if str(Path(descriptor.get("project_root", "")).resolve(strict=True)) != str(root):
        raise ViewportExecutionError("BATCH_DESCRIPTOR_PROJECT_ROOT_MISMATCH")
    rows = descriptor.get("jobs")
    if not isinstance(rows, list) or [r.get("selector") for r in rows if isinstance(r, dict)] != list(SELECTORS):
        raise ViewportExecutionError("BATCH_JOB_SELECTOR_ORDER_MISMATCH")
    # Detect a consumed batch before rebuilding the cache plan. After a successful
    # run the external cache transaction root is intentionally retained as evidence.
    _validate_external_receipt_target(descriptor.get("batch_consumption_receipt_path"), "BATCH_CONSUMPTION_RECEIPT", root)
    _validate_external_receipt_target(descriptor.get("batch_receipt_path"), "BATCH_RECEIPT", root)
    materializer_module, verified_r43 = _validate_r43_batch_provenance(root, descriptor, rows)
    cache_module = _load_pinned_project_module(root, CACHE_REDIRECT_REL, CACHE_REDIRECT_SHA256, "c11de_godot_cache_redirect_owner_v2")
    cache_plan = _validate_cache_redirect_plan(root, descriptor, cache_module)
    service = _safe_existing_file(str(service_path), "E1_SERVICE", root=root)
    service_sha = _sha_file(service)
    if descriptor.get("e1_service_sha256") != service_sha:
        raise ViewportExecutionError("BATCH_DESCRIPTOR_E1_SERVICE_PIN_MISMATCH")
    process_owner_sha = _sha_file(Path(__file__).resolve(strict=True))
    if descriptor.get("process_owner_sha256") != process_owner_sha:
        raise ViewportExecutionError("BATCH_DESCRIPTOR_PROCESS_OWNER_PIN_MISMATCH")
    if descriptor.get("godot_version") != EXPECTED_GODOT_VERSION:
        raise ViewportExecutionError("GODOT_VERSION_PIN_MISMATCH")
    godot = _safe_existing_file(descriptor.get("godot_executable_path"), "GODOT_EXECUTABLE", expected_sha=EXPECTED_GODOT_SHA256)
    if descriptor.get("godot_executable_sha256") != EXPECTED_GODOT_SHA256:
        raise ViewportExecutionError("GODOT_DESCRIPTOR_SHA_MISMATCH")
    if descriptor.get("wrapper_scene") != WRAPPER_SCENE:
        raise ViewportExecutionError("VIEWPORT_WRAPPER_SCENE_NOT_V3")
    gov = descriptor.get("governance", {})
    if gov.get("process_owner") != "E1_SERVICE_ONLY" or gov.get("max_concurrent_godot_processes") != 1 or gov.get("dispatch_authorized") is not False or gov.get("runtime_authorized") is not False or gov.get("movie_writer") is not False or gov.get("audio_output") is not False or gov.get("release_authority") != "NONE":
        raise ViewportExecutionError("BATCH_DESCRIPTOR_GOVERNANCE_NOT_PREPARE_ONLY")
    _validate_capture_runtime_sources(root, descriptor)

    if sum(SELECTOR_CONTRACT[r["selector"]]["frames"] for r in rows) != 3600:
        raise ViewportExecutionError("BATCH_FRAME_BUDGET_MISMATCH")

    auth_path = _safe_existing_external_file(descriptor.get("runtime_authorization_path"), "RUNTIME_AUTHORIZATION", root)
    auth = _read_json(auth_path, "RUNTIME_AUTHORIZATION")
    auth_sha = _sha_file(auth_path)
    d4_8_path = _safe_existing_external_file(descriptor.get("d4_8_resolution_path"), "D4_8_RESOLUTION", root)
    if _sha_file(d4_8_path) != descriptor.get("d4_8_resolution_sha256"):
        raise ViewportExecutionError("D4_8_RESOLUTION_FILE_SHA_MISMATCH")
    d4_8 = _read_json(d4_8_path, "D4_8_RESOLUTION")
    d4_8_sha = _sha_file(d4_8_path)
    if d4_8_sha != EXPECTED_D4_8_POLICY_SHA256 and d4_8.get("protected_d4_8_policy_sha256") != EXPECTED_D4_8_POLICY_SHA256:
        raise ViewportExecutionError("D4_8_PROTECTED_POLICY_PIN_MISMATCH")
    if d4_8.get("schema") != D48_SCHEMA or d4_8.get("status") != "APPROVED_TEST_ONLY_ONE_SHOT" or d4_8.get("scope") != ROUTE_ID or d4_8.get("authorization_id") != auth.get("authorization_id") or d4_8.get("release_authority") != "NONE":
        raise ViewportExecutionError("D4_8_TEST_ONLY_RESOLUTION_NOT_APPROVED_FOR_ROUTE")
    if d4_8.get("cache_redirect_authorized") is not True or d4_8.get("project_reparse_point_authorized") is not True or d4_8.get("cache_redirect_plan_sha256") != cache_plan.get("plan_sha256"):
        raise ViewportExecutionError("D4_8_CACHE_REDIRECT_AND_REPARSE_POINT_AUTHORIZATION_MISSING")
    if auth.get("schema") != AUTH_SCHEMA or auth.get("status") != "AUTHORIZED_ONE_SHOT" or auth.get("one_shot") is not True or auth.get("runtime_authorized") is not True or auth.get("dispatch_authorized") is not True or auth.get("release_authority") != "NONE":
        raise ViewportExecutionError("RUNTIME_AUTHORIZATION_NOT_VALID_ONE_SHOT")
    if auth.get("cache_redirect_authorized") is not True or auth.get("project_reparse_point_authorized") is not True or auth.get("cache_redirect_plan_sha256") != cache_plan.get("plan_sha256"):
        raise ViewportExecutionError("RUNTIME_AUTHORIZATION_CACHE_REDIRECT_SCOPE_MISSING")
    if auth.get("batch_descriptor_sha256") != descriptor_sha or auth.get("e1_service_sha256") != service_sha or auth.get("project_root") != str(root) or auth.get("godot_executable_sha256") != EXPECTED_GODOT_SHA256 or auth.get("d4_8_resolution_sha256") != d4_8_sha:
        raise ViewportExecutionError("RUNTIME_AUTHORIZATION_IDENTITY_MISMATCH")
    if auth.get("selectors") != list(SELECTORS) or auth.get("total_frames") != 3600 or auth.get("process_count") != 6 or auth.get("max_concurrent_godot_processes") != 1 or auth.get("capture_route_id") != ROUTE_ID:
        raise ViewportExecutionError("RUNTIME_AUTHORIZATION_SCOPE_MISMATCH")
    auth_id = auth.get("authorization_id")
    if not isinstance(auth_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{7,127}", auth_id):
        raise ViewportExecutionError("RUNTIME_AUTHORIZATION_ID_INVALID")
    _future_expiry(auth)
    timeout = auth.get("process_timeout_seconds")
    if isinstance(timeout, bool) or not isinstance(timeout, int) or not MIN_TIMEOUT_SECONDS <= timeout <= MAX_TIMEOUT_SECONDS:
        raise ViewportExecutionError("RUNTIME_AUTHORIZATION_PROCESS_TIMEOUT_INVALID")
    batch_consumption_path = _safe_new_external_path(descriptor.get("batch_consumption_receipt_path"), "BATCH_CONSUMPTION_RECEIPT", root)
    batch_receipt_path = _safe_new_external_path(descriptor.get("batch_receipt_path"), "BATCH_RECEIPT", root)
    lock_path = _absolute_path(descriptor.get("lock_path"), "LOCK")
    expected_lock_path = canonical_project_lock_path(root)
    if os.path.normcase(str(lock_path)) != os.path.normcase(str(expected_lock_path)):
        raise ViewportExecutionError("E1_PROCESS_LOCK_PATH_NOT_CANONICAL_FOR_PROJECT")
    current_lock = Path(lock_path.anchor)
    for part in lock_path.parts[1:]:
        current_lock = current_lock / part
        if _is_reparse(current_lock):
            raise ViewportExecutionError("E1_PROCESS_LOCK_REPARSE_POINT_REFUSED")
    try:
        lock_path.parent.resolve(strict=False).relative_to(root)
    except ValueError:
        pass
    else:
        raise ViewportExecutionError("E1_PROCESS_LOCK_MUST_BE_OUTSIDE_PROJECT")

    jobs = [_validate_job(root, row, service_sha) for row in rows]
    process_factory = _process_factory or subprocess.Popen

    def write_failure_receipt(parent_sha: str, jobs_completed: list[dict[str, Any]], failure: str, processes_started: int, child_evidence: list[dict[str, Any]]) -> None:
        failure_receipt = {
            "schema": "C11DE-E1-CHALLENGE-VIEWPORT-BATCH-RECEIPT-V2",
            "status": "FAILED_ONE_SHOT_CONSUMED_NO_RESUME",
            "authorization_id": auth_id,
            "batch_descriptor_sha256": descriptor_sha,
            "batch_consumption_receipt_sha256": parent_sha,
            "d4_8_resolution_sha256": d4_8_sha,
            "cache_redirect_plan_sha256": cache_plan["plan_sha256"],
            "cache_redirect_restore_receipt_path": cache_restore_result.get("receipt_path") if cache_restore_result else None,
            "cache_redirect_restore_receipt_sha256": cache_restore_result.get("receipt_sha256") if cache_restore_result else None,
            "cache_redirect_poisoned": bool(cache_tx_poisoned or (cache_tx_active and not getattr(cache_tx, "_process_stopped", True)) or (cache_tx is not None and (cache_tx.external / "POISONED.json").is_file())),
            "jobs_completed": jobs_completed,
            "jobs_completed_count": len(jobs_completed),
            "child_evidence_materialized_count": len(child_evidence),
            "failure": failure,
            "godot_processes_started": processes_started,
            "max_concurrent_godot_processes": 1,
            "process_owner": "E1_SERVICE_ONLY",
            "movie_writer": False,
            "audio_output": False,
            "ffmpeg": False,
            "ffprobe": False,
            "mux": False,
            "release_authority": "NONE",
        }
        _write_json_exclusive(batch_receipt_path, failure_receipt)

    with _lock_factory(lock_path) as process_lock:
        # Re-read and re-hash all security-relevant inputs after obtaining the OS-level lock.
        if _sha_file(descriptor_file) != descriptor_sha:
            raise ViewportExecutionError("BATCH_DESCRIPTOR_CHANGED_BEFORE_LOCK_CONSUMPTION")
        if _sha_file(service) != service_sha:
            raise ViewportExecutionError("E1_SERVICE_CHANGED_BEFORE_LOCK_CONSUMPTION")
        if _sha_file(godot) != EXPECTED_GODOT_SHA256:
            raise ViewportExecutionError("GODOT_BINARY_CHANGED_BEFORE_LOCK_CONSUMPTION")
        if _sha_file(auth_path) != auth_sha or _sha_file(d4_8_path) != d4_8_sha:
            raise ViewportExecutionError("AUTHORIZATION_OR_D4_8_CHANGED_BEFORE_LOCK_CONSUMPTION")
        auth = _read_json(auth_path, "RUNTIME_AUTHORIZATION")
        _future_expiry(auth)
        d4_8 = _read_json(d4_8_path, "D4_8_RESOLUTION")
        if d4_8.get("authorization_id") != auth_id or d4_8.get("scope") != ROUTE_ID:
            raise ViewportExecutionError("D4_8_AUTHORIZATION_BINDING_CHANGED_BEFORE_CONSUMPTION")
        jobs = [_validate_job(root, row, service_sha) for row in rows]
        _validate_capture_runtime_sources(root, descriptor)
        if batch_consumption_path.exists() or batch_receipt_path.exists():
            raise ViewportExecutionError("BATCH_ONE_SHOT_ALREADY_CONSUMED_OR_RECEIPTED")

        now = _dt.datetime.now(_dt.timezone.utc).isoformat()
        parent_consumption = {
            "schema": CONSUMPTION_SCHEMA,
            "status": "CONSUMED_BY_E1_BEFORE_PROCESS_START",
            "one_shot_consumed": True,
            "authorization_id": auth_id,
            "authorization_file_sha256": auth_sha,
            "batch_descriptor_sha256": descriptor_sha,
            "d4_8_resolution_sha256": d4_8_sha,
            "cache_redirect_plan_sha256": cache_plan["plan_sha256"],
            "cache_redirect_authorized": True,
            "project_reparse_point_authorized": True,
            "selectors": list(SELECTORS),
            "total_frames": 3600,
            "process_owner": "E1_SERVICE_ONLY",
            "consumed_utc": now,
            "release_authority": "NONE",
        }
        parent_consumption_sha = _write_json_exclusive(batch_consumption_path, parent_consumption)
        cache_tx = cache_module.CacheRedirectTransaction(cache_plan, backend=_cache_backend)
        cache_tx_active = False
        cache_tx_poisoned = False
        cache_restore_result = None
        child_evidence: list[dict[str, Any]] = []
        job_results: list[dict[str, Any]] = []
        processes_started = 0
        try:
            # The batch has already been irreversibly consumed. Only now may E1
            # temporarily redirect res://.godot (explicit D4.8 + one-shot approval).
            try:
                cache_tx.begin(
                    runtime_authorized=True,
                    cache_redirect_authorized=True,
                    project_reparse_point_authorized=True,
                )
                cache_tx_active = True
            except Exception:
                # A failed prelaunch rollback can leave the project cache path
                # uncertain. Never release an apparently healthy process lock.
                if (cache_tx.external / "POISONED.json").is_file():
                    cache_tx_poisoned = True
                    process_lock.poison("cache_redirect_prelaunch_rollback_failed")
                raise
            # Materialize child capabilities once; each child consumption is emitted immediately
            # before its own process. The parent batch authorization is already irreversibly consumed.
            for job in jobs:
                child_auth_path = Path(job["child_runtime_authorization_path"])
                child_consumption_path = Path(job["child_consumption_receipt_path"])
                child_auth = {
                    "schema": CHILD_AUTH_SCHEMA,
                    "status": "AUTHORIZED_ONE_SHOT",
                    "one_shot": True,
                    "runtime_authorized": True,
                    "dispatch_authorized": True,
                    "release_authority": "NONE",
                    "authorization_id": auth_id,
                    "parent_authorization_file_sha256": auth_sha,
                    "batch_descriptor_sha256": descriptor_sha,
                    "e1_service_sha256": service_sha,
                    "project_root": str(root),
                    "capture_route_id": ROUTE_ID,
                    "selector": job["selector"],
                    "gameplay_seed": job["gameplay_seed"],
                    "expected_frames": job["expected_frames"],
                    "d4_8_resolution_sha256": d4_8_sha,
                    "cache_redirect_plan_sha256": cache_plan["plan_sha256"],
                    "cache_redirect_authorized": True,
                    "project_reparse_point_authorized": True,
                }
                child_auth_sha = _write_json_exclusive(child_auth_path, child_auth)
                child_evidence.append({
                    "selector": job["selector"], "auth_path": str(child_auth_path), "auth_sha": child_auth_sha,
                    "consumption_path": str(child_consumption_path), "consumption_sha": None,
                    "authorization_id": auth_id,
                })

            for index, (job, child) in enumerate(zip(jobs, child_evidence, strict=True)):
                child_consumption = {
                    "schema": CONSUMPTION_SCHEMA,
                    "status": "CONSUMED_BY_E1_BEFORE_PROCESS_START",
                    "one_shot_consumed": True,
                    "authorization_id": auth_id,
                    "authorization_file_sha256": child["auth_sha"],
                    "parent_batch_consumption_receipt_sha256": parent_consumption_sha,
                    "batch_descriptor_sha256": descriptor_sha,
                    "d4_8_resolution_sha256": d4_8_sha,
                    "selector": job["selector"],
                    "capture_route_id": ROUTE_ID,
                    "process_owner": "E1_SERVICE_ONLY",
                    "consumed_utc": _dt.datetime.now(_dt.timezone.utc).isoformat(),
                }
                child["consumption_sha"] = _write_json_exclusive(Path(child["consumption_path"]), child_consumption)
                capture_manifest_path = Path(job["capture_manifest_path"])
                manifest = _capture_manifest(
                    job,
                    runtime_auth_path=Path(child["auth_path"]), runtime_auth_sha=child["auth_sha"],
                    consumption_path=Path(child["consumption_path"]), consumption_sha=child["consumption_sha"],
                    d4_8_sha=d4_8_sha,
                )
                _write_json_exclusive(capture_manifest_path, manifest)
                log_path = Path(job["log_path"])
                log_path.parent.mkdir(parents=True, exist_ok=True)
                args = [
                    str(godot), "--path", str(root), "--scene", WRAPPER_SCENE,
                    "--fixed-fps", "60", "--",
                    "--config=" + job["source_config_path"],
                    "--c11e-editorial-envelope=" + job["editorial_envelope_path"],
                    "--c11e-frame-capture-manifest=" + str(capture_manifest_path),
                ]
                forbidden = ("--write-movie", "--audio-output", "--headless", "ffmpeg", "ffprobe")
                if any(any(token in arg.lower() for token in forbidden) for arg in args):
                    raise ViewportExecutionError("FORBIDDEN_GODOT_ARGUMENT_EMITTED")
                with log_path.open("xb") as log_stream:
                    proc = process_factory(
                        args, cwd=str(root), stdin=subprocess.DEVNULL, stdout=log_stream,
                        stderr=subprocess.STDOUT, shell=False, close_fds=True,
                    )
                    processes_started += 1
                    try:
                        cache_tx.register_child(int(proc.pid))
                    except BaseException as register_exc:
                        try:
                            proc.terminate()
                            proc.wait(timeout=10)
                            cache_tx.mark_child_stopped()
                        except BaseException as stop_exc:
                            cache_tx.poison(f"{job['selector']}:pid_registration_and_termination_unconfirmed")
                            process_lock.poison(f"{job['selector']}:pid_registration_and_termination_unconfirmed")
                            raise ViewportExecutionError("GODOT_CHILD_TERMINATION_UNCONFIRMED_CACHE_REDIRECT_POISONED") from stop_exc
                        raise ViewportExecutionError(f"GODOT_CHILD_PID_REGISTRATION_FAILED:{job['selector']}:{register_exc}") from register_exc
                    try:
                        return_code = proc.wait(timeout=timeout)
                        cache_tx.mark_child_stopped()
                    except subprocess.TimeoutExpired:
                        try:
                            proc.terminate()
                            try:
                                proc.wait(timeout=10)
                            except subprocess.TimeoutExpired:
                                proc.kill()
                                try:
                                    proc.wait(timeout=10)
                                except subprocess.TimeoutExpired as stop_exc:
                                    cache_tx.poison(f"{job['selector']}:kill_wait_timeout")
                                    process_lock.poison(f"{job['selector']}:kill_wait_timeout")
                                    raise ViewportExecutionError(
                                        f"GODOT_PROCESS_TERMINATION_UNCONFIRMED_CACHE_AND_LOCK_POISONED:{job['selector']}"
                                    ) from stop_exc
                            cache_tx.mark_child_stopped()
                        except ViewportExecutionError:
                            raise
                        except BaseException as stop_exc:
                            cache_tx.poison(f"{job['selector']}:termination_error:{type(stop_exc).__name__}")
                            process_lock.poison(f"{job['selector']}:termination_error:{type(stop_exc).__name__}")
                            raise ViewportExecutionError(
                                f"GODOT_PROCESS_TERMINATION_UNCONFIRMED_CACHE_AND_LOCK_POISONED:{job['selector']}"
                            ) from stop_exc
                        raise ViewportExecutionError(f"GODOT_PROCESS_TIMEOUT:{job['selector']}")
                    except BaseException as wait_exc:
                        # KeyboardInterrupt/SystemExit must not orphan Godot while the
                        # project cache junction is active. Stop and confirm the child
                        # before the outer batch handler attempts cache restoration.
                        try:
                            proc.terminate()
                            try:
                                proc.wait(timeout=10)
                            except subprocess.TimeoutExpired:
                                proc.kill()
                                proc.wait(timeout=10)
                            cache_tx.mark_child_stopped()
                        except BaseException as stop_exc:
                            cache_tx.poison(f"{job['selector']}:interrupt_termination_unconfirmed:{type(stop_exc).__name__}")
                            process_lock.poison(f"{job['selector']}:interrupt_termination_unconfirmed:{type(stop_exc).__name__}")
                            raise ViewportExecutionError(
                                f"GODOT_PROCESS_TERMINATION_UNCONFIRMED_CACHE_AND_LOCK_POISONED:{job['selector']}"
                            ) from stop_exc
                        raise ViewportExecutionError(
                            f"GODOT_PROCESS_INTERRUPTED_CHILD_STOPPED_CACHE_RESTORE_REQUIRED:{job['selector']}:{type(wait_exc).__name__}"
                        ) from wait_exc
                if return_code != 0:
                    raise ViewportExecutionError(f"GODOT_PROCESS_FAILED:{job['selector']}:{return_code}")
                job_result = _validate_capture_output(job, child, d4_8_sha)
                job_result["process_index"] = index + 1
                job_result["capture_manifest_sha256"] = _sha_file(capture_manifest_path)
                job_result["process_log_sha256"] = _sha_file(log_path)
                job_results.append(job_result)

            total_frames = sum(item["frames"] for item in job_results)
            if total_frames != 3600 or len(job_results) != 6:
                raise ViewportExecutionError("BATCH_FINAL_CARDINALITY_MISMATCH")
            try:
                cache_restore_result = cache_tx.restore()
                cache_tx_active = False
            except Exception as restore_exc:
                cache_tx_poisoned = True
                try:
                    cache_tx.poison(f"restore_failed:{type(restore_exc).__name__}:{restore_exc}")
                except Exception:
                    pass
                try:
                    process_lock.poison(f"cache_restore_failed:{type(restore_exc).__name__}")
                except Exception:
                    pass
                cache_tx_active = False
                raise ViewportExecutionError(f"CACHE_RESTORE_FAILED_AND_LOCK_POISONED:{type(restore_exc).__name__}:{restore_exc}") from restore_exc
            result = {
                "schema": "C11DE-E1-CHALLENGE-VIEWPORT-BATCH-RECEIPT-V2",
                "status": "PASS_E1_OWNED_CHALLENGE_VIEWPORT_BATCH_CAPTURE",
                "authorization_id": auth_id,
                "batch_descriptor_sha256": descriptor_sha,
                "batch_consumption_receipt_sha256": parent_consumption_sha,
                "d4_8_resolution_sha256": d4_8_sha,
                "cache_redirect_plan_sha256": cache_plan["plan_sha256"],
                "cache_redirect_restore_receipt_path": cache_restore_result["receipt_path"],
                "cache_redirect_restore_receipt_sha256": cache_restore_result["receipt_sha256"],
                "project_cache_original_restored_byte_identically": True,
                "project_cache_temporary_reparse_point_created_and_removed": True,
                "jobs": job_results,
                "jobs_completed_count": 6,
                "total_frames": total_frames,
                "total_native_duration_seconds": 60,
                "fps": 60,
                "viewport": [540, 960],
                "godot_processes_started": processes_started,
                "max_concurrent_godot_processes": 1,
                "process_owner": "E1_SERVICE_ONLY",
                "movie_writer": False,
                "audio_output": False,
                "pcm_artifacts": False,
                "ffmpeg": False,
                "ffprobe": False,
                "mux": False,
                "release_authority": "NONE",
            }
            result["batch_receipt_sha256"] = _write_json_exclusive(batch_receipt_path, result)
            result["batch_receipt_path"] = str(batch_receipt_path)
            return result
        except BaseException as exc:
            failure = f"{type(exc).__name__}:{exc}"
            if cache_tx_active:
                if getattr(cache_tx, "_process_stopped", False):
                    try:
                        cache_restore_result = cache_tx.restore()
                        cache_tx_active = False
                    except Exception as restore_exc:
                        cache_tx_poisoned = True
                        try:
                            cache_tx.poison(f"restore_failed:{type(restore_exc).__name__}:{restore_exc}")
                        except Exception:
                            pass
                        try:
                            process_lock.poison(f"cache_restore_failed:{type(restore_exc).__name__}")
                        except Exception:
                            pass
                        cache_tx_active = False
                        failure += f";CACHE_RESTORE_FAILED:{type(restore_exc).__name__}:{restore_exc}"
                else:
                    try:
                        cache_tx.poison("child_termination_not_confirmed")
                    except Exception:
                        pass
                    try:
                        process_lock.poison("child_termination_not_confirmed_cache_redirect_left_active")
                    except Exception:
                        pass
                    cache_tx_poisoned = True
                    failure += ";CACHE_REDIRECT_LEFT_ACTIVE_POISONED"
            if cache_tx is not None and (cache_tx.external / "POISONED.json").is_file():
                cache_tx_poisoned = True
            try:
                write_failure_receipt(parent_consumption_sha, job_results, failure, processes_started, child_evidence)
            except Exception as receipt_exc:
                raise ViewportExecutionError(
                    f"{failure}; FAILURE_RECEIPT_WRITE_FAILED:{type(receipt_exc).__name__}:{receipt_exc}"
                ) from exc
            raise ViewportExecutionError(failure) from exc
