from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    database_path: Path
    storage_root: Path
    ffprobe_path: str = "ffprobe"
    bind_host: str = "127.0.0.1"
    bind_port: int = 8787

    @classmethod
    def from_env(cls) -> "Settings":
        runtime = Path(os.environ.get("RRSS_RUNTIME_ROOT", Path.home() / "AppData/Local/RRSSPublisher"))
        database_path = Path(os.environ.get("RRSS_DATABASE_PATH", runtime / "publisher.sqlite3"))
        storage_root = Path(os.environ.get("RRSS_STORAGE_ROOT", runtime / "storage"))
        checkout = Path.cwd().resolve()
        for value, name in ((database_path, "RRSS_DATABASE_PATH"), (storage_root, "RRSS_STORAGE_ROOT")):
            try:
                value.resolve().relative_to(checkout)
            except ValueError:
                continue
            raise ValueError(f"{name} must be outside the checkout")
        return cls(database_path, storage_root, os.environ.get("RRSS_FFPROBE_PATH", "ffprobe"), os.environ.get("RRSS_BIND_HOST", "127.0.0.1"), int(os.environ.get("RRSS_BIND_PORT", "8787")))
