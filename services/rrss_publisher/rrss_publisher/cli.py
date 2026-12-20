from __future__ import annotations

import argparse
import json
from pathlib import Path

from .database import connect
from .ingest import ContractError, ingest
from .settings import Settings

def main() -> None:
    parser = argparse.ArgumentParser(prog="rrss-publisher"); sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor")
    item = sub.add_parser("ingest"); item.add_argument("--video", required=True); item.add_argument("--manifest", required=True)
    args = parser.parse_args(); settings = Settings.from_env()
    try:
        if args.command == "doctor":
            connect(settings.database_path).close(); settings.storage_root.mkdir(parents=True, exist_ok=True); print(json.dumps({"status":"ready","database":str(settings.database_path),"storage":str(settings.storage_root)}))
        else: print(json.dumps(ingest(settings, Path(args.video), Path(args.manifest))))
    except (ContractError, OSError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
