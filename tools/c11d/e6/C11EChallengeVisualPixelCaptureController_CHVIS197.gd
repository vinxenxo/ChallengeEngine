extends "res://GeneradorMaestro.gd"

## CHVIS197 D-owned successor controller with split Godot version identity validation (add-only compatibility successor).
## This script is attached only to an inherited Main scene; GeneradorMaestro.gd
## remains pinned and unchanged. Dynamic dispatch replaces exactly three D edge
## hooks: editorial consumer creation, post-native-bind consumption, audio export.
## It must only run with a separate one-shot TEST_ONLY authorization receipt.

const PixelConsumerScript = preload("res://tools/c11d/e6/C11EChallengeVisualPixelSeamConsumer.gd")
const RuntimePolicyPath := "res://definitions/c11e/test_only/c11e_visual_pixel_capture_route_v1/C11E_E6_CHALLENGE_VISUAL_PIXEL_CAPTURE_POLICY_PROPOSAL_V1.json"
const RuntimePolicySha := "d68a4aecf36eb1f4c353d4c825287d0ca23578d24833e35bc966a59faaaeceae"
const RuntimeOutputRootRel := "artifacts/tests/c11e/chvis197_runtime"
const AllowedVariants := ["A", "B_REPEAT", "C_CHANGED_MUSIC_SEED"]
const ExpectedSelectors := ["CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007"]

var _runtime_authorized: bool = false
var _authorization: Dictionary = {}
var _invocation: Dictionary = {}
var _consumer: RefCounted = null
var _output_dir: String = ""
var _sample_frames: Dictionary = {}
var _sample_assertions: Dictionary = {}
var _sample_completed: Dictionary = {}
var _sample_records: Array[Dictionary] = []
var _pending_sample: bool = false
var _hold_process_for_post_capture: bool = false
var _pending_frame: int = -1
var _pending_native_model: Dictionary = {}
var _pending_native_image_sha: String = ""
var _pending_native_png_sha: String = ""
var _pending_native_body_sha: String = ""
var _pending_native_format: int = -1
var _pending_native_bytes: int = 0
var _failed: bool = false
var _failure_message: String = ""
var _audio_bypass_seen: bool = false
var _editorial_apply_seen: int = 0

func _ready() -> void:
    var args: PackedStringArray = OS.get_cmdline_user_args()
    for arg: String in args:
        if arg == "--validate-only" or arg.begins_with("--validate-only="):
            _fail_before_runtime("VALIDATE_ONLY_IS_NOT_A_PIXEL_CAPTURE_ROUTE")
            return
        if arg == "--audio-output" or arg.begins_with("--audio-output="):
            _fail_before_runtime("AUDIO_OUTPUT_ARGUMENT_FORBIDDEN")
            return
    if DisplayServer.get_name() == "headless":
        _fail_before_runtime("HEADLESS_RENDERING_FORBIDDEN_FOR_PIXEL_CAPTURE")
        return
    if not _load_and_validate_authorization():
        return
    super._ready()

func _load_and_validate_authorization() -> bool:
    var descriptor_path := get_cli_arg_value("--c11e-pixel-seam-descriptor")
    var authorization_path := get_cli_arg_value("--c11e-pixel-seam-authorization")
    var plan_path := get_cli_arg_value("--c11e-pixel-seam-plan")
    var output_path := get_cli_arg_value("--c11e-pixel-seam-output")
    var config_path := get_cli_arg_value("--config")
    var envelope_path := get_cli_arg_value("--c11e-editorial-envelope")
    if descriptor_path.is_empty() or authorization_path.is_empty() or plan_path.is_empty() or output_path.is_empty() or config_path.is_empty() or envelope_path.is_empty():
        _fail_before_runtime("DESCRIPTOR_AUTHORIZATION_PLAN_CONFIG_ENVELOPE_OR_OUTPUT_ARGUMENT_MISSING")
        return false

    var descriptor_value: Variant = _read_json(descriptor_path)
    var authorization_value: Variant = _read_json(authorization_path)
    var plan_value: Variant = _read_json(plan_path)
    if not (descriptor_value is Dictionary) or not (authorization_value is Dictionary) or not (plan_value is Dictionary):
        _fail_before_runtime("PLAN_DESCRIPTOR_OR_AUTHORIZATION_JSON_INVALID")
        return false
    _invocation = descriptor_value
    _authorization = authorization_value
    var plan: Dictionary = plan_value

    if str(_invocation.get("schema", "")) != "C11E-CHVIS190-INVOCATION-V1" or str(_invocation.get("status", "")) != "PREPARED_NOT_EXECUTED":
        _fail_before_runtime("INVOCATION_DESCRIPTOR_IDENTITY_INVALID")
        return false
    if str(_authorization.get("schema", "")) != "C11E-CHVIS190-RUNTIME-AUTHORIZATION-REQUEST-V1" or str(_authorization.get("status", "")) != "APPROVED_ONE_SHOT_TEST_ONLY" or _authorization.get("runtime_authorized") != true:
        _fail_before_runtime("SEPARATE_ONE_SHOT_RUNTIME_AUTHORIZATION_MISSING")
        return false
    if str(plan.get("schema", "")) != "C11E-CHVIS190-PREPARE-ONLY-PLAN-V1" or str(plan.get("status", "")) != "PASS_D_OWNED_PIXEL_CAPTURE_ROUTE_PREPARE_ONLY_RUNTIME_HELD":
        _fail_before_runtime("PREPARE_PLAN_IDENTITY_INVALID")
        return false
    var invocation_ordinal := int(_invocation.get("ordinal", 0))
    var selector := str(_invocation.get("selector", ""))
    var variant := str(_invocation.get("variant", ""))
    var run_id := str(_invocation.get("run_id", ""))
    if run_id.is_empty() or run_id != str(plan.get("run_id", "")) or run_id != str(_authorization.get("run_id", "")):
        _fail_before_runtime("PLAN_DESCRIPTOR_AUTHORIZATION_RUN_ID_MISMATCH")
        return false
    if _authorization.get("audio") != 0 or _authorization.get("d3") != 0 or _authorization.get("media") != 0 or _authorization.get("dispatch") != 0 or str(_authorization.get("release_authority", "")) != "NONE":
        _fail_before_runtime("RUNTIME_AUTHORIZATION_EXCEEDS_VISUAL_ONLY_SCOPE")
        return false
    if int(_authorization.get("max_concurrency", 0)) != 1 or int(_authorization.get("process_count", 0)) != 18:
        _fail_before_runtime("RUNTIME_AUTHORIZATION_CARDINALITY_INVALID")
        return false
    if int(_authorization.get("timeout_seconds", 0)) != 180 or _authorization.get("timeout_operator_approved") != true:
        _fail_before_runtime("RUNTIME_TIMEOUT_NOT_EXPLICITLY_APPROVED")
        return false
    if invocation_ordinal < 1 or invocation_ordinal > 18 or int(_authorization.get("invocation_ordinal", 0)) != invocation_ordinal:
        _fail_before_runtime("AUTHORIZATION_INVOCATION_ORDINAL_MISMATCH")
        return false
    if not ExpectedSelectors.has(selector) or not AllowedVariants.has(variant):
        _fail_before_runtime("INVOCATION_SELECTOR_OR_VARIANT_INVALID")
        return false

    var root_path := ProjectSettings.globalize_path("res://").simplify_path()
    var expected_run_dir := ProjectSettings.globalize_path("res://" + str(plan.get("run_directory", ""))).simplify_path()
    var actual_plan_path := ProjectSettings.globalize_path(plan_path).simplify_path()
    var actual_descriptor_path := ProjectSettings.globalize_path(descriptor_path).simplify_path()
    var expected_plan_path := expected_run_dir.path_join("PLAN_V1.json")
    var expected_descriptor_name := "INVOCATION_%03d.json" % invocation_ordinal
    var expected_descriptor_path := expected_run_dir.path_join(expected_descriptor_name)
    var expected_authorization_name := "AUTHORIZATION_REQUEST_%03d.json" % invocation_ordinal
    var actual_authorization_path := ProjectSettings.globalize_path(authorization_path).simplify_path()
    var expected_authorization_path := expected_run_dir.path_join(expected_authorization_name)
    if actual_plan_path.to_lower() != expected_plan_path.to_lower() or actual_descriptor_path.to_lower() != expected_descriptor_path.to_lower() or actual_authorization_path.to_lower() != expected_authorization_path.to_lower():
        _fail_before_runtime("PLAN_DESCRIPTOR_OR_AUTHORIZATION_PATH_OUTSIDE_EXACT_RUN_DIRECTORY")
        return false
    if not _verify_sha_sidecar(actual_plan_path) or not _verify_sha_sidecar(actual_descriptor_path) or not _verify_sha_sidecar(actual_authorization_path):
        _fail_before_runtime("PLAN_DESCRIPTOR_OR_AUTHORIZATION_SIDECAR_INVALID")
        return false
    var plan_sha := FileAccess.get_sha256(actual_plan_path)
    var descriptor_sha := FileAccess.get_sha256(actual_descriptor_path)
    var authorization_sha := FileAccess.get_sha256(actual_authorization_path)
    var plan_binding_sha := str(plan.get("plan_binding_sha256", ""))
    if plan_sha.is_empty() or plan_sha != str(_authorization.get("plan_sha256", "")):
        _fail_before_runtime("FINAL_PLAN_FILE_SHA256_AUTHORIZATION_MISMATCH")
        return false
    if descriptor_sha.is_empty() or descriptor_sha != str(_authorization.get("invocation_sha256", "")):
        _fail_before_runtime("INVOCATION_DESCRIPTOR_SHA256_AUTHORIZATION_MISMATCH")
        return false
    if str(_invocation.get("plan_binding_sha256", "")) != plan_binding_sha or str(_authorization.get("plan_binding_sha256", "")) != plan_binding_sha:
        _fail_before_runtime("PLAN_BINDING_SHA256_AUTHORIZATION_MISMATCH")
        return false
    if str(_authorization.get("plan_path", "")) != "PLAN_V1.json" or str(_authorization.get("invocation_descriptor_path", "")) != expected_descriptor_name:
        _fail_before_runtime("AUTHORIZATION_PLAN_OR_DESCRIPTOR_REFERENCE_INVALID")
        return false

    var descriptor_rows: Variant = plan.get("invocation_descriptors", null)
    if not (descriptor_rows is Array) or descriptor_rows.size() != 18:
        _fail_before_runtime("PLAN_INVOCATION_DESCRIPTOR_MANIFEST_INVALID")
        return false
    var matching_rows := 0
    for row_value: Variant in descriptor_rows:
        if not (row_value is Dictionary):
            continue
        var row: Dictionary = row_value
        if int(row.get("ordinal", 0)) == invocation_ordinal:
            matching_rows += 1
            # CHVIS197 plan rows bind path/selector/variant plus runtime_run_id;
            # the immutable plan intentionally omits a duplicated status field.
            # The referenced invocation descriptor above is independently required
            # to carry status=PREPARED_NOT_EXECUTED.
            var row_status: String = str(row.get("status", "PREPARED_NOT_EXECUTED"))
            if str(row.get("path", "")) != expected_descriptor_name or str(row.get("selector", "")) != selector or str(row.get("variant", "")) != variant or row_status != "PREPARED_NOT_EXECUTED" or str(row.get("runtime_run_id", run_id)) != run_id:
                _fail_before_runtime("PLAN_DESCRIPTOR_ROW_BINDING_MISMATCH")
                return false
    if matching_rows != 1:
        _fail_before_runtime("PLAN_DESCRIPTOR_ROW_NOT_UNIQUE")
        return false

    var current_executable := OS.get_executable_path().replace("\\", "/").to_lower()
    var authorized_executable := str(_authorization.get("godot_executable_path", "")).replace("\\", "/").to_lower()
    if current_executable != authorized_executable:
        _fail_before_runtime("GODOT_EXECUTABLE_PATH_AUTHORIZATION_MISMATCH")
        return false
    var authorized_executable_sha := str(_authorization.get("godot_executable_sha256", ""))
    if authorized_executable_sha.length() != 64 or FileAccess.get_sha256(OS.get_executable_path()) != authorized_executable_sha:
        _fail_before_runtime("GODOT_EXECUTABLE_SHA256_AUTHORIZATION_MISMATCH")
        return false
    # Validate Godot's typed Engine.get_version_info() fields; never compare the
    # diagnostic `string` to the product banner. For the pinned 4.7.1 Mono
    # executable, Engine reports major/minor/patch/status/build separately.
    # The full executable SHA-256 above is the primary binary identity pin.
    var version_info: Dictionary = Engine.get_version_info()
    var expected_version_fields: Variant = _authorization.get("godot_version_fields", null)
    if not (expected_version_fields is Dictionary):
        _fail_before_runtime("GODOT_VERSION_COMPONENT_AUTHORIZATION_MISSING")
        return false
    for field_name in ["major", "minor", "patch", "status", "build"]:
        if not version_info.has(field_name) or not expected_version_fields.has(field_name):
            _fail_before_runtime("GODOT_VERSION_COMPONENT_FIELD_MISSING_" + field_name.to_upper())
            return false
    var actual_major: Variant = version_info.get("major", null)
    var actual_minor: Variant = version_info.get("minor", null)
    var actual_patch: Variant = version_info.get("patch", null)
    var actual_status: Variant = version_info.get("status", null)
    var actual_build: Variant = version_info.get("build", null)
    if typeof(actual_major) != TYPE_INT or typeof(actual_minor) != TYPE_INT or typeof(actual_patch) != TYPE_INT or typeof(actual_status) != TYPE_STRING or typeof(actual_build) != TYPE_STRING:
        _fail_before_runtime("GODOT_VERSION_COMPONENT_TYPES_INVALID")
        return false
    if int(expected_version_fields.get("major", -1)) != 4 or int(expected_version_fields.get("minor", -1)) != 7 or int(expected_version_fields.get("patch", -1)) != 1 or str(expected_version_fields.get("status", "")) != "stable" or str(expected_version_fields.get("build", "")) != "official":
        _fail_before_runtime("GODOT_VERSION_AUTHORIZATION_FIELDS_NOT_PINNED_4_7_1_STABLE_OFFICIAL")
        return false
    if int(actual_major) != int(expected_version_fields.get("major", -1)) or int(actual_minor) != int(expected_version_fields.get("minor", -1)) or int(actual_patch) != int(expected_version_fields.get("patch", -1)) or str(actual_status) != str(expected_version_fields.get("status", "")) or str(actual_build) != str(expected_version_fields.get("build", "")):
        _fail_before_runtime("GODOT_VERSION_COMPONENT_AUTHORIZATION_MISMATCH")
        return false
    # `string` is diagnostic only (e.g. 4.7.1-stable (official)); it is not
    # compared with the banner or used as an authorization input.
    var actual_version_string_diagnostic := str(version_info.get("string", ""))
    var actual_git_hash := str(version_info.get("hash", "")).to_lower()
    var authorized_git_hash_prefix := str(_authorization.get("godot_git_hash_prefix", "")).to_lower()
    if authorized_git_hash_prefix.length() < 9 or actual_git_hash.length() < authorized_git_hash_prefix.length() or not actual_git_hash.begins_with(authorized_git_hash_prefix):
        _fail_before_runtime("GODOT_GIT_HASH_PREFIX_AUTHORIZATION_MISMATCH")
        return false
    print("CHVIS197_GODOT_VERSION_IDENTITY=PASS; major=%d; minor=%d; patch=%d; status=%s; build=%s; string=%s; git_prefix=%s" % [int(actual_major), int(actual_minor), int(actual_patch), str(actual_status), str(actual_build), actual_version_string_diagnostic, authorized_git_hash_prefix])
    var project_root := root_path.trim_suffix("/").replace("\\", "/").to_lower()
    var authorized_root := str(_authorization.get("project_root", "")).trim_suffix("/").replace("\\", "/").to_lower()
    if project_root != authorized_root:
        _fail_before_runtime("PROJECT_ROOT_AUTHORIZATION_MISMATCH")
        return false

    var actual_args := OS.get_cmdline_user_args()
    var approved_args: Variant = _authorization.get("exact_argv", null)
    if not (approved_args is Array) or approved_args.size() != actual_args.size():
        _fail_before_runtime("EXACT_ARGV_AUTHORIZATION_CARDINALITY_INVALID")
        return false
    for index in range(actual_args.size()):
        if str(approved_args[index]) != actual_args[index]:
            _fail_before_runtime("EXACT_ARGV_AUTHORIZATION_MISMATCH_AT_%d" % index)
            return false

    var expected_token := "AUTHORIZE_CHVIS190_18_SEQUENTIAL_TEST_ONLY|%s|%s|%s|%s|%s|ORD=%d|AUDIO=0|MEDIA=0|RELEASE=NONE" % [
        plan_sha, plan_binding_sha, descriptor_sha, authorized_executable_sha, project_root, invocation_ordinal
    ]
    if str(_authorization.get("authorization_text", "")) != expected_token:
        _fail_before_runtime("RUNTIME_AUTHORIZATION_TEXT_MISMATCH")
        return false

    var config_expected := ProjectSettings.globalize_path("res://" + str(_invocation.get("canonical_config_path", ""))).simplify_path()
    var config_actual := ProjectSettings.globalize_path(config_path).simplify_path()
    var envelope_expected := ProjectSettings.globalize_path("res://" + str(_invocation.get("envelope_path", ""))).simplify_path()
    var envelope_actual := ProjectSettings.globalize_path(envelope_path).simplify_path()
    if config_actual.to_lower() != config_expected.to_lower() or envelope_actual.to_lower() != envelope_expected.to_lower():
        _fail_before_runtime("CONFIG_OR_ENVELOPE_ARG_DIFFERS_FROM_DESCRIPTOR")
        return false
    if FileAccess.get_sha256(config_actual) != str(_invocation.get("canonical_config_sha256", "")):
        _fail_before_runtime("CANONICAL_CONFIG_SHA256_DIFFERS_FROM_DESCRIPTOR")
        return false
    if FileAccess.get_sha256(envelope_actual) != str(_invocation.get("envelope_sha256", "")):
        _fail_before_runtime("D_ENVELOPE_SHA256_DIFFERS_FROM_DESCRIPTOR")
        return false
    if not _verify_sha_sidecar(envelope_actual):
        _fail_before_runtime("D_ENVELOPE_SIDECAR_INVALID")
        return false

    var expected_root := ProjectSettings.globalize_path("res://" + RuntimeOutputRootRel).simplify_path()
    var full_output := ProjectSettings.globalize_path(output_path).simplify_path()
    var expected_output := ProjectSettings.globalize_path("res://" + str(_invocation.get("output_relative_path", ""))).simplify_path()
    var auth_output := ProjectSettings.globalize_path("res://" + str(_authorization.get("output_relative_path", ""))).simplify_path()
    if not full_output.to_lower().begins_with((expected_root + "/").to_lower()) or full_output.to_lower() != expected_output.to_lower() or full_output.to_lower() != auth_output.to_lower():
        _fail_before_runtime("OUTPUT_PATH_OUTSIDE_CHVIS197_EXACT_ALLOWLIST")
        return false
    if str(_authorization.get("output_root", "")) != RuntimeOutputRootRel:
        _fail_before_runtime("CHVIS197_AUTHORIZATION_OUTPUT_ROOT_MISMATCH")
        return false
    if DirAccess.dir_exists_absolute(full_output) or FileAccess.file_exists(full_output):
        _fail_before_runtime("INVOCATION_OUTPUT_ALREADY_EXISTS_NO_REPEAT")
        return false

    var policy_bytes: PackedByteArray = FileAccess.get_file_as_bytes(RuntimePolicyPath)
    if policy_bytes.is_empty() or _sha256_bytes(policy_bytes) != RuntimePolicySha or str(_authorization.get("policy_sha256", "")) != RuntimePolicySha:
        _fail_before_runtime("CHVIS190_RUNTIME_POLICY_PIN_MISMATCH")
        return false
    var sample_value: Variant = _invocation.get("sample_frames", null)
    var assertions_value: Variant = _invocation.get("sample_assertions", null)
    if not (sample_value is Array) or sample_value.is_empty() or not (assertions_value is Array) or assertions_value.size() != sample_value.size():
        _fail_before_runtime("INVOCATION_SAMPLE_SET_OR_ASSERTIONS_MISSING")
        return false
    for index in range(sample_value.size()):
        var frame_value: Variant = sample_value[index]
        var assertion_value: Variant = assertions_value[index]
        var frame_type := typeof(frame_value)
        if frame_type != TYPE_INT and frame_type != TYPE_FLOAT:
            _fail_before_runtime("INVOCATION_SAMPLE_FRAME_NOT_NUMERIC")
            return false
        # Godot JSON maps every JSON number to TYPE_FLOAT, including 0, 209, etc.
        # Accept only finite-range, integral, non-negative source frame numbers.
        var frame_number := float(frame_value)
        if frame_number < 0.0 or frame_number > 2147483647.0 or frame_number != floor(frame_number):
            _fail_before_runtime("INVOCATION_SAMPLE_FRAME_NOT_NONNEGATIVE_INTEGER")
            return false
        var frame_index := int(frame_number)
        if _sample_frames.has(frame_index) or not (assertion_value is Dictionary):
            _fail_before_runtime("INVOCATION_SAMPLE_FRAME_INVALID_OR_DUPLICATE")
            return false
        var assertion: Dictionary = assertion_value
        var assertion_frame_value: Variant = assertion.get("source_frame", -1)
        var assertion_frame_type := typeof(assertion_frame_value)
        if assertion_frame_type != TYPE_INT and assertion_frame_type != TYPE_FLOAT:
            _fail_before_runtime("INVOCATION_SAMPLE_ASSERTION_FRAME_NOT_NUMERIC")
            return false
        var assertion_frame_number := float(assertion_frame_value)
        if assertion_frame_number < 0.0 or assertion_frame_number > 2147483647.0 or assertion_frame_number != floor(assertion_frame_number) or int(assertion_frame_number) != frame_index:
            _fail_before_runtime("INVOCATION_SAMPLE_ASSERTION_FRAME_LINK_INVALID")
            return false
        _sample_frames[frame_index] = true
        _sample_assertions[frame_index] = assertion
    if _sample_frames.size() != int(_invocation.get("sample_count", -1)):
        _fail_before_runtime("INVOCATION_SAMPLE_COUNT_MISMATCH")
        return false

    _output_dir = full_output
    var make_dir_error := DirAccess.make_dir_recursive_absolute(_output_dir)
    if make_dir_error != OK:
        _fail_before_runtime("INVOCATION_OUTPUT_DIRECTORY_CREATE_FAILED:%s" % str(make_dir_error))
        return false
    _runtime_authorized = true
    print("CHVIS190_RUNTIME_BINDING=PASS; RUN=" + run_id + "; ORDINAL=" + str(invocation_ordinal) + "; PLAN_SHA=" + plan_sha)
    return true

func _verify_sha_sidecar(path: String) -> bool:
    var sidecar_path := path + ".sha256"
    if not FileAccess.file_exists(path) or not FileAccess.file_exists(sidecar_path):
        return false
    var actual_sha := FileAccess.get_sha256(path)
    if actual_sha.is_empty():
        return false
    var sidecar := FileAccess.open(sidecar_path, FileAccess.READ)
    if sidecar == null:
        return false
    var line := sidecar.get_as_text().strip_edges()
    sidecar.close()
    return line == actual_sha + "  " + path.get_file()

func _process_audio_export_pipeline() -> bool:
    # Deliberate virtual override: never call the parent audio/export hook.
    if not _runtime_authorized or not get_cli_arg_value("--audio-output").is_empty():
        _fail_before_runtime("VISUAL_ONLY_AUDIO_BYPASS_PRECONDITION_FAILED")
        return false
    _audio_bypass_seen = true
    print("CHVIS190_AUDIO_EXPORT_HOOK=BYPASSED_D_OWNED; AUDIO=0; D3=0")
    return true

func _configure_c11e_live_editorial_consumer() -> bool:
    var envelope_path := get_cli_arg_value("--c11e-editorial-envelope")
    if envelope_path.is_empty():
        _fail_before_runtime("D_ENVELOPE_ARGUMENT_MISSING")
        return false
    var descriptor_envelope_path := str(_invocation.get("envelope_path", ""))
    if descriptor_envelope_path.is_empty() or ProjectSettings.globalize_path("res://" + descriptor_envelope_path).simplify_path() != ProjectSettings.globalize_path(envelope_path).simplify_path():
        _fail_before_runtime("D_ENVELOPE_PATH_DIFFERS_FROM_INVOCATION_DESCRIPTOR")
        return false
    print("CHVIS197_D_ENVELOPE_PATH_BINDING=PASS; NORMALIZATION=PROJECT_RELATIVE_TO_RES")
    var selector := str(_invocation.get("selector", ""))
    var config_selector := str(config_cache.get("challenge_id", config_cache.get("id", "")))
    if selector != config_selector:
        _fail_before_runtime("CANONICAL_CONFIG_SELECTOR_MISMATCH")
        return false
    var envelope_sha := FileAccess.get_sha256(envelope_path)
    if envelope_sha != str(_invocation.get("envelope_sha256", "")):
        _fail_before_runtime("D_ENVELOPE_SHA256_DIFFERS_FROM_INVOCATION_DESCRIPTOR")
        return false
    _consumer = PixelConsumerScript.new()
    var configured_value: Variant = _consumer.call(
        "configure_from_file",
        envelope_path,
        config_cache,
        timeline,
        presentation_ui,
        presentation_ui_root as UnifiedSocialFrame
    )
    if not (configured_value is Dictionary):
        _fail_before_runtime("D_OWNED_PIXEL_SEAM_CONSUMER_CONFIGURATION_RESULT_NOT_DICTIONARY")
        return false
    var configured: Dictionary = configured_value
    if not bool(configured.get("success", false)) or not bool(configured.get("enabled", false)):
        _fail_before_runtime("D_OWNED_PIXEL_SEAM_CONSUMER_CONFIGURATION_FAILED: " + str(configured.get("error", "unknown")))
        return false
    print("CHVIS190_D_OWNED_CONSUMER=CONFIGURED; SELECTOR=" + selector + "; VARIANT=" + str(_invocation.get("variant", "")))
    return true

func _apply_c11e_live_editorial_after_native_bind(native_render_model: Dictionary) -> bool:
    if _consumer == null:
        _fail_before_runtime("D_OWNED_PIXEL_SEAM_CONSUMER_NOT_CONFIGURED")
        return false
    var source_frame := timeline.get_current_frame()
    if _sample_frames.has(source_frame) and not _sample_completed.has(source_frame):
        if _pending_sample:
            _fail_before_runtime("OVERLAPPING_SAMPLE_CAPTURE_STATE")
            return false
        _pending_sample = true
        _pending_frame = source_frame
        _pending_native_model = native_render_model.duplicate(true)
        RenderingServer.frame_post_draw.connect(_on_native_capture_frame_post_draw, CONNECT_ONE_SHOT)
        return true
    var consumed_value: Variant = _consumer.call("apply_after_native_bind", native_render_model, source_frame)
    if not (consumed_value is Dictionary):
        _fail_before_runtime("D_CONSUMER_RESULT_NOT_DICTIONARY")
        return false
    var consumed: Dictionary = consumed_value
    if not bool(consumed.get("success", false)):
        _fail_before_runtime("D_CONSUMER_FAILED_OUTSIDE_SAMPLE_CAPTURE: " + str(consumed.get("error", "unknown")))
        return false
    _editorial_apply_seen += 1
    return true

func _process(delta: float) -> void:
    if _failed or _hold_process_for_post_capture:
        return
    if timeline != null and timeline.is_finished():
        _finalize_invocation()
        return
    super._process(delta)

func _on_native_capture_frame_post_draw() -> void:
    if _failed or not _pending_sample:
        _fail_and_quit("NATIVE_CAPTURE_SIGNAL_WITHOUT_PENDING_SAMPLE")
        return
    _hold_process_for_post_capture = true
    var native_image := _read_viewport_image()
    if native_image == null:
        _fail_and_quit("NATIVE_VIEWPORT_READBACK_FAILED")
        return
    if not _validate_viewport_image(native_image):
        return
    var native_region_sha := _hash_image_region(native_image, Rect2i(0, 144, 540, 672))
    var native_saved := _save_image(native_image, "NATIVE_PRE_D")
    if not bool(native_saved.get("success", false)):
        _fail_and_quit(str(native_saved.get("error", "NATIVE_CAPTURE_SAVE_FAILED")))
        return
    _pending_native_image_sha = str(native_saved.get("pixel_sha256", ""))
    _pending_native_png_sha = str(native_saved.get("file_sha256", ""))
    _pending_native_body_sha = native_region_sha
    _pending_native_format = native_image.get_format()
    _pending_native_bytes = native_image.get_data().size()
    var consumed_value: Variant = _consumer.call("apply_after_native_bind", _pending_native_model, _pending_frame)
    if not (consumed_value is Dictionary):
        _fail_and_quit("D_CONSUMER_RESULT_NOT_DICTIONARY_AFTER_NATIVE_CAPTURE")
        return
    var consumed: Dictionary = consumed_value
    if not bool(consumed.get("success", false)):
        _fail_and_quit("D_CONSUMER_FAILED_AFTER_NATIVE_CAPTURE: " + str(consumed.get("error", "unknown")))
        return
    var expected_assertion: Dictionary = _sample_assertions.get(_pending_frame, {})
    if expected_assertion.is_empty():
        _fail_and_quit("EDITORIAL_SAMPLE_ASSERTION_NOT_BOUND_FOR_FRAME")
        return
    if bool(consumed.get("header_active", false)) != bool(expected_assertion.get("header_active", false)) or bool(consumed.get("footer_active", false)) != bool(expected_assertion.get("footer_active", false)):
        _fail_and_quit("EDITORIAL_REGION_VISIBILITY_DIFFERS_FROM_E6_SAMPLE_ASSERTION")
        return
    if str(consumed.get("native_cta_owner", "")) != str(expected_assertion.get("native_cta_owner", "")):
        _fail_and_quit("NATIVE_CTA_OWNER_DIFFERS_FROM_E6_SAMPLE_ASSERTION")
        return
    if not _string_arrays_equal(consumed.get("visible_fields", []), expected_assertion.get("visible_fields", [])):
        _fail_and_quit("VISIBLE_FIELDS_DIFFERS_FROM_E6_SAMPLE_ASSERTION")
        return
    var blocked_fields_value: Variant = consumed.get("blocked_fields_drawn", null)
    if not (blocked_fields_value is Array) or consumed.get("language_drawn", true) != false:
        _fail_and_quit("BLOCKED_OR_METADATA_FIELD_DRAWN")
        return
    var blocked_fields: Array = blocked_fields_value
    if not blocked_fields.is_empty():
        _fail_and_quit("BLOCKED_OR_METADATA_FIELD_DRAWN")
        return
    _editorial_apply_seen += 1
    RenderingServer.frame_post_draw.connect(_on_composed_capture_frame_post_draw, CONNECT_ONE_SHOT)

func _on_composed_capture_frame_post_draw() -> void:
    if _failed or not _pending_sample:
        _fail_and_quit("COMPOSED_CAPTURE_SIGNAL_WITHOUT_PENDING_SAMPLE")
        return
    var composed_image := _read_viewport_image()
    if composed_image == null or not _validate_viewport_image(composed_image):
        return
    if composed_image.get_format() != _pending_native_format or composed_image.get_data().size() != _pending_native_bytes:
        _fail_and_quit("NATIVE_COMPOSED_IMAGE_FORMAT_OR_BYTE_LENGTH_MISMATCH")
        return
    var composed_body_sha := _hash_image_region(composed_image, Rect2i(0, 144, 540, 672))
    if composed_body_sha != _pending_native_body_sha:
        _fail_and_quit("BODY_PIXELS_CHANGED_BY_D_EDITORIAL_COMPOSITION")
        return
    if not _reserved_band_corner_pixels_are_opaque_black(composed_image):
        _fail_and_quit("RESERVED_HEADER_FOOTER_NOT_OPAQUE_BLACK_AT_EDGE_SAMPLES")
        return
    var composed_saved := _save_image(composed_image, "COMPOSED_POST_D")
    if not bool(composed_saved.get("success", false)):
        _fail_and_quit(str(composed_saved.get("error", "COMPOSED_CAPTURE_SAVE_FAILED")))
        return
    _sample_records.append({
        "source_frame": _pending_frame,
        "native_pixel_sha256": _pending_native_image_sha,
        "composed_pixel_sha256": str(composed_saved.get("pixel_sha256", "")),
        "native_png_sha256": str(_pending_native_png_sha),
        "composed_png_sha256": str(composed_saved.get("file_sha256", "")),
        "body_pre_sha256": _pending_native_body_sha,
        "body_post_sha256": composed_body_sha,
        "editorial_assertion": _sample_assertions.get(_pending_frame, {}),
        "viewport_width": composed_image.get_width(),
        "viewport_height": composed_image.get_height(),
        "image_format": composed_image.get_format(),
        "image_byte_length": composed_image.get_data().size(),
        "row_stride_bytes": int(composed_image.get_data().size() / composed_image.get_height())
    })
    _sample_completed[_pending_frame] = true
    print("CHVIS190_CAPTURE_PAIR=PASS; FRAME=" + str(_pending_frame) + "; BODY_IDENTICAL=TRUE")
    _pending_sample = false
    _pending_frame = -1
    _pending_native_model.clear()
    _pending_native_image_sha = ""
    _pending_native_png_sha = ""
    _pending_native_body_sha = ""
    _hold_process_for_post_capture = false

func _string_arrays_equal(left_value: Variant, right_value: Variant) -> bool:
    if not (left_value is Array) or not (right_value is Array):
        return false
    var left: Array = left_value
    var right: Array = right_value
    if left.size() != right.size():
        return false
    for index in range(left.size()):
        if str(left[index]) != str(right[index]):
            return false
    return true

func _read_viewport_image() -> Image:
    var viewport := get_viewport()
    if viewport == null or viewport.get_texture() == null:
        return null
    return viewport.get_texture().get_image()

func _validate_viewport_image(image: Image) -> bool:
    if image.get_width() != 540 or image.get_height() != 960:
        _fail_and_quit("ROOT_VIEWPORT_DIMENSIONS_NOT_540X960: %dx%d" % [image.get_width(), image.get_height()])
        return false
    var raw_data := image.get_data()
    if image.is_empty() or raw_data.is_empty():
        _fail_and_quit("VIEWPORT_IMAGE_EMPTY")
        return false
    if raw_data.size() % image.get_height() != 0:
        _fail_and_quit("VIEWPORT_IMAGE_BYTE_LENGTH_NOT_DIVISIBLE_BY_HEIGHT")
        return false
    if int(raw_data.size() / image.get_height()) <= 0:
        _fail_and_quit("VIEWPORT_IMAGE_ROW_STRIDE_INVALID")
        return false
    return true

func _reserved_band_corner_pixels_are_opaque_black(image: Image) -> bool:
    var points := [Vector2i(2, 2), Vector2i(537, 2), Vector2i(2, 142), Vector2i(537, 142), Vector2i(2, 817), Vector2i(537, 817), Vector2i(2, 957), Vector2i(537, 957)]
    for point in points:
        var pixel := image.get_pixel(point.x, point.y)
        if pixel.r > 0.01 or pixel.g > 0.01 or pixel.b > 0.01 or pixel.a < 0.99:
            return false
    return true

func _save_image(image: Image, capture_kind: String) -> Dictionary:
    var selector := str(_invocation.get("selector", ""))
    var variant := str(_invocation.get("variant", ""))
    var frame_token := "%06d" % _pending_frame
    var filename := "%s_%s_F%s_%s.png" % [selector, variant, frame_token, capture_kind]
    var path := _output_dir.path_join(filename)
    if FileAccess.file_exists(path):
        return {"success": false, "error": "CAPTURE_FILE_ALREADY_EXISTS_NO_REPEAT: " + filename}
    var save_error := image.save_png(path)
    if save_error != OK:
        return {"success": false, "error": "PNG_SAVE_FAILED:%s:%s" % [filename, str(save_error)]}
    return {
        "success": true,
        "path": path,
        "file_sha256": FileAccess.get_sha256(path),
        "pixel_sha256": _sha256_bytes(image.get_data()),
        "bytes": FileAccess.get_file_as_bytes(path).size()
    }

func _hash_image_region(image: Image, rect: Rect2i) -> String:
    var region := image.get_region(rect)
    if region == null or region.is_empty():
        return ""
    return _sha256_bytes(region.get_data())

func _finalize_invocation() -> void:
    if _failed:
        return
    if not _audio_bypass_seen or not _runtime_authorized or _pending_sample or _sample_completed.size() != _sample_frames.size():
        _fail_and_quit("INVOCATION_FINAL_COUNTS_OR_AUDIO_BYPASS_INVALID")
        return
    var summary_value: Variant = _consumer.call("get_runtime_summary")
    if not (summary_value is Dictionary):
        _fail_and_quit("D_CONSUMER_RUNTIME_SUMMARY_NOT_DICTIONARY")
        return
    var summary: Dictionary = summary_value
    if summary.get("failed") != false or int(summary.get("frames_seen", -1)) != timeline.total_frames or int(summary.get("mount_count", -1)) != 1:
        _fail_and_quit("D_CONSUMER_RUNTIME_SUMMARY_INVALID")
        return
    var record := {
        "schema": "C11E-CHVIS190-INVOCATION-RESULT-V1",
        "status": "PASS_TEST_ONLY_PIXEL_CAPTURE",
        "invocation": _invocation,
        "runtime": {
            "godot_version": Engine.get_version_info().string,
            "godot_git_hash_prefix": str(Engine.get_version_info().get("hash", "")).to_lower().substr(0, 9),
            "godot_executable_path": OS.get_executable_path(),
            "viewport_width": 540,
            "viewport_height": 960,
            "headless": false,
            "audio_bypass": true,
            "authorization_sha256": FileAccess.get_sha256(get_cli_arg_value("--c11e-pixel-seam-authorization")),
            "plan_sha256": str(_authorization.get("plan_sha256", "")),
            "invocation_descriptor_sha256": FileAccess.get_sha256(get_cli_arg_value("--c11e-pixel-seam-descriptor")),
            "audio_created": false,
            "d3_invoked": false,
            "media_created": false,
            "release_authority": "NONE"
        },
        "consumer_summary": summary,
        "sample_pairs": _sample_records,
        "counts": {"sample_frames": _sample_completed.size(), "png_images": _sample_records.size() * 2, "editorial_apply_calls": _editorial_apply_seen},
        "governance": {"runtime_authorized": true, "production_dispatch": false, "renderer_input_emitted": false, "g4": "BLOCKED", "g5": "NOT_AUTHORIZED", "release_authority": "NONE"}
    }
    var result_path := _output_dir.path_join("INVOCATION_RESULT_V1.json")
    if FileAccess.file_exists(result_path):
        _fail_and_quit("INVOCATION_RESULT_ALREADY_EXISTS_NO_REPEAT")
        return
    var file := FileAccess.open(result_path, FileAccess.WRITE)
    if file == null:
        _fail_and_quit("INVOCATION_RESULT_CREATE_FAILED")
        return
    file.store_string(JSON.stringify(record, "  ") + "\n")
    file.flush()
    file.close()
    print("CHVIS190_INVOCATION_FINAL=PASS_TEST_ONLY_PIXEL_CAPTURE; SELECTOR=" + str(_invocation.get("selector", "")) + "; VARIANT=" + str(_invocation.get("variant", "")))
    get_tree().quit(0)

func _read_json(path: String) -> Variant:
    if path.is_empty() or not FileAccess.file_exists(path):
        return null
    var file := FileAccess.open(path, FileAccess.READ)
    if file == null:
        return null
    var value: Variant = JSON.parse_string(file.get_as_text())
    file.close()
    return value

func _sha256_bytes(bytes: PackedByteArray) -> String:
    var context := HashingContext.new()
    if context.start(HashingContext.HASH_SHA256) != OK:
        return ""
    context.update(bytes)
    return context.finish().hex_encode()

func _fail_before_runtime(message: String) -> void:
    _failed = true
    _failure_message = message
    push_error("CHVIS197_PRE_RUNTIME_BLOCK=" + message)
    print("CHVIS197_PRE_RUNTIME_BLOCK=" + message)
    if is_inside_tree():
        get_tree().quit(2)

func _fail_and_quit(message: String) -> void:
    if _failed:
        return
    _failed = true
    _failure_message = message
    push_error("CHVIS190_RUNTIME_FAIL=" + message)
    print("CHVIS190_RUNTIME_FAIL=" + message)
    get_tree().quit(2)
