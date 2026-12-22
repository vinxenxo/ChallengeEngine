from __future__ import annotations

import json
from fastapi import FastAPI, HTTPException

from .database import connect
from .settings import Settings


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings.from_env(); app = FastAPI(title="RRSS Publisher", version="0.1.0")
    @app.get("/health/live")
    def live() -> dict[str, str]: return {"status": "live"}
    @app.get("/health/ready")
    def ready() -> dict[str, str]:
        try: connect(settings.database_path).close(); settings.storage_root.mkdir(parents=True, exist_ok=True)
        except OSError as exc: raise HTTPException(503, detail=str(exc))
        return {"status": "ready"}
    @app.get("/api/v1/assets")
    def assets() -> list[dict]:
        conn = connect(settings.database_path)
        try: rows = conn.execute("SELECT a.asset_id,a.revision,a.sha256,b.size_bytes,a.state,a.created_at FROM assets a JOIN blobs b USING(sha256) ORDER BY a.created_at DESC").fetchall()
        finally: conn.close()
        return [dict(row) for row in rows]
    @app.get("/api/v1/assets/{asset_id}")
    def asset(asset_id: str) -> dict:
        conn = connect(settings.database_path)
        try: row = conn.execute("SELECT * FROM assets WHERE asset_id=? ORDER BY revision DESC LIMIT 1", (asset_id,)).fetchone()
        finally: conn.close()
        if not row: raise HTTPException(404, detail="asset not found")
        value = dict(row); value["manifest"] = json.loads(value.pop("manifest_json")); value["probe"] = json.loads(value.pop("probe_json")); value.pop("storage_path")
        return value
    @app.post("/api/v1/assets/{asset_id}/preflight")
    def preflight(asset_id: str) -> dict:
        conn = connect(settings.database_path)
        try: row = conn.execute("SELECT state,manifest_json,probe_json FROM assets WHERE asset_id=? ORDER BY revision DESC LIMIT 1", (asset_id,)).fetchone()
        finally: conn.close()
        if not row: raise HTTPException(404, detail="asset not found")
        return {"asset_id": asset_id, "eligible_for_draft": row["state"] == "READY_FOR_REVIEW", "publication_allowed": False, "reason": "editorial approval and configured account are required", "probe": json.loads(row["probe_json"])}
    return app
