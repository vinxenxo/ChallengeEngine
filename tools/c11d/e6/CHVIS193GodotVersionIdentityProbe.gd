extends SceneTree

func _initialize() -> void:
    var info: Dictionary = Engine.get_version_info()
    var actual_major: Variant = info.get("major", null)
    var actual_minor: Variant = info.get("minor", null)
    var actual_patch: Variant = info.get("patch", null)
    var actual_status: Variant = info.get("status", null)
    var actual_build: Variant = info.get("build", null)
    var actual_hash: String = str(info.get("hash", "")).to_lower()
    var executable_sha: String = FileAccess.get_sha256(OS.get_executable_path())
    var fields_ok: bool = typeof(actual_major) == TYPE_INT and typeof(actual_minor) == TYPE_INT and typeof(actual_patch) == TYPE_INT and typeof(actual_status) == TYPE_STRING and typeof(actual_build) == TYPE_STRING
    var identity_ok: bool = fields_ok and int(actual_major) == 4 and int(actual_minor) == 7 and int(actual_patch) == 1 and str(actual_status) == "stable" and str(actual_build) == "official" and actual_hash.begins_with("a13da4feb") and executable_sha == "8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d"
    var report: Dictionary = {
        "major": actual_major, "minor": actual_minor, "patch": actual_patch,
        "status": actual_status, "build": actual_build,
        "string_diagnostic_only": str(info.get("string", "")),
        "git_hash": actual_hash, "executable_sha256": executable_sha,
        "identity_ok": identity_ok
    }
    if identity_ok:
        print("CHVIS193_ENGINE_VERSION_PROBE=PASS; " + JSON.stringify(report))
        quit(0)
    else:
        push_error("CHVIS193_ENGINE_VERSION_PROBE=FAIL; " + JSON.stringify(report))
        quit(2)
