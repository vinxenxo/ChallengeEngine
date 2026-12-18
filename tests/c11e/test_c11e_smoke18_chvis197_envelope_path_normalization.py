from pathlib import Path
import re

CONTROLLER = Path(__file__).parents[2] / "tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS197.gd"
RUNNER = Path(__file__).parents[2] / "tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis197_v1.py"

def canonical_resource_path(value: str) -> str:
    value = value.replace("\\\\", "/").strip()
    if not value:
        return ""
    if not value.startswith(("res://", "user://")):
        value = "res://" + value.lstrip("/")
    parts = []
    for part in value.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if not parts:
                raise ValueError("resource path escapes root")
            parts.pop()
        else:
            parts.append(part)
    scheme = "res://" if value.startswith("res://") else "user://"
    return scheme + "/".join(parts)

def test_descriptor_relative_and_cli_resource_paths_resolve_identically():
    relative = "artifacts/tests/c11e/e6_challenge_editorial_binding_prepare_only/E6/envelopes/CHALLENGE_001_A.json"
    cli = "res://" + relative
    assert canonical_resource_path(relative) == canonical_resource_path(cli)

def test_backslashes_normalize_without_changing_resource_identity():
    relative = r"artifacts\\tests\\c11e\\e6_challenge_editorial_binding_prepare_only\\E6\\envelopes\\CHALLENGE_001_A.json"
    cli = "res://artifacts/tests/c11e/e6_challenge_editorial_binding_prepare_only/E6/envelopes/CHALLENGE_001_A.json"
    assert canonical_resource_path(relative) == canonical_resource_path(cli)

def test_parent_traversal_is_rejected():
    try:
        canonical_resource_path("../../outside.json")
    except ValueError:
        return
    raise AssertionError("path traversal accepted")

def test_controller_uses_same_res_prefix_normalization_as_authorization_guard():
    source = CONTROLLER.read_text(encoding="utf-8")
    assert 'ProjectSettings.globalize_path("res://" + descriptor_envelope_path).simplify_path()' in source
    assert 'ProjectSettings.globalize_path(descriptor_envelope_path).simplify_path()' not in source

def test_runner_checks_envelope_argv_against_all_descriptors():
    source = RUNNER.read_text(encoding="utf-8")
    assert 'CHVIS197_D_ENVELOPE_ARG_DESCRIPTOR_MISMATCH' in source
    assert 'expected_envelope_arg = "--c11e-editorial-envelope=res://"' in source
