from __future__ import annotations

import json
import shutil
import subprocess
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path
from typing import Any

from .database import connect
from .settings import Settings
from .video_ready import ContractError, canonical_hash, load_and_validate


def _utc() -> str: return datetime.now(UTC).isoformat()

def _hash(path: Path) -> tuple[str, int]:
    digest, size = sha256(), 0
    with path.open("rb") as handle:
        while chunk := handle.read(1024 * 1024): digest.update(chunk); size += len(chunk)
    return digest.hexdigest(), size

def _probe(settings: Settings, video: Path) -> dict[str, Any]:
    try:
        result = subprocess.run([settings.ffprobe_path, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(video)], capture_output=True, text=True, timeout=30, check=True)
        data = json.loads(result.stdout); streams = data.get("streams", [])
        video_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
        if not video_stream: raise ContractError("ffprobe found no video stream")
        return {"duration_seconds": float(data["format"]["duration"]), "width": video_stream.get("width"), "height": video_stream.get("height"), "frame_rate": video_stream.get("avg_frame_rate"), "video_codec": video_stream.get("codec_name"), "audio_codec": next((s.get("codec_name") for s in streams if s.get("codec_type") == "audio"), None)}
    except (OSError, subprocess.SubprocessError, KeyError, ValueError, json.JSONDecodeError) as exc:
        raise ContractError(f"media probe failed: {exc}") from exc

def ingest(settings: Settings, video: Path, manifest_path: Path) -> dict[str, Any]:
    video = video.resolve()
    if not video.is_file() or video.suffix.lower() != ".mp4": raise ContractError("video must be an existing .mp4 file")
    # Explicit read-only operator selection may be anywhere, including this
    # checkout. Only publisher-owned runtime paths are prohibited to avoid
    # self-importing a staged or custodial blob.
    if video.is_relative_to(settings.storage_root.resolve()):
        raise ContractError("cannot import from publisher-owned storage")
    manifest = load_and_validate(manifest_path); payload_hash = canonical_hash(manifest)
    conn = connect(settings.database_path)
    try:
        existing = conn.execute("SELECT payload_sha256, outcome FROM ingest_events WHERE event_id=?", (manifest["event_id"],)).fetchone()
        if existing:
            if existing["payload_sha256"] != payload_hash: raise ContractError("event_id conflicts with a different payload")
            return {"status": "duplicate", "event_id": manifest["event_id"], "outcome": existing["outcome"]}
        settings.storage_root.mkdir(parents=True, exist_ok=True)
        stage = settings.storage_root / ".staging" / manifest["event_id"]
        stage.parent.mkdir(parents=True, exist_ok=True)
        try:
            shutil.copyfile(video, stage); actual_hash, actual_size = _hash(stage)
            if actual_hash != manifest["media"]["sha256"] or actual_size != manifest["media"]["size_bytes"]: raise ContractError("source bytes do not match declared hash and size")
            probe = _probe(settings, stage); destination = settings.storage_root / "assets" / actual_hash[:2] / f"{actual_hash}.mp4"; destination.parent.mkdir(parents=True, exist_ok=True)
            if not destination.exists(): stage.replace(destination)
            else: stage.unlink(missing_ok=True)
            now = _utc(); conn.execute("BEGIN IMMEDIATE")
            conn.execute("INSERT OR IGNORE INTO blobs VALUES(?,?,?,?)", (actual_hash, actual_size, str(destination), now))
            conn.execute("INSERT INTO assets(asset_id,revision,sha256,manifest_json,probe_json,state,created_at) VALUES(?,?,?,?,?,?,?)", (manifest["asset_id"], manifest["asset_revision"], actual_hash, json.dumps(manifest, sort_keys=True), json.dumps(probe, sort_keys=True), "READY_FOR_REVIEW", now))
            conn.execute("INSERT INTO ingest_events VALUES(?,?,?,?,?,?)", (manifest["event_id"], payload_hash, manifest["asset_id"], manifest["asset_revision"], "accepted", now))
            conn.execute("INSERT INTO audit_events(action,subject,detail_json,created_at) VALUES(?,?,?,?)", ("ASSET_INGESTED", f"{manifest['asset_id']}:{manifest['asset_revision']}", json.dumps({"sha256": actual_hash}), now)); conn.execute("COMMIT")
        except Exception:
            if conn.in_transaction: conn.execute("ROLLBACK")
            stage.unlink(missing_ok=True)
            raise
        return {"status": "accepted", "asset_id": manifest["asset_id"], "revision": manifest["asset_revision"], "sha256": actual_hash, "state": "READY_FOR_REVIEW", "probe": probe}
    finally:
        conn.close()

def reconcile_storage(settings: Settings) -> dict[str, list[str]]:
    """Report recoverable inconsistencies without deleting source or valid blobs."""
    result: dict[str, list[str]] = {"abandoned_staging": [], "unreferenced_blobs": [], "missing_blobs": []}
    staging = settings.storage_root / ".staging"
    if staging.exists(): result["abandoned_staging"] = [str(p) for p in staging.iterdir() if p.is_file()]
    conn = connect(settings.database_path)
    try:
        rows = conn.execute("SELECT b.sha256,b.storage_path,COUNT(a.asset_id) refs FROM blobs b LEFT JOIN assets a ON a.sha256=b.sha256 GROUP BY b.sha256,b.storage_path").fetchall()
        for row in rows:
            if not Path(row["storage_path"]).is_file(): result["missing_blobs"].append(row["sha256"])
            elif row["refs"] == 0: result["unreferenced_blobs"].append(row["sha256"])
    finally: conn.close()
    return result
