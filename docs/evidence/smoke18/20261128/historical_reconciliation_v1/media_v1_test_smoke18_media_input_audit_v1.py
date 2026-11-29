from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

MODULE_PATH = Path(__file__).with_name("smoke18_media_input_audit_v1.py")
spec = importlib.util.spec_from_file_location("smoke18_media_input_audit_v1", MODULE_PATH)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)


def put(path: Path, data: bytes) -> dict:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def abs_win(root_name: str, rel: str) -> str:
    return rf"C:\Users\test\Projects\{root_name}\{rel.replace('/', chr(92))}"


def test_safe_join_rejects_parent_escape(tmp_path):
    root = tmp_path / "project"
    root.mkdir()
    try:
        mod.safe_join(root, "../escape.bin")
    except mod.AuditError as exc:
        assert "PATH_ESCAPES_PROJECT_ROOT" in str(exc)
    else:
        raise AssertionError("path traversal accepted")


def test_windows_absolute_path_maps_to_project_root(tmp_path):
    root = tmp_path / "ChallengeEngineV01_STATELESS"
    root.mkdir()
    data = b"native media bytes"
    rel = "artifacts/production/native.mp4"
    target = root / rel
    put(target, data)
    raw = abs_win(root.name, rel)
    resolved = mod.resolve_project_record_path(root, raw)
    assert resolved == target.resolve()


def test_check_file_hash_size_pass_and_mismatch(tmp_path):
    root = tmp_path / "ChallengeEngineV01_STATELESS"
    root.mkdir()
    rel = "media/sample.wav"
    target = root / rel
    meta = put(target, b"sample audio")
    good = mod.check_file(root, rel, meta["sha256"], meta["bytes"], "sample")
    bad = mod.check_file(root, rel, "0" * 64, meta["bytes"] + 1, "sample")
    assert good["status"] == "PASS"
    assert bad["status"] == "MISMATCH"


def test_missing_file_is_reported_not_raised(tmp_path):
    root = tmp_path / "ChallengeEngineV01_STATELESS"
    root.mkdir()
    result = mod.check_file(root, "media/not_here.mp4", "a" * 64, 10, "missing")
    assert result["status"] == "MISSING"


def test_drill_audit_verifies_six_receipts_and_24_media_inputs(tmp_path):
    root = tmp_path / "ChallengeEngineV01_STATELESS"
    root.mkdir()
    rows = []
    for i in range(1, 7):
        sid = f"E6-DR-{i:02d}"
        base = Path("artifacts/production/c11e") / f"E4C-ROW-{i}"
        native_rel = base / "native_source" / f"source_{i}.mp4"
        native_meta = put(root / native_rel, f"video-{i}".encode())
        music = {}
        actual_music = {}
        for variant in ("A", "B", "C"):
            wav_rel = base / "qualification" / f"music_{variant}.wav"
            data = (f"audio-{i}-{variant}").encode()
            meta = put(root / wav_rel, data)
            music[variant] = {"path": abs_win(root.name, str(wav_rel)), **meta}
            actual_music[variant] = {"path": abs_win(root.name, str(wav_rel)), **meta}
        native_abs = abs_win(root.name, str(native_rel))
        receipt_obj = {"native_source": {"path": native_abs, **native_meta}, "family_music": actual_music}
        receipt_rel = base / "E4C_DRILL_AV_QUALIFICATION_RECEIPT.json"
        receipt_bytes = (json.dumps(receipt_obj, sort_keys=True) + "\n").encode()
        receipt_meta = put(root / receipt_rel, receipt_bytes)
        rows.append({
            "scenario_id": sid,
            "family": "visual_drill",
            "historical_E4C_evidence": {
                "receipt_path": str(receipt_rel).replace("\\", "/"),
                "receipt_sha256": receipt_meta["sha256"],
                "receipt_bytes": receipt_meta["bytes"],
                "native_source": {"path": native_abs, **native_meta},
            },
            "music": {"family_music_inputs": music},
        })
    report = mod.audit_drill(root, {"rows": rows})
    assert report["rows_seen"] == 6
    assert report["receipts_pass"] == 6
    assert report["native_mp4_present_and_rehashed"] == 6
    assert report["wav_present_and_rehashed"] == 18
    assert all(r["status"] == "PASS" for r in report["rows"])


def test_loop_audit_verifies_manifests_and_frame_payloads(tmp_path):
    root = tmp_path / "ChallengeEngineV01_STATELESS"
    root.mkdir()
    rows = []
    for i in range(1, 7):
        sid = f"E6-L-{i:02d}"
        run_id = "LSEQ_TEST"
        run_root = root / "artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1" / run_id
        source_png_rel = f"source/{sid}/source_frames/frame_00000000.png"
        composite_png_rel = f"composited/{sid}/composited_frames/frame_00000000.png"
        source_meta = put(run_root / source_png_rel, f"source-{i}".encode())
        composite_meta = put(run_root / composite_png_rel, f"composite-{i}".encode())
        composite_record = {
            "frame_index": 0, "pts": 0, "duration_ticks": 512, "time_base": "1/15360",
            "source": {"png_path": source_png_rel, "png_sha256": source_meta["sha256"]},
            "composite": {"png_path": composite_png_rel, "png_sha256": composite_meta["sha256"]},
        }
        composite_manifest_rel = Path("artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1") / run_id / "composited" / sid / "composited_frames.jsonl"
        comp_bytes = (json.dumps(composite_record, sort_keys=True) + "\n").encode()
        comp_meta = put(root / composite_manifest_rel, comp_bytes)
        source_record = {"frame_index": 0, "pts": 0, "duration_ticks": 512, "time_base": "1/15360", "source_png_path": "source_frames/frame_00000000.png"}
        source_manifest_rel = Path("artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1") / run_id / "source" / sid / "source_frames.jsonl"
        src_bytes = (json.dumps(source_record, sort_keys=True) + "\n").encode()
        src_meta = put(root / source_manifest_rel, src_bytes)
        source_mp4 = root / "source_media" / f"{sid}.mp4"
        mp4_meta = put(source_mp4, f"mp4-{i}".encode())
        rows.append({
            "scenario_id": sid, "family": "visual_loop",
            "source": {"mp4_path": str(source_mp4.relative_to(root)).replace("\\", "/"), "mp4_sha256": mp4_meta["sha256"], "mp4_bytes": mp4_meta["bytes"]},
            "d_composited_sequence": {
                "run_id": run_id,
                "source_frames_manifest_path": str(source_manifest_rel).replace("\\", "/"),
                "source_frames_manifest_sha256": src_meta["sha256"],
                "composite_frames_manifest_path": str(composite_manifest_rel).replace("\\", "/"),
                "composite_frames_manifest_sha256": comp_meta["sha256"],
            },
        })
    report = mod.audit_loop(root, {"rows": rows})
    assert report["rows_seen"] == 6
    assert report["source_mp4_present_and_rehashed"] == 6
    assert report["source_manifests_pass"] == 6
    assert report["composite_manifests_pass"] == 6
    assert report["source_frames_manifest_records"] == 6
    assert report["composite_manifest_records"] == 6
    assert report["png_payload_references"] == 12
    assert report["png_payloads_present_and_hash_valid"] == 12


def test_loop_audit_marks_missing_png_as_blocked(tmp_path):
    root = tmp_path / "ChallengeEngineV01_STATELESS"
    root.mkdir()
    sid = "E6-L-01"
    run_id = "LSEQ_MISSING"
    run_root = root / "artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1" / run_id
    composite_record = {
        "frame_index": 0, "pts": 0, "duration_ticks": 512, "time_base": "1/15360",
        "source": {"png_path": f"source/{sid}/source_frames/frame_00000000.png", "png_sha256": "a" * 64},
        "composite": {"png_path": f"composited/{sid}/composited_frames/frame_00000000.png", "png_sha256": "b" * 64},
    }
    comp_rel = Path("artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1") / run_id / "composited" / sid / "composited_frames.jsonl"
    comp_bytes = (json.dumps(composite_record) + "\n").encode()
    comp_meta = put(root / comp_rel, comp_bytes)
    src_rel = Path("artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1") / run_id / "source" / sid / "source_frames.jsonl"
    src_bytes = (json.dumps({"frame_index": 0}) + "\n").encode()
    src_meta = put(root / src_rel, src_bytes)
    mp4_meta = put(root / "source.mp4", b"mp4")
    row = {"scenario_id": sid, "family": "visual_loop", "source": {"mp4_path": "source.mp4", "mp4_sha256": mp4_meta["sha256"], "mp4_bytes": mp4_meta["bytes"]},
           "d_composited_sequence": {"run_id": run_id, "source_frames_manifest_path": str(src_rel).replace("\\", "/"), "source_frames_manifest_sha256": src_meta["sha256"],
                                     "composite_frames_manifest_path": str(comp_rel).replace("\\", "/"), "composite_frames_manifest_sha256": comp_meta["sha256"]}}
    report = mod.audit_loop(root, {"rows": [row]})
    assert report["png_payload_references"] == 2
    assert report["png_payloads_present_and_hash_valid"] == 0
    assert report["png_payloads_missing"] == 2


def test_project_root_auto_discovery_from_user_projects(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    user_profile = tmp_path / "user"
    checkout = user_profile / "Projects" / "ChallengeEngineV01_STATELESS"
    (checkout / "release").mkdir(parents=True)
    (checkout / "release" / "C11C_FREEZE_PACKAGE_MANIFEST.json").write_text("{}", encoding="utf-8")
    monkeypatch.setenv("USERPROFILE", str(user_profile))
    monkeypatch.delenv("HOME", raising=False)
    assert mod.find_project_root() == checkout.resolve()
