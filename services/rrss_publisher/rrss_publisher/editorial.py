from __future__ import annotations
import json
from datetime import UTC, datetime
from hashlib import sha256
from uuid import uuid4
from .database import connect
from .platform_validators import VALIDATORS

PLATFORMS = {"youtube", "instagram", "facebook", "tiktok_manual"}
STATES = {"DRAFT", "PENDING_REVIEW", "APPROVED", "REJECTED", "CANCELLED"}
class NotFoundError(LookupError): pass
class EditorialValidationError(ValueError): pass
class StaleVersionError(ValueError): pass
class InvalidTransitionError(ValueError): pass
def now(): return datetime.now(UTC).isoformat()
def content_hash(content): return sha256(json.dumps(content, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
def validate_content(platform, content):
    if platform not in PLATFORMS: raise EditorialValidationError("unsupported platform")
    required = {"language", "title", "description", "hashtags", "privacy"}
    if set(content) - required or not required <= set(content): raise EditorialValidationError("invalid editorial fields")
    if not isinstance(content["title"], str) or not 1 <= len(content["title"]) <= (100 if platform == "youtube" else 2200): raise EditorialValidationError("title length invalid")
    if not isinstance(content["language"], str) or not isinstance(content["description"], str) or not isinstance(content["hashtags"], list) or not all(isinstance(h, str) and h.startswith("#") and len(h) > 1 for h in content["hashtags"]) or not isinstance(content["privacy"], str): raise EditorialValidationError("invalid editorial types")
    if platform == "tiktok_manual" and content["privacy"] not in {"private", "public"}: raise EditorialValidationError("invalid privacy")
    report=VALIDATORS[platform](content)
    if not report.valid: raise EditorialValidationError("platform validation: " + ",".join(report.blocking))
def create(settings, asset_id, platform, content, actor="operator"):
    validate_content(platform, content); conn=connect(settings.database_path)
    try:
        asset=conn.execute("SELECT revision,sha256 FROM assets WHERE asset_id=? ORDER BY revision DESC LIMIT 1",(asset_id,)).fetchone()
        if not asset: raise NotFoundError("asset not found")
        draft_id=str(uuid4()); stamp=now(); digest=content_hash(content)
        conn.execute("BEGIN IMMEDIATE"); conn.execute("INSERT INTO editorial_drafts VALUES(?,?,?,?,?,?,?,?,?,?)",(draft_id,asset_id,asset[0],platform,1,json.dumps(content,sort_keys=True),digest,"DRAFT",stamp,stamp)); audit(conn,draft_id,"CREATED",actor,1,digest,stamp); conn.execute("COMMIT")
        return get(settings,draft_id)
    finally: conn.close()
def get(settings,draft_id):
    conn=connect(settings.database_path)
    try:
        row=conn.execute("SELECT * FROM editorial_drafts WHERE id=?",(draft_id,)).fetchone()
        if not row: raise NotFoundError("draft not found")
        value=dict(row); value["content"]=json.loads(value.pop("content_json")); return value
    finally: conn.close()
def audit(conn,draft_id,action,actor,version,digest,stamp,detail="{}"): conn.execute("INSERT INTO editorial_audit(draft_id,action,actor,version,content_hash,detail_json,created_at) VALUES(?,?,?,?,?,?,?)",(draft_id,action,actor,version,digest,detail,stamp))
def transition(settings,draft_id,action,actor="operator"):
    conn=connect(settings.database_path)
    try:
        conn.execute("BEGIN IMMEDIATE")
        row=conn.execute("SELECT * FROM editorial_drafts WHERE id=?",(draft_id,)).fetchone()
        if not row: raise NotFoundError("draft not found")
        transitions={"submit":("DRAFT","PENDING_REVIEW"),"approve":("PENDING_REVIEW","APPROVED"),"reject":("PENDING_REVIEW","REJECTED"),"cancel":(("DRAFT","PENDING_REVIEW","REJECTED"),"CANCELLED")}; source,target=transitions.get(action,(None,None))
        if row["state"] not in (source if isinstance(source,tuple) else (source,)): raise InvalidTransitionError("invalid editorial transition")
        stamp=now()
        if action=="approve":
            video_hash=conn.execute("SELECT sha256 FROM assets WHERE asset_id=? AND revision=?",(row["asset_id"],row["asset_revision"])).fetchone()[0]
            conn.execute("INSERT INTO editorial_approvals(id,draft_id,draft_version,content_hash,actor,created_at,asset_id,asset_revision,platform,privacy,video_sha256) VALUES(?,?,?,?,?,?,?,?,?,?,?)",(str(uuid4()),draft_id,row["version"],row["content_hash"],actor,stamp,row["asset_id"],row["asset_revision"],row["platform"],json.loads(row["content_json"])["privacy"],video_hash))
        conn.execute("UPDATE editorial_drafts SET state=?,updated_at=? WHERE id=?",(target,stamp,draft_id)); audit(conn,draft_id,action.upper(),actor,row["version"],row["content_hash"],stamp); conn.execute("COMMIT"); return get(settings,draft_id)
    finally: conn.close()
def edit(settings,draft_id,content,actor="operator",expected_version=None):
    conn=connect(settings.database_path)
    try:
        conn.execute("BEGIN IMMEDIATE")
        row=conn.execute("SELECT * FROM editorial_drafts WHERE id=?",(draft_id,)).fetchone()
        if not row: raise NotFoundError("draft not found")
        if expected_version is None or row["version"] != expected_version: raise StaleVersionError("stale draft version")
        validate_content(row["platform"],content); stamp=now(); digest=content_hash(content); version=row["version"]+1
        conn.execute("UPDATE editorial_approvals SET status='INVALIDATED',invalidated_at=?,invalidation_reason=? WHERE draft_id=? AND status='VALID'",(stamp,"editorial content changed",draft_id)); conn.execute("UPDATE editorial_drafts SET version=?,content_json=?,content_hash=?,state='DRAFT',updated_at=? WHERE id=?",(version,json.dumps(content,sort_keys=True),digest,stamp,draft_id)); audit(conn,draft_id,"EDITED",actor,version,digest,stamp); conn.execute("COMMIT"); return get(settings,draft_id)
    finally: conn.close()
