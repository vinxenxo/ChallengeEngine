from __future__ import annotations

import json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, ConfigDict, Field

from .database import connect
from .settings import Settings
from .editorial import create, edit, get, transition, NotFoundError, EditorialValidationError, StaleVersionError, InvalidTransitionError

class DraftRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    asset_id: str = Field(min_length=3, max_length=128)
    platform: str = Field(pattern=r"^(youtube|instagram|facebook|tiktok_manual)$")
    content: dict = Field(min_length=1)
class EditRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    content: dict = Field(min_length=1)
    expected_version: int = Field(ge=1)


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
        value = dict(row); value["manifest"] = json.loads(value.pop("manifest_json")); value["probe"] = json.loads(value.pop("probe_json"))
        return value
    @app.post("/api/v1/assets/{asset_id}/preflight")
    def preflight(asset_id: str) -> dict:
        conn = connect(settings.database_path)
        try: row = conn.execute("SELECT state,manifest_json,probe_json FROM assets WHERE asset_id=? ORDER BY revision DESC LIMIT 1", (asset_id,)).fetchone()
        finally: conn.close()
        if not row: raise HTTPException(404, detail="asset not found")
        return {"asset_id": asset_id, "eligible_for_draft": row["state"] == "READY_FOR_REVIEW", "publication_allowed": False, "reason": "editorial approval and configured account are required", "probe": json.loads(row["probe_json"])}
    @app.post("/api/v1/editorial/drafts")
    def create_draft(body: DraftRequest):
        try: return create(settings, body.asset_id, body.platform, body.content)
        except NotFoundError as exc: raise HTTPException(404, detail=str(exc))
        except EditorialValidationError as exc: raise HTTPException(422, detail=str(exc))
    @app.get("/api/v1/editorial/drafts/{draft_id}")
    def draft_detail(draft_id: str):
        try: return get(settings, draft_id)
        except NotFoundError as exc: raise HTTPException(404, detail=str(exc))
    @app.patch("/api/v1/editorial/drafts/{draft_id}")
    def edit_draft(draft_id: str, body: EditRequest):
        try: return edit(settings, draft_id, body.content, expected_version=body.expected_version)
        except StaleVersionError as exc: raise HTTPException(409, detail=str(exc))
        except NotFoundError as exc: raise HTTPException(404, detail=str(exc))
        except EditorialValidationError as exc: raise HTTPException(422, detail=str(exc))
    @app.get("/api/v1/editorial/drafts")
    def draft_list(limit: int = Query(50, ge=1, le=100), offset: int = Query(0, ge=0)):
        conn=connect(settings.database_path)
        try: rows=conn.execute("SELECT id,asset_id,asset_revision,platform,version,state,content_hash,created_at,updated_at FROM editorial_drafts ORDER BY updated_at DESC LIMIT ? OFFSET ?",(min(limit,100),max(offset,0))).fetchall()
        finally: conn.close()
        return [dict(row) for row in rows]
    @app.get("/api/v1/editorial/drafts/{draft_id}/history")
    def draft_history(draft_id: str):
        conn=connect(settings.database_path)
        try:
            if not conn.execute("SELECT 1 FROM editorial_drafts WHERE id=?",(draft_id,)).fetchone(): raise HTTPException(404, detail="draft not found")
            audits=[dict(r) for r in conn.execute("SELECT action,actor,version,content_hash,detail_json,created_at FROM editorial_audit WHERE draft_id=? ORDER BY id",(draft_id,))]
            approvals=[dict(r) for r in conn.execute("SELECT draft_version,content_hash,video_sha256,platform,privacy,status,invalidation_reason,created_at,invalidated_at FROM editorial_approvals WHERE draft_id=? ORDER BY created_at",(draft_id,))]
            return {"audit":audits,"approvals":approvals}
        finally: conn.close()
    @app.post("/api/v1/editorial/drafts/{draft_id}/{action}")
    def draft_action(draft_id: str, action: str):
        if action not in {"submit", "approve", "reject", "cancel"}: raise HTTPException(404, detail="unknown editorial action")
        try: return transition(settings, draft_id, action)
        except LookupError as exc: raise HTTPException(404, detail=str(exc))
        except (InvalidTransitionError, StaleVersionError) as exc: raise HTTPException(409, detail=str(exc))
        except NotFoundError as exc: raise HTTPException(404, detail=str(exc))
        except EditorialValidationError as exc: raise HTTPException(422, detail=str(exc))
    return app
