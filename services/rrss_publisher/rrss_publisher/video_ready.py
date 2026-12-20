from __future__ import annotations

import json
import re
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from typing import Any
from uuid import UUID

HEX64 = re.compile(r"^[a-f0-9]{64}$")


class ContractError(ValueError):
    pass


def canonical_hash(payload: dict[str, Any]) -> str:
    return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def load_and_validate(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ContractError(f"cannot read manifest: {exc}") from exc
    required = {"schema_version", "event_id", "source_system", "asset_id", "asset_revision", "created_at", "media", "copy", "rights", "disclosures", "release_eligibility"}
    if not isinstance(payload, dict) or set(payload) - {"schema_version","event_id","source_system","asset_id","asset_revision","created_at","media","copy","rights","disclosures","release_eligibility","provenance","extensions"}:
        raise ContractError("unknown top-level field or non-object manifest")
    if required - set(payload) or payload["schema_version"] != "1.0":
        raise ContractError("missing required field or unsupported schema_version")
    try:
        UUID(payload["event_id"]); datetime.fromisoformat(payload["created_at"].replace("Z", "+00:00"))
    except (ValueError, AttributeError) as exc:
        raise ContractError("event_id or created_at is invalid") from exc
    media, rights, eligibility = payload["media"], payload["rights"], payload["release_eligibility"]
    if not isinstance(media, dict) or media.get("mime_type") != "video/mp4" or not HEX64.fullmatch(str(media.get("sha256", ""))) or not isinstance(media.get("size_bytes"), int) or media["size_bytes"] < 1:
        raise ContractError("invalid media declaration")
    if not isinstance(payload["asset_revision"], int) or payload["asset_revision"] < 1:
        raise ContractError("asset_revision must be a positive integer")
    if eligibility.get("status") != "APPROVED_FOR_DISTRIBUTION" or not HEX64.fullmatch(str(eligibility.get("release_receipt_sha256", ""))) or not eligibility.get("release_receipt_id"):
        raise ContractError("release eligibility is not approved and hash-bound")
    if rights.get("video") != "CLEARED" or rights.get("audio") not in {"CLEARED", "NOT_APPLICABLE"} or not rights.get("evidence_ref") or not rights.get("territories"):
        raise ContractError("rights are not cleared with evidence")
    return payload
