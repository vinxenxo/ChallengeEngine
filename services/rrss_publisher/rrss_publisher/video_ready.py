from __future__ import annotations

import json, re
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from typing import Any
from uuid import UUID

HEX64 = re.compile(r"^[a-f0-9]{64}$")
class ContractError(ValueError): pass
def canonical_hash(payload: dict[str, Any]) -> str: return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
def _object(value: Any, keys: set[str], label: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != keys: raise ContractError(f"invalid {label} fields")
    return value
def _aware(value: Any) -> None:
    try: parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError as exc: raise ContractError("invalid timestamp") from exc
    if parsed.tzinfo is None: raise ContractError("timestamp must include timezone")

def load_and_validate(path: Path) -> dict[str, Any]:
    try: payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc: raise ContractError(f"cannot read manifest: {exc}") from exc
    allowed = {"schema_version","event_id","source_system","asset_id","asset_revision","created_at","media","copy","rights","disclosures","distribution_eligibility","provenance"}
    required = allowed - {"provenance"}
    if not isinstance(payload, dict) or not required <= set(payload) or set(payload) - allowed or payload["schema_version"] != "1.0": raise ContractError("invalid top-level VideoReady 1.0 fields")
    try: UUID(payload["event_id"])
    except (ValueError, TypeError) as exc: raise ContractError("event_id must be UUID") from exc
    _aware(payload["created_at"])
    if not isinstance(payload["source_system"], str) or not 2 <= len(payload["source_system"]) <= 80 or not isinstance(payload["asset_id"], str) or not re.fullmatch(r"[A-Za-z0-9._:-]{3,128}", payload["asset_id"]) or not isinstance(payload["asset_revision"], int) or payload["asset_revision"] < 1: raise ContractError("invalid asset identity")
    media = _object(payload["media"], {"filename","sha256","size_bytes","mime_type"}, "media")
    if not isinstance(media["filename"], str) or media["mime_type"] != "video/mp4" or not HEX64.fullmatch(str(media["sha256"])) or type(media["size_bytes"]) is not int or media["size_bytes"] < 1: raise ContractError("invalid media")
    copy = _object(payload["copy"], {"language","title","description","hashtags"}, "copy")
    if not re.fullmatch(r"[a-z]{2}(?:-[A-Z]{2})?", str(copy["language"])) or not isinstance(copy["title"], str) or not copy["title"] or not isinstance(copy["description"], str) or not isinstance(copy["hashtags"], list) or not all(isinstance(tag, str) and re.fullmatch(r"#[^\s#]{1,100}", tag) for tag in copy["hashtags"]): raise ContractError("invalid copy")
    rights = _object(payload["rights"], {"video","audio","territories","evidence_ref"}, "rights")
    if rights["video"] != "CLEARED" or rights["audio"] not in {"CLEARED","NOT_APPLICABLE"} or not isinstance(rights["evidence_ref"], str) or not rights["evidence_ref"] or not isinstance(rights["territories"], list) or not rights["territories"] or not all(re.fullmatch(r"[A-Z]{2}", str(v)) for v in rights["territories"]): raise ContractError("rights are not distribution-ready")
    disclosure = _object(payload["disclosures"], {"ai_generated","paid_partnership","branded_content"}, "disclosures")
    if not all(type(v) is bool for v in disclosure.values()): raise ContractError("invalid disclosures")
    eligibility = _object(payload["distribution_eligibility"], {"status","evidence_ref"}, "distribution_eligibility")
    if eligibility["status"] != "ELIGIBLE_FOR_RECEIPT" or not isinstance(eligibility["evidence_ref"], str) or not eligibility["evidence_ref"]: raise ContractError("asset is not eligible for publisher receipt")
    if "provenance" in payload and (not isinstance(payload["provenance"], dict) or set(payload["provenance"]) - {"producer_name","external_reference","notes"}): raise ContractError("invalid provenance")
    return payload
