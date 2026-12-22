from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    database_path: Path
    storage_root: Path
    checkout_root: Path
    ffprobe_path: str = "ffprobe"
    bind_host: str = "127.0.0.1"
    bind_port: int = 8787

    @classmethod
    def from_env(cls) -> "Settings":
        # This is deliberately not based on cwd: services may run from anywhere.
        default_checkout = Path(__file__).resolve().parents[3]
        checkout = Path(os.environ.get("RRSS_CHECKOUT_ROOT", default_checkout)).resolve(strict=False)
        if not (checkout / "AGENTS.md").is_file():
            raise ValueError("RRSS_CHECKOUT_ROOT must identify the checkout containing AGENTS.md")
        runtime = Path(os.environ.get("RRSS_RUNTIME_ROOT", Path.home() / "AppData/Local/RRSSPublisher"))
        database_path = Path(os.environ.get("RRSS_DATABASE_PATH", runtime / "publisher.sqlite3")).resolve(strict=False)
        storage_root = Path(os.environ.get("RRSS_STORAGE_ROOT", runtime / "storage")).resolve(strict=False)
        for value, name in ((database_path, "RRSS_DATABASE_PATH"), (storage_root, "RRSS_STORAGE_ROOT")):
            try:
                value.resolve().relative_to(checkout)
            except ValueError:
                continue
            raise ValueError(f"{name} must be outside the checkout")
        host = os.environ.get("RRSS_BIND_HOST", "127.0.0.1")
        if host not in {"127.0.0.1", "localhost", "::1"}:
            raise ValueError("RRSS_BIND_HOST must remain localhost until authentication is implemented")
        return cls(database_path, storage_root, checkout, os.environ.get("RRSS_FFPROBE_PATH", "ffprobe"), host, int(os.environ.get("RRSS_BIND_PORT", "8787")))
