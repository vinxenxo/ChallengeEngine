from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import stat
import time
import uuid
from pathlib import Path, PurePosixPath
from typing import Any, Mapping, Protocol

SCHEMA = "C11DE-GODOT-PROJECT-CACHE-REDIRECT-PLAN-V3"
TX_SCHEMA = "C11DE-GODOT-PROJECT-CACHE-REDIRECT-TRANSACTION-V3"
RESTORE_SCHEMA = "C11DE-GODOT-PROJECT-CACHE-REDIRECT-RESTORE-RECEIPT-V3"
POISON_SCHEMA = "C11DE-GODOT-PROJECT-CACHE-REDIRECT-POISON-RECEIPT-V3"
DEFAULT_DATA_DIR = ".godot"


class CacheRedirectError(RuntimeError):
    pass


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _write_json_exclusive(path: Path, value: Mapping[str, Any]) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (json.dumps(dict(value), ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(fd, "wb", closefd=False) as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        os.close(fd)
    return _sha(payload)


def _is_reparse(path: Path) -> bool:
    is_junction = getattr(path, "is_junction", None)
    try:
        return path.is_symlink() or bool(is_junction() if callable(is_junction) else False)
    except OSError:
        return True


def _assert_no_reparse_tree(root: Path) -> None:
    if _is_reparse(root):
        raise CacheRedirectError(f"REPARSE_POINT_REFUSED:{root}")
    for current, dirs, files in os.walk(root, followlinks=False):
        base = Path(current)
        for name in dirs + files:
            child = base / name
            if _is_reparse(child):
                raise CacheRedirectError(f"REPARSE_POINT_REFUSED:{child}")


def _tree_identity(root: Path) -> dict[str, Any]:
    if not root.is_dir() or _is_reparse(root):
        raise CacheRedirectError("GODOT_PROJECT_CACHE_MISSING_OR_REPARSE")
    _assert_no_reparse_tree(root)
    records: list[dict[str, Any]] = []
    for current, dirs, files in os.walk(root, topdown=True, followlinks=False):
        base = Path(current)
        dirs.sort(key=str.casefold)
        files.sort(key=str.casefold)
        for d in dirs:
            path = base / d
            rel = path.relative_to(root).as_posix()
            records.append({"path": rel, "kind": "directory"})
        for name in files:
            path = base / name
            raw = path.read_bytes()
            rel = path.relative_to(root).as_posix()
            records.append({"path": rel, "kind": "file", "bytes": len(raw), "sha256": _sha(raw)})
    records.sort(key=lambda item: (item["path"].casefold(), item["kind"]))
    digest = _sha(json.dumps(records, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8"))
    return {"sha256": digest, "entry_count": len(records), "file_count": sum(x["kind"] == "file" for x in records), "directory_count": sum(x["kind"] == "directory" for x in records), "entries": records}


def _read_setting(text: str, section_name: str, key: str) -> str | None:
    section = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(";") or line.startswith("#"):
            continue
        match = re.fullmatch(r"\[([^]]+)\]", line)
        if match:
            section = match.group(1).strip().lower()
            continue
        if section == section_name.lower() and "=" in line:
            left, right = line.split("=", 1)
            if left.strip().lower() == key.lower():
                return right.strip().split(";", 1)[0].strip()
    return None


def _project_data_dir_name(project_root: Path) -> tuple[str, dict[str, Any]]:
    project_file = project_root / "project.godot"
    if not project_file.is_file() or _is_reparse(project_file):
        raise CacheRedirectError("PROJECT_GODOT_MISSING_OR_REPARSE")
    project_text = project_file.read_text(encoding="utf-8-sig")
    project_value = _read_setting(project_text, "application", "config/use_hidden_project_data_directory")
    override = project_root / "override.cfg"
    override_value = None
    override_sha = None
    if override.exists():
        if not override.is_file() or _is_reparse(override):
            raise CacheRedirectError("OVERRIDE_CFG_NOT_REGULAR")
        override_bytes = override.read_bytes()
        override_sha = _sha(override_bytes)
        override_value = _read_setting(override_bytes.decode("utf-8-sig"), "application", "config/use_hidden_project_data_directory")
    effective = override_value if override_value is not None else project_value
    # Godot 4.7 default is hidden (.godot). Do not silently relocate or rename the project cache.
    if effective is None:
        hidden = True
        source = "GODOT_DEFAULT_TRUE"
    elif effective.lower() in {"true", "1"}:
        hidden = True
        source = "PROJECT_OR_OVERRIDE_TRUE"
    elif effective.lower() in {"false", "0"}:
        hidden = False
        source = "PROJECT_OR_OVERRIDE_FALSE"
    else:
        raise CacheRedirectError("USE_HIDDEN_PROJECT_DATA_DIRECTORY_VALUE_INVALID")
    name = ".godot" if hidden else "godot"
    return name, {
        "project_godot_sha256": _sha(project_file.read_bytes()),
        "override_cfg_present": override.exists(),
        "override_cfg_sha256": override_sha,
        "project_value": project_value,
        "override_value": override_value,
        "effective_value": hidden,
        "effective_source": source,
        "data_directory_name": name,
    }


# One narrowly-scoped exception for a legacy C11-C prototype audio import record.
# The exception is bound to the exact sidecar path, bytes, source URI, UID and one
# missing imported target. It is not a general orphan-import suppression rule.
ORPHAN_IMPORT_ALLOWLIST = (
    {
        "path": "artifacts/prototypes/c11c_art_direction_review/01_Geometric_Waves/GeometricWaves_v1_seed_1824333595_parametric_ribbon_music.wav.import",
        "sidecar_sha256": "32748328fe418d3f2c5433fc9a414e9221e5bfb18611e6797bad3080ff5ce923",
        "source_uri": "res://artifacts/prototypes/c11c_art_direction_review/01_Geometric_Waves/GeometricWaves_v1_seed_1824333595_parametric_ribbon_music.wav",
        "uid": "uid://hcg12k8stif3",
        "missing_target_uri": "res://.godot/imported/GeometricWaves_v1_seed_1824333595_parametric_ribbon_music.wav-554f3c48c97b8967dde5fd715bfd8e71.sample",
        "classification": "STALE_C11C_PROTOTYPE_AUDIO_IMPORT_NO_SOURCE_NO_CACHE_TARGET",
    },
)


def _uid_referenced_by_runtime_resources(project_root: Path, cache_dir_name: str, uid: str) -> list[str]:
    """Return live Godot resource files that reference a UID (excluding docs/inventories)."""
    extensions = {".gd", ".tscn", ".tres", ".godot", ".cfg", ".cs", ".gdshader"}
    matches: list[str] = []
    for current, dirs, files in os.walk(project_root, topdown=True, followlinks=False):
        base = Path(current)
        base_parts = tuple(part.casefold() for part in base.relative_to(project_root).parts)
        if base_parts[:3] == ("artifacts", "maintenance", "quarantine"):
            dirs[:] = []
            continue
        kept: list[str] = []
        for dirname in dirs:
            child = base / dirname
            rel_parts = child.relative_to(project_root).parts
            if dirname.casefold() == cache_dir_name.casefold():
                continue
            if tuple(part.casefold() for part in rel_parts[:3]) == ("artifacts", "maintenance", "quarantine"):
                continue
            if _is_reparse(child):
                raise CacheRedirectError(f"REPARSE_POINT_REFUSED:{child}")
            kept.append(dirname)
        dirs[:] = kept
        for filename in files:
            path = base / filename
            path_parts = tuple(part.casefold() for part in path.relative_to(project_root).parts)
            if path_parts[:3] == ("artifacts", "maintenance", "quarantine"):
                continue
            if path.suffix.casefold() not in extensions:
                continue
            if _is_reparse(path) or not path.is_file():
                raise CacheRedirectError(f"RUNTIME_RESOURCE_NOT_REGULAR:{path}")
            try:
                raw = path.read_bytes()
            except OSError as exc:
                raise CacheRedirectError(f"RUNTIME_RESOURCE_READ_FAILED:{path}") from exc
            if uid.encode("ascii") in raw:
                matches.append(path.relative_to(project_root).as_posix())
    return sorted(matches, key=str.casefold)


def _parse_import_destinations(project_root: Path, cache_dir_name: str) -> dict[str, Any]:
    sidecars: list[dict[str, Any]] = []
    imported_targets: set[str] = set()
    bad_targets: list[str] = []
    missing_source_files: list[dict[str, Any]] = []
    ignored_missing_targets: list[dict[str, Any]] = []
    for sidecar in sorted(project_root.rglob("*.import"), key=lambda p: p.as_posix().casefold()):
        try:
            sidecar.relative_to(project_root / cache_dir_name)
            continue
        except ValueError:
            pass
        if _is_reparse(sidecar) or not sidecar.is_file():
            raise CacheRedirectError(f"IMPORT_SIDECAR_NOT_REGULAR:{sidecar}")
        raw = sidecar.read_bytes()
        text = raw.decode("utf-8-sig", errors="strict")
        rel = sidecar.relative_to(project_root).as_posix()
        sidecar_sha = _sha(raw)
        sidecars.append({"path": rel, "bytes": len(raw), "sha256": sidecar_sha})

        source_match = re.search(r'(?m)^\s*source_file\s*=\s*"(res://[^"\r\n]+)"', text)
        uid_match = re.search(r'(?m)^\s*uid\s*=\s*"(uid://[^"\r\n]+)"', text)
        source_uri = source_match.group(1) if source_match else None
        uid = uid_match.group(1) if uid_match else None
        source_exists = False
        source_path: Path | None = None
        if source_uri is not None:
            source_relative = source_uri[len("res://"):]
            source_posix = PurePosixPath(source_relative)
            if source_posix.is_absolute() or ".." in source_posix.parts or "\\" in source_relative:
                raise CacheRedirectError(f"IMPORT_SOURCE_UNSAFE:{source_uri}")
            source_path = project_root.joinpath(*source_posix.parts)
            source_exists = source_path.is_file() and not _is_reparse(source_path)
            if not source_exists:
                missing_source_files.append({"sidecar_path": rel, "sidecar_sha256": sidecar_sha, "source_uri": source_uri, "uid": uid})

        found = re.findall(r'"(res://[^"\r\n]+)"', text)
        sidecar_targets = sorted({uri for uri in found if uri.startswith(f"res://{cache_dir_name}/imported/")})
        imported_targets.update(sidecar_targets)
        missing_for_sidecar: list[str] = []
        for uri in sidecar_targets:
            relative = uri[len("res://"):]
            if ".." in PurePosixPath(relative).parts or "\\" in relative:
                raise CacheRedirectError(f"IMPORT_DESTINATION_UNSAFE:{uri}")
            target = project_root.joinpath(*PurePosixPath(relative).parts)
            if not target.is_file() or _is_reparse(target):
                missing_for_sidecar.append(uri)

        if missing_for_sidecar:
            matched = None
            for exception in ORPHAN_IMPORT_ALLOWLIST:
                if (
                    rel == exception["path"]
                    and sidecar_sha == exception["sidecar_sha256"]
                    and source_uri == exception["source_uri"]
                    and uid == exception["uid"]
                    and source_exists is False
                    and sidecar_targets == [exception["missing_target_uri"]]
                    and missing_for_sidecar == [exception["missing_target_uri"]]
                ):
                    matched = exception
                    break
            if matched is None:
                bad_targets.extend(missing_for_sidecar)
            else:
                runtime_uid_refs = _uid_referenced_by_runtime_resources(project_root, cache_dir_name, str(uid))
                if runtime_uid_refs:
                    raise CacheRedirectError(
                        "ALLOWLISTED_ORPHAN_UID_REFERENCED:" + str(uid) + ":" + "|".join(runtime_uid_refs[:20])
                    )
                ignored_missing_targets.append({
                    "sidecar_path": rel,
                    "sidecar_sha256": sidecar_sha,
                    "source_uri": source_uri,
                    "uid": uid,
                    "missing_target_uri": exception["missing_target_uri"],
                    "classification": exception["classification"],
                    "runtime_uid_reference_count": 0,
                })

    sidecars.sort(key=lambda x: x["path"].casefold())
    sidecar_sha = _sha(json.dumps(sidecars, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8"))
    if bad_targets:
        raise CacheRedirectError("GODOT_IMPORTED_CACHE_INCOMPLETE:" + "|".join(sorted(set(bad_targets))[:20]))
    return {
        "sidecar_count": len(sidecars),
        "sidecar_manifest_sha256": sidecar_sha,
        "sidecars": sidecars,
        "imported_target_count": len(imported_targets),
        "missing_imported_targets": [],
        "missing_source_files": sorted(missing_source_files, key=lambda x: x["sidecar_path"].casefold()),
        "missing_source_file_count": len(missing_source_files),
        "allowlisted_orphan_import_targets": ignored_missing_targets,
        "allowlisted_orphan_import_target_count": len(ignored_missing_targets),
        "ignored_missing_imported_targets": sorted({x["missing_target_uri"] for x in ignored_missing_targets}),
    }



def _parse_resource_uid_sidecars(project_root: Path, cache_dir_name: str) -> dict[str, Any]:
    """Read-only census of project .uid sidecars; validates IDs and global uniqueness."""
    alphabet = set("abcdefghijklmnopqrstuvwxy012345678")
    rows: list[dict[str, Any]] = []
    seen: dict[str, str] = {}
    for sidecar in sorted(project_root.rglob("*.uid"), key=lambda p: p.as_posix().casefold()):
        try:
            sidecar.relative_to(project_root / cache_dir_name)
            continue
        except ValueError:
            pass
        if _is_reparse(sidecar) or not sidecar.is_file():
            raise CacheRedirectError(f"RESOURCE_UID_SIDECAR_NOT_REGULAR:{sidecar}")
        raw = sidecar.read_bytes()
        try:
            value = raw.decode("ascii", errors="strict").strip()
        except UnicodeDecodeError as exc:
            raise CacheRedirectError(f"RESOURCE_UID_SIDECAR_NOT_ASCII:{sidecar}") from exc
        token = value[6:] if value.startswith("uid://") else ""
        if not token or len(token) > 13 or not set(token) <= alphabet:
            raise CacheRedirectError(f"RESOURCE_UID_SIDECAR_FORMAT_INVALID:{sidecar}")
        rel = sidecar.relative_to(project_root).as_posix()
        prior = seen.get(value)
        if prior is not None:
            raise CacheRedirectError(f"RESOURCE_UID_DUPLICATE:{value}:{prior}:{rel}")
        seen[value] = rel
        rows.append({"path": rel, "uid": value, "bytes": len(raw), "sha256": _sha(raw)})
    rows.sort(key=lambda x: x["path"].casefold())
    digest = _sha(json.dumps(rows, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8"))
    return {"sidecar_count": len(rows), "sidecar_manifest_sha256": digest, "sidecars": rows, "unique_uid_count": len(seen)}

def _safe_external_parent(project_root: Path, external_transaction_root: Path) -> None:
    if not external_transaction_root.is_absolute():
        raise CacheRedirectError("CACHE_TRANSACTION_ROOT_MUST_BE_ABSOLUTE")
    try:
        parent = external_transaction_root.parent.resolve(strict=True)
    except FileNotFoundError as exc:
        raise CacheRedirectError("CACHE_TRANSACTION_PARENT_MISSING") from exc
    root = project_root.resolve(strict=True)
    try:
        parent.relative_to(root)
    except ValueError:
        pass
    else:
        raise CacheRedirectError("CACHE_TRANSACTION_ROOT_MUST_BE_OUTSIDE_PROJECT")
    current = Path(external_transaction_root.anchor)
    for part in external_transaction_root.parts[1:-1]:
        current = current / part
        if current.exists() and _is_reparse(current):
            raise CacheRedirectError("CACHE_TRANSACTION_PARENT_REPARSE_POINT")
    if external_transaction_root.exists() or _is_reparse(external_transaction_root):
        raise CacheRedirectError("CACHE_TRANSACTION_ROOT_ALREADY_EXISTS_OR_REPARSE")
    if os.stat(parent).st_dev != os.stat(root).st_dev:
        raise CacheRedirectError("CACHE_TRANSACTION_MUST_BE_SAME_VOLUME_AS_PROJECT")


def build_cache_redirect_plan(project_root: Path | str, external_transaction_root: Path | str) -> dict[str, Any]:
    """Read-only preflight; does not create, rename, copy, or redirect anything."""
    root = Path(project_root).resolve(strict=True)
    external = Path(external_transaction_root)
    _safe_external_parent(root, external)
    data_name, settings = _project_data_dir_name(root)
    cache = root / data_name
    identity = _tree_identity(cache)
    imports = _parse_import_destinations(root, data_name)
    resource_uids = _parse_resource_uid_sidecars(root, data_name)
    plan: dict[str, Any] = {
        "schema": SCHEMA,
        "status": "PREPARED_READ_ONLY_NO_REDIRECT_CREATED",
        "project_root": str(root),
        "project_root_device": int(os.stat(root).st_dev),
        "project_cache_relative_path": data_name,
        "project_cache_path": str(cache),
        "project_cache_tree": {k: v for k, v in identity.items() if k != "entries"},
        "project_cache_entry_manifest_sha256": identity["sha256"],
        "import_metadata": imports,
        "resource_uid_metadata": resource_uids,
        "settings": settings,
        "external_transaction_root": str(external),
        "same_volume_required": True,
        "temporary_project_reparse_path_required": True,
        "original_cache_preservation": "MOVE_UNMODIFIED_ORIGINAL_TO_EXTERNAL_BACKUP_THEN_COPY_TO_EXTERNAL_RUNTIME_CACHE",
        "restore_policy": "REMOVE_JUNCTION_MOVE_ORIGINAL_BACK_REHASH_BYTE_IDENTICAL",
        "governance": {
            "project_source_files_modified": False,
            "project_cache_modified_during_prepare": False,
            "project_reparse_point_created_during_prepare": False,
            "runtime_authorized": False,
            "release_authority": "NONE",
        },
    }
    plan["plan_sha256"] = _sha(json.dumps(plan, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8"))
    return plan


class JunctionBackend(Protocol):
    def create(self, link_path: Path, target_path: Path) -> None: ...
    def remove(self, link_path: Path) -> None: ...
    def is_junction(self, link_path: Path) -> bool: ...
    def target(self, link_path: Path) -> Path | None: ...


class WindowsJunctionBackend:
    """Create/remove an NTFS mount-point junction directly through Win32; no shell command."""
    IO_REPARSE_TAG_MOUNT_POINT = 0xA0000003
    FSCTL_SET_REPARSE_POINT = 0x000900A4
    GENERIC_WRITE = 0x40000000
    FILE_SHARE_READ = 0x00000001
    FILE_SHARE_WRITE = 0x00000002
    FILE_SHARE_DELETE = 0x00000004
    OPEN_EXISTING = 3
    FILE_FLAG_OPEN_REPARSE_POINT = 0x00200000
    FILE_FLAG_BACKUP_SEMANTICS = 0x02000000

    def __init__(self) -> None:
        if os.name != "nt":
            raise CacheRedirectError("WINDOWS_NTFS_JUNCTION_BACKEND_REQUIRED")
        import ctypes
        self.ctypes = ctypes
        from ctypes import wintypes
        self.kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        self.kernel32.CreateDirectoryW.argtypes = [wintypes.LPCWSTR, wintypes.LPVOID]
        self.kernel32.CreateDirectoryW.restype = wintypes.BOOL
        self.kernel32.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
        self.kernel32.CreateFileW.restype = wintypes.HANDLE
        self.kernel32.DeviceIoControl.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD), wintypes.LPVOID]
        self.kernel32.DeviceIoControl.restype = wintypes.BOOL
        self.kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
        self.kernel32.CloseHandle.restype = wintypes.BOOL
        self.kernel32.RemoveDirectoryW.argtypes = [wintypes.LPCWSTR]
        self.kernel32.RemoveDirectoryW.restype = wintypes.BOOL

    def create(self, link_path: Path, target_path: Path) -> None:
        import ctypes
        import struct
        target = str(target_path.resolve(strict=True))
        if target.startswith("\\\\"):
            substitute = "\\??\\UNC\\" + target.lstrip("\\")
        elif re.match(r"^[A-Za-z]:\\", target):
            substitute = "\\??\\" + target
        else:
            raise CacheRedirectError("JUNCTION_TARGET_PATH_NOT_ABSOLUTE_WINDOWS_PATH")
        print_name = target
        sub_bytes = substitute.encode("utf-16le")
        print_bytes = print_name.encode("utf-16le")
        path_buffer = sub_bytes + b"\x00\x00" + print_bytes + b"\x00\x00"
        data_length = 8 + len(path_buffer)
        reparse = struct.pack(
            "<IHHHHHH", self.IO_REPARSE_TAG_MOUNT_POINT, data_length, 0,
            0, len(sub_bytes), len(sub_bytes) + 2, len(print_bytes),
        ) + path_buffer
        if not self.kernel32.CreateDirectoryW(str(link_path), None):
            raise CacheRedirectError(f"JUNCTION_LINK_DIRECTORY_CREATE_FAILED:{self.ctypes.get_last_error()}")
        handle = self.kernel32.CreateFileW(
            str(link_path), self.GENERIC_WRITE,
            self.FILE_SHARE_READ | self.FILE_SHARE_WRITE | self.FILE_SHARE_DELETE,
            None, self.OPEN_EXISTING,
            self.FILE_FLAG_OPEN_REPARSE_POINT | self.FILE_FLAG_BACKUP_SEMANTICS,
            None,
        )
        invalid = self.ctypes.c_void_p(-1).value
        if handle == invalid:
            self.kernel32.RemoveDirectoryW(str(link_path))
            raise CacheRedirectError(f"JUNCTION_HANDLE_OPEN_FAILED:{self.ctypes.get_last_error()}")
        returned = self.ctypes.c_ulong(0)
        buffer = self.ctypes.create_string_buffer(reparse)
        try:
            ok = self.kernel32.DeviceIoControl(
                handle, self.FSCTL_SET_REPARSE_POINT,
                buffer, len(reparse), None, 0, self.ctypes.byref(returned), None,
            )
            if not ok:
                error = self.ctypes.get_last_error()
                self.kernel32.RemoveDirectoryW(str(link_path))
                raise CacheRedirectError(f"JUNCTION_SET_REPARSE_FAILED:{error}")
        finally:
            self.kernel32.CloseHandle(handle)

    def remove(self, link_path: Path) -> None:
        if not self.is_junction(link_path):
            raise CacheRedirectError("REFUSING_TO_REMOVE_NON_JUNCTION")
        if not self.kernel32.RemoveDirectoryW(str(link_path)):
            raise CacheRedirectError(f"JUNCTION_REMOVE_FAILED:{self.ctypes.get_last_error()}")

    def is_junction(self, link_path: Path) -> bool:
        method = getattr(link_path, "is_junction", None)
        return bool(method() if callable(method) else False)

    def target(self, link_path: Path) -> Path | None:
        if not self.is_junction(link_path):
            return None
        try:
            return link_path.resolve(strict=True)
        except OSError:
            return None


class CacheRedirectTransaction:
    """Transactional .godot cache redirection. Only E1 process owner may call begin/restore."""
    def __init__(self, plan: Mapping[str, Any], *, backend: JunctionBackend | None = None):
        if plan.get("schema") != SCHEMA or plan.get("status") != "PREPARED_READ_ONLY_NO_REDIRECT_CREATED":
            raise CacheRedirectError("CACHE_REDIRECT_PLAN_SCHEMA_OR_STATUS_INVALID")
        unsigned = dict(plan)
        supplied = unsigned.pop("plan_sha256", None)
        actual = _sha(json.dumps(unsigned, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8"))
        if supplied != actual:
            raise CacheRedirectError("CACHE_REDIRECT_PLAN_SELF_HASH_MISMATCH")
        self.plan = dict(plan)
        self.root = Path(str(plan["project_root"])).resolve(strict=True)
        self.cache = self.root / str(plan["project_cache_relative_path"])
        self.external = Path(str(plan["external_transaction_root"]))
        self.backup = self.external / "original_cache_backup"
        self.runtime_cache = self.external / "runtime_cache_external"
        self.state_path = self.external / "transaction_state.json"
        self.backend = backend or WindowsJunctionBackend()
        self._active = False
        self._child_pid: int | None = None
        self._process_stopped = True

    def _assert_original_unchanged(self) -> None:
        current = _tree_identity(self.backup)
        if current["sha256"] != self.plan["project_cache_entry_manifest_sha256"]:
            raise CacheRedirectError("ORIGINAL_CACHE_BACKUP_CHANGED_BEFORE_RESTORE")

    def _write_state(self, state: Mapping[str, Any], suffix: str) -> str:
        temp = self.external / f"transaction_state.{suffix}.tmp"
        payload = (json.dumps(dict(state), ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
        fd = os.open(str(temp), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        try:
            with os.fdopen(fd, "wb", closefd=False) as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
        finally:
            os.close(fd)
        os.replace(temp, self.state_path)
        return _sha(payload)

    def begin(
        self,
        *,
        runtime_authorized: bool,
        cache_redirect_authorized: bool,
        project_reparse_point_authorized: bool,
    ) -> dict[str, Any]:
        if runtime_authorized is not True or cache_redirect_authorized is not True or project_reparse_point_authorized is not True:
            raise CacheRedirectError("CACHE_REDIRECT_REQUIRES_EXPLICIT_ONE_SHOT_AND_REPARSE_POINT_AUTHORIZATION")
        fresh = build_cache_redirect_plan(self.root, self.external)
        if fresh["plan_sha256"] != self.plan["plan_sha256"]:
            raise CacheRedirectError("CACHE_REDIRECT_PREFLIGHT_PLAN_DRIFT")
        self.external.mkdir(parents=False, exist_ok=False)
        state: dict[str, Any] = {
            "schema": TX_SCHEMA,
            "status": "TRANSACTION_INTENT_RECORDED_NO_PROJECT_PATH_CHANGE",
            "project_root": str(self.root),
            "cache_path": str(self.cache),
            "backup_path": str(self.backup),
            "runtime_cache_path": str(self.runtime_cache),
            "baseline_cache_sha256": self.plan["project_cache_entry_manifest_sha256"],
            "import_sidecar_manifest_sha256": self.plan["import_metadata"]["sidecar_manifest_sha256"],
            "resource_uid_sidecar_manifest_sha256": self.plan["resource_uid_metadata"]["sidecar_manifest_sha256"],
            "plan_sha256": self.plan["plan_sha256"],
            "started_utc_epoch": time.time(),
            "pid": None,
            "process_stopped": True,
            "journal": ["INTENT_RECORDED"],
        }
        self._write_state(state, "intent")
        moved_original = False
        link_created = False
        try:
            os.replace(self.cache, self.backup)
            moved_original = True
            state["status"] = "ORIGINAL_CACHE_MOVED_EXTERNAL_BACKUP"
            state["journal"].append("ORIGINAL_CACHE_MOVED")
            self._write_state(state, "original-moved")

            shutil.copytree(self.backup, self.runtime_cache, copy_function=shutil.copy2)
            runtime_identity = _tree_identity(self.runtime_cache)
            if runtime_identity["sha256"] != self.plan["project_cache_entry_manifest_sha256"]:
                raise CacheRedirectError("RUNTIME_CACHE_COPY_NOT_BYTE_IDENTICAL_BEFORE_LAUNCH")
            state["runtime_cache_sha256_before_launch"] = runtime_identity["sha256"]
            state["status"] = "EXTERNAL_RUNTIME_CACHE_READY"
            state["journal"].append("RUNTIME_CACHE_COPIED_AND_VERIFIED")
            self._write_state(state, "runtime-cache-ready")

            self.backend.create(self.cache, self.runtime_cache)
            link_created = self.backend.is_junction(self.cache)
            if not link_created or self.backend.target(self.cache) != self.runtime_cache.resolve(strict=True):
                raise CacheRedirectError("CACHE_REDIRECT_JUNCTION_TARGET_VALIDATION_FAILED")
            self._active = True
            state["status"] = "ACTIVE_RUNTIME_CACHE_REDIRECT"
            state["journal"].append("PROJECT_CACHE_PATH_REDIRECTED")
            state["project_reparse_point_created"] = True
            state["project_cache_temporary_path_mutation"] = True
            state_sha = self._write_state(state, "active")
            return {"status": state["status"], "state_path": str(self.state_path), "state_sha256": state_sha}
        except BaseException as original_exc:
            # No child has been started at this point. Restore only when identity is
            # provable. Keep every journal entry and never erase the external copy.
            try:
                if self.backend.is_junction(self.cache):
                    if self.backend.target(self.cache) != self.runtime_cache.resolve(strict=True):
                        raise CacheRedirectError("BEGIN_ROLLBACK_JUNCTION_IDENTITY_UNPROVEN")
                    self.backend.remove(self.cache)
                elif self.cache.exists() and moved_original:
                    raise CacheRedirectError("BEGIN_ROLLBACK_CACHE_PATH_OCCUPIED")
                if moved_original:
                    self._assert_original_unchanged()
                    if self.cache.exists():
                        raise CacheRedirectError("BEGIN_ROLLBACK_DESTINATION_OCCUPIED")
                    os.replace(self.backup, self.cache)
                state["status"] = "ABORTED_RESTORED_BEFORE_CHILD_START"
                state["journal"].append("PRELAUNCH_ROLLBACK_COMPLETED")
                state["failure"] = f"{type(original_exc).__name__}:{original_exc}"
                self._write_state(state, "aborted")
            except BaseException as rollback_exc:
                state["status"] = "POISONED_PRELAUNCH_RECOVERY_REQUIRED"
                state["journal"].append("PRELAUNCH_ROLLBACK_FAILED")
                state["failure"] = f"{type(original_exc).__name__}:{original_exc}"
                state["rollback_failure"] = f"{type(rollback_exc).__name__}:{rollback_exc}"
                try:
                    self._write_state(state, "poisoned")
                    self.poison(state["rollback_failure"])
                except Exception:
                    pass
            raise

    def register_child(self, pid: int) -> None:
        if not self._active or isinstance(pid, bool) or not isinstance(pid, int) or pid <= 0:
            raise CacheRedirectError("CACHE_REDIRECT_CHILD_PID_INVALID_OR_NO_ACTIVE_TRANSACTION")
        self._child_pid = pid
        self._process_stopped = False
        state = json.loads(self.state_path.read_text(encoding="utf-8"))
        state["pid"] = pid
        state["process_stopped"] = False
        state["journal"].append("CHILD_PID_REGISTERED")
        self._write_state(state, f"pid-{pid}")

    def mark_child_stopped(self) -> None:
        if not self._active:
            raise CacheRedirectError("CACHE_REDIRECT_STOP_MARK_REQUIRES_ACTIVE_TRANSACTION")
        state = json.loads(self.state_path.read_text(encoding="utf-8"))
        state["process_stopped"] = True
        state["stopped_utc_epoch"] = time.time()
        state["journal"].append("CHILD_TERMINATION_CONFIRMED")
        self._write_state(state, f"stopped-{len(state['journal'])}")
        self._process_stopped = True

    def poison(self, reason: str) -> dict[str, Any]:
        value = {
            "schema": POISON_SCHEMA,
            "status": "POISONED_MANUAL_RECOVERY_REQUIRED",
            "reason": str(reason),
            "project_root": str(self.root),
            "cache_path": str(self.cache),
            "backup_path": str(self.backup),
            "runtime_cache_path": str(self.runtime_cache),
            "plan_sha256": self.plan["plan_sha256"],
            "pid": self._child_pid,
            "process_stopped": self._process_stopped,
            "automatic_restore_performed": False,
            "release_authority": "NONE",
        }
        path = self.external / "POISONED.json"
        digest = _write_json_exclusive(path, value)
        return {"status": value["status"], "path": str(path), "sha256": digest}

    def restore(self) -> dict[str, Any]:
        if not self._active or not self._process_stopped:
            raise CacheRedirectError("CACHE_REDIRECT_RESTORE_REQUIRES_CONFIRMED_CHILD_STOP")
        # Verify the original cache backup and source import metadata before
        # removing the active junction. On mismatch, leave the redirect intact
        # and poison it for manual recovery rather than strand the project root.
        self._assert_original_unchanged()
        import_before_restore = _parse_import_destinations(self.root, self.cache.name)
        if import_before_restore["sidecar_manifest_sha256"] != self.plan["import_metadata"]["sidecar_manifest_sha256"]:
            self.poison("PROJECT_IMPORT_SIDECARS_CHANGED_DURING_GODOT_RUNTIME")
            raise CacheRedirectError("PROJECT_IMPORT_SIDECARS_CHANGED_DURING_GODOT_RUNTIME")
        uid_before_restore = _parse_resource_uid_sidecars(self.root, self.cache.name)
        if uid_before_restore["sidecar_manifest_sha256"] != self.plan["resource_uid_metadata"]["sidecar_manifest_sha256"]:
            self.poison("PROJECT_UID_SIDECARS_CHANGED_DURING_GODOT_RUNTIME")
            raise CacheRedirectError("PROJECT_UID_SIDECARS_CHANGED_DURING_GODOT_RUNTIME")
        if not self.backend.is_junction(self.cache) or self.backend.target(self.cache) != self.runtime_cache.resolve(strict=True):
            raise CacheRedirectError("CACHE_REDIRECT_JUNCTION_IDENTITY_CHANGED")
        state = json.loads(self.state_path.read_text(encoding="utf-8"))
        state["status"] = "RESTORE_IN_PROGRESS"
        state["journal"].append("RESTORE_INTENT_RECORDED")
        self._write_state(state, "restore-intent")
        self.backend.remove(self.cache)
        if self.cache.exists():
            self.poison("CACHE_REDIRECT_LINK_PATH_STILL_EXISTS_AFTER_REMOVE")
            raise CacheRedirectError("CACHE_REDIRECT_LINK_PATH_STILL_EXISTS_AFTER_REMOVE")
        os.replace(self.backup, self.cache)
        restored = _tree_identity(self.cache)
        if restored["sha256"] != self.plan["project_cache_entry_manifest_sha256"]:
            self.poison("RESTORED_PROJECT_CACHE_NOT_BYTE_IDENTICAL")
            raise CacheRedirectError("RESTORED_PROJECT_CACHE_NOT_BYTE_IDENTICAL")
        import_after = _parse_import_destinations(self.root, self.cache.name)
        if import_after["sidecar_manifest_sha256"] != self.plan["import_metadata"]["sidecar_manifest_sha256"]:
            self.poison("PROJECT_IMPORT_SIDECARS_CHANGED_DURING_GODOT_RUNTIME")
            raise CacheRedirectError("PROJECT_IMPORT_SIDECARS_CHANGED_DURING_GODOT_RUNTIME")
        uid_after = _parse_resource_uid_sidecars(self.root, self.cache.name)
        if uid_after["sidecar_manifest_sha256"] != self.plan["resource_uid_metadata"]["sidecar_manifest_sha256"]:
            self.poison("PROJECT_UID_SIDECARS_CHANGED_DURING_GODOT_RUNTIME")
            raise CacheRedirectError("PROJECT_UID_SIDECARS_CHANGED_DURING_GODOT_RUNTIME")
        receipt = {
            "schema": RESTORE_SCHEMA,
            "status": "RESTORED_BYTE_IDENTICAL",
            "project_cache_relative_path": self.cache.relative_to(self.root).as_posix(),
            "baseline_cache_sha256": self.plan["project_cache_entry_manifest_sha256"],
            "restored_cache_sha256": restored["sha256"],
            "import_sidecar_manifest_sha256_before": self.plan["import_metadata"]["sidecar_manifest_sha256"],
            "import_sidecar_manifest_sha256_after": import_after["sidecar_manifest_sha256"],
            "resource_uid_sidecar_manifest_sha256_before": self.plan["resource_uid_metadata"]["sidecar_manifest_sha256"],
            "resource_uid_sidecar_manifest_sha256_after": uid_after["sidecar_manifest_sha256"],
            "resource_uid_sidecar_count": uid_after["sidecar_count"],
            "project_reparse_point_removed": True,
            "project_cache_original_moved_back_unmodified": True,
            "runtime_cache_retained_external_for_evidence": True,
            "project_source_files_modified": False,
            "project_cache_temporary_path_mutation_occurred": True,
            "release_authority": "NONE",
        }
        receipt_path = self.external / "RESTORE_RECEIPT.json"
        receipt_sha = _write_json_exclusive(receipt_path, receipt)
        state["status"] = "RESTORED_BYTE_IDENTICAL"
        state["journal"].append("RESTORE_COMPLETED_AND_VERIFIED")
        state["restore_receipt_sha256"] = receipt_sha
        self._write_state(state, "restored")
        self._active = False
        return {"receipt": receipt, "receipt_path": str(receipt_path), "receipt_sha256": receipt_sha}


def _pid_is_alive(pid: int) -> bool:
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
        kernel32.OpenProcess.restype = wintypes.HANDLE
        kernel32.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
        kernel32.GetExitCodeProcess.restype = wintypes.BOOL
        kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
        kernel32.CloseHandle.restype = wintypes.BOOL
        PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
        STILL_ACTIVE = 259
        ERROR_INVALID_PARAMETER = 87
        handle = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, int(pid))
        if not handle:
            error = ctypes.get_last_error()
            if error == ERROR_INVALID_PARAMETER:
                return False
            raise CacheRedirectError(f"RECOVERY_PID_STATE_UNQUERYABLE:{error}")
        try:
            code = wintypes.DWORD(0)
            if not kernel32.GetExitCodeProcess(handle, ctypes.byref(code)):
                raise CacheRedirectError(f"RECOVERY_PID_EXIT_CODE_UNQUERYABLE:{ctypes.get_last_error()}")
            return code.value == STILL_ACTIVE
        finally:
            kernel32.CloseHandle(handle)
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except PermissionError as exc:
        raise CacheRedirectError("RECOVERY_BLOCKED_PID_STILL_PRESENT_OR_UNQUERYABLE") from exc
    except OSError as exc:
        if getattr(exc, "errno", None) == 3:
            return False
        raise CacheRedirectError(f"RECOVERY_PID_STATE_UNQUERYABLE:{exc}") from exc
    return True


def recover_poisoned_redirect(
    external_transaction_root: Path | str,
    *,
    backend: JunctionBackend | None = None,
    operator_confirmed_no_live_godot: bool = False,
) -> dict[str, Any]:
    """Explicit manual recovery. Never restores while a recorded Godot PID may still be alive."""
    external = Path(external_transaction_root).resolve(strict=True)
    poison_path = external / "POISONED.json"
    state_path = external / "transaction_state.json"
    if not state_path.is_file() or state_path.is_symlink():
        raise CacheRedirectError("CACHE_REDIRECT_TRANSACTION_STATE_MISSING_OR_UNSAFE")
    state = json.loads(state_path.read_text(encoding="utf-8"))
    if state.get("schema") != TX_SCHEMA:
        raise CacheRedirectError("CACHE_REDIRECT_TRANSACTION_STATE_SCHEMA_INVALID")
    poisoned = poison_path.is_file()
    if poisoned:
        if poison_path.is_symlink():
            raise CacheRedirectError("POISONED_REDIRECT_RECORD_UNSAFE")
        poison = json.loads(poison_path.read_text(encoding="utf-8"))
        if poison.get("schema") != POISON_SCHEMA or poison.get("status") != "POISONED_MANUAL_RECOVERY_REQUIRED":
            raise CacheRedirectError("POISONED_REDIRECT_RECORD_INVALID")
    else:
        # An abrupt supervisor exit may leave an ACTIVE transaction journal and
        # junction without time to write POISONED.json. Treat only the explicit
        # cache-moved/runtime-ready/active/poisoned states as recoverable, and
        # require a separate operator confirmation that no Godot/editor process
        # still has this project open.
        recoverable = {
            "ORIGINAL_CACHE_MOVED_EXTERNAL_BACKUP",
            "EXTERNAL_RUNTIME_CACHE_READY",
            "ACTIVE_RUNTIME_CACHE_REDIRECT",
            "POISONED_PRELAUNCH_RECOVERY_REQUIRED",
        }
        if state.get("status") not in recoverable:
            raise CacheRedirectError("ABANDONED_CACHE_TRANSACTION_STATE_NOT_RECOVERABLE")
        if operator_confirmed_no_live_godot is not True:
            raise CacheRedirectError("RECOVERY_REQUIRES_OPERATOR_CONFIRMATION_NO_LIVE_GODOT")
    pid = state.get("pid")
    stopped = state.get("process_stopped") is True
    if pid is not None and not stopped:
        if _pid_is_alive(int(pid)):
            raise CacheRedirectError("RECOVERY_BLOCKED_GODOT_PID_STILL_ALIVE")
        if operator_confirmed_no_live_godot is not True:
            raise CacheRedirectError("RECOVERY_REQUIRES_OPERATOR_CONFIRMATION_NO_LIVE_GODOT")
    elif not stopped and operator_confirmed_no_live_godot is not True:
        raise CacheRedirectError("RECOVERY_REQUIRES_OPERATOR_CONFIRMATION_NO_LIVE_GODOT")
    root = Path(str(state["project_root"])).resolve(strict=True)
    cache = Path(str(state["cache_path"]))
    backup = Path(str(state["backup_path"]))
    runtime = Path(str(state["runtime_cache_path"]))
    if cache.parent.resolve(strict=True) != root or cache.name not in {".godot", "godot"}:
        raise CacheRedirectError("RECOVERY_CACHE_PATH_NOT_CANONICAL_FOR_PROJECT")
    if backup != external / "original_cache_backup" or runtime != external / "runtime_cache_external":
        raise CacheRedirectError("RECOVERY_EXTERNAL_PATH_IDENTITY_MISMATCH")
    junctions = backend or WindowsJunctionBackend()
    if junctions.is_junction(cache):
        target = junctions.target(cache)
        if target != runtime.resolve(strict=True):
            raise CacheRedirectError("RECOVERY_JUNCTION_TARGET_MISMATCH")
        junctions.remove(cache)
    if cache.exists():
        raise CacheRedirectError("RECOVERY_CACHE_PATH_OCCUPIED_AFTER_JUNCTION_REMOVE")
    if not backup.is_dir() or _is_reparse(backup):
        raise CacheRedirectError("RECOVERY_ORIGINAL_CACHE_BACKUP_MISSING_OR_UNSAFE")
    sidecar_now = _parse_import_destinations(root, cache.name)
    if sidecar_now["sidecar_manifest_sha256"] != state.get("import_sidecar_manifest_sha256"):
        raise CacheRedirectError("RECOVERY_IMPORT_SIDECARS_CHANGED")
    uid_now = _parse_resource_uid_sidecars(root, cache.name)
    if uid_now["sidecar_manifest_sha256"] != state.get("resource_uid_sidecar_manifest_sha256"):
        raise CacheRedirectError("RECOVERY_RESOURCE_UID_SIDECARS_CHANGED")
    backup_identity = _tree_identity(backup)
    if backup_identity["sha256"] != state.get("baseline_cache_sha256"):
        raise CacheRedirectError("RECOVERY_ORIGINAL_CACHE_BACKUP_HASH_MISMATCH")
    os.replace(backup, cache)
    restored = _tree_identity(cache)
    if restored["sha256"] != state.get("baseline_cache_sha256"):
        raise CacheRedirectError("RECOVERY_RESTORED_CACHE_HASH_MISMATCH")
    receipt = {
        "schema": RESTORE_SCHEMA,
        "status": "RESTORED_BYTE_IDENTICAL_BY_MANUAL_RECOVERY" if poisoned else "RESTORED_BYTE_IDENTICAL_BY_ABANDONED_TRANSACTION_RECOVERY",
        "project_root": str(root),
        "project_cache_relative_path": cache.relative_to(root).as_posix(),
        "baseline_cache_sha256": state.get("baseline_cache_sha256"),
        "restored_cache_sha256": restored["sha256"],
        "junction_removed": True,
        "manual_recovery": True,
        "operator_confirmed_no_live_godot": operator_confirmed_no_live_godot,
        "release_authority": "NONE",
    }
    receipt_path = external / "MANUAL_RECOVERY_RECEIPT.json"
    receipt_sha = _write_json_exclusive(receipt_path, receipt)
    return {"receipt": receipt, "receipt_path": str(receipt_path), "receipt_sha256": receipt_sha}


class FakeJunctionBackend:
    """Test-only logical junction. Uses an empty directory marker, never OS symlinks.

    Tests that need to verify the target's contents access ``target()`` directly.
    This deliberately avoids requiring Windows SeCreateSymbolicLinkPrivilege.
    Production uses WindowsJunctionBackend and a native NTFS mount-point reparse point.
    """
    def __init__(self) -> None:
        self.links: dict[str, str] = {}

    def create(self, link_path: Path, target_path: Path) -> None:
        if link_path.exists() or link_path.is_symlink():
            raise CacheRedirectError("FAKE_LINK_PATH_EXISTS")
        target = target_path.resolve(strict=True)
        if not target.is_dir() or _is_reparse(target):
            raise CacheRedirectError("FAKE_LINK_TARGET_INVALID")
        # A detached mirror is sufficient for unit tests that inspect the
        # project cache path; it is not represented as a real reparse point.
        shutil.copytree(target, link_path, copy_function=shutil.copy2)
        self.links[str(link_path)] = str(target)

    def remove(self, link_path: Path) -> None:
        if str(link_path) not in self.links:
            raise CacheRedirectError("FAKE_LINK_NOT_FOUND")
        if not link_path.is_dir() or _is_reparse(link_path):
            raise CacheRedirectError("FAKE_LINK_MARKER_CHANGED")
        shutil.rmtree(link_path)
        self.links.pop(str(link_path))

    def is_junction(self, link_path: Path) -> bool:
        return str(link_path) in self.links and link_path.is_dir() and not _is_reparse(link_path)

    def target(self, link_path: Path) -> Path | None:
        value = self.links.get(str(link_path))
        return Path(value) if value is not None else None
