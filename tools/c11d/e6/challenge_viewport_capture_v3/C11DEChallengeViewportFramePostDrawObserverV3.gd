extends Node

## V2 fail-closed readback observer. No process creation, lifecycle ownership,
## MovieWriter, audio export, downsample or media encoding.
## Main applies source frame k, advances timeline to k+1, then the post-draw
## signal captures the Root Viewport and stores it as frame k.

const MANIFEST_SCHEMA: String = "C11DE-CHALLENGE-VIEWPORT-FRAME-CAPTURE-MANIFEST-V3"
const RECEIPT_SCHEMA: String = "C11DE-CHALLENGE-VIEWPORT-FRAME-CAPTURE-RECEIPT-V3"
const BINDING_SCHEMA: String = "C11DE-E1-CHALLENGE-VIEWPORT-BINDING-V3"
const BINDING_STATUS: String = "CHALLENGE_VIEWPORT_BOUND_PREPARE_ONLY_NOT_DISPATCHED"
const RECEIPT_NAME: String = "FRAME_CAPTURE_RECEIPT_V2.json"
const EXPECTED_D_FIELDS: Array[String] = ["title", "subtitle", "player_name", "challenge_label", "call_to_action", "language"]
const REQUIRED_VISIBLE_D_FIELDS: Array[String] = ["title", "subtitle", "call_to_action"]
const BLOCKED_GEOMETRY_D_FIELDS: Array[String] = ["player_name", "challenge_label"]

var _main_node: Node = null
var _timeline: Object = null
var _selector: String = ""
var _fps: int = 0
var _expected_frames: int = 0
var _expected_seed: int = -1
var _expected_width: int = 0
var _expected_height: int = 0
var _output_dir: String = ""
var _config_path: String = ""
var _envelope_path: String = ""
var _intent_path: String = ""
var _binding_path: String = ""
var _config_sha256: String = ""
var _envelope_sha256: String = ""
var _intent_file_sha256: String = ""
var _intent_sha256: String = ""
var _intent_hash: String = ""
var _binding_file_sha256: String = ""
var _binding_sha256: String = ""
var _runtime_authorization_id: String = ""
var _runtime_authorization_sha256: String = ""
var _authorization_consumption_receipt_sha256: String = ""
var _d4_8_resolution_sha256: String = ""
var _next_frame_index: int = 0
var _started: bool = false
var _completed: bool = false
var _failed: bool = false


func configure_and_start(main_node: Node, user_args: PackedStringArray) -> Dictionary:
    if _started:
        return {"success": false, "error": "OBSERVER_ALREADY_STARTED"}
    if main_node == null:
        return {"success": false, "error": "MAIN_NODE_NULL"}

    for arg: String in user_args:
        if arg == "--write-movie" or arg.begins_with("--write-movie="):
            return {"success": false, "error": "MOVIE_WRITER_ARGUMENT_FORBIDDEN"}
        if arg == "--audio-output" or arg.begins_with("--audio-output="):
            return {"success": false, "error": "AUDIO_OUTPUT_ARGUMENT_FORBIDDEN"}
        if arg == "--headless":
            return {"success": false, "error": "HEADLESS_RENDERING_FORBIDDEN"}

    _config_path = _single_argument_value(user_args, "--config")
    _envelope_path = _single_argument_value(user_args, "--c11e-editorial-envelope")
    var manifest_path: String = _single_argument_value(user_args, "--c11e-frame-capture-manifest")
    if _config_path.is_empty() or _envelope_path.is_empty() or manifest_path.is_empty():
        return {"success": false, "error": "CONFIG_ENVELOPE_AND_MANIFEST_ARGS_REQUIRED_EXACTLY_ONCE"}
    for input_path: String in [_config_path, _envelope_path, manifest_path]:
        if not input_path.is_absolute_path():
            return {"success": false, "error": "ABSOLUTE_INPUT_PATH_REQUIRED"}

    var project_root: String = ProjectSettings.globalize_path("res://").simplify_path()
    if _is_path_inside(manifest_path, project_root):
        return {"success": false, "error": "CAPTURE_MANIFEST_MUST_BE_EXTERNAL"}

    var manifest_result: Dictionary = _read_json_object(manifest_path)
    if not bool(manifest_result.get("success", false)):
        return {"success": false, "error": "CAPTURE_MANIFEST_JSON_INVALID:" + str(manifest_result.get("error", "unknown"))}
    var manifest: Dictionary = manifest_result["value"]
    if str(manifest.get("schema", "")) != MANIFEST_SCHEMA:
        return {"success": false, "error": "CAPTURE_MANIFEST_SCHEMA_MISMATCH"}
    if str(manifest.get("status", "")) != "E1_RUNTIME_AUTHORIZED_ONE_SHOT":
        return {"success": false, "error": "E1_ONE_SHOT_RUNTIME_AUTHORIZATION_REQUIRED"}
    var manifest_governance_value: Variant = manifest.get("governance", null)
    if not (manifest_governance_value is Dictionary):
        return {"success": false, "error": "MANIFEST_GOVERNANCE_MISSING"}
    var manifest_governance: Dictionary = manifest_governance_value
    if manifest_governance.get("dispatch_authorized") != true or manifest_governance.get("runtime_authorized") != true or int(manifest_governance.get("max_concurrent_godot_processes", 0)) != 1 or str(manifest_governance.get("process_owner", "")) != "E1_SERVICE_ONLY" or str(manifest_governance.get("release_authority", "")) != "NONE":
        return {"success": false, "error": "MANIFEST_GOVERNANCE_NOT_ONE_SHOT_AUTHORIZED"}
    var runtime_auth_path: String = str(manifest.get("runtime_authorization_path", ""))
    var runtime_auth_sha_expected: String = str(manifest.get("runtime_authorization_file_sha256", ""))
    var consumption_path: String = str(manifest.get("authorization_consumption_receipt_path", ""))
    var consumption_sha_expected: String = str(manifest.get("authorization_consumption_receipt_sha256", ""))
    if runtime_auth_path.is_empty() or consumption_path.is_empty() or not runtime_auth_path.is_absolute_path() or not consumption_path.is_absolute_path() or _is_path_inside(runtime_auth_path, project_root) or _is_path_inside(consumption_path, project_root):
        return {"success": false, "error": "EXTERNAL_ONE_SHOT_AUTHORIZATION_EVIDENCE_REQUIRED"}
    var runtime_auth_sha: String = _verified_file_sha(runtime_auth_path, runtime_auth_sha_expected, "RUNTIME_AUTHORIZATION")
    var consumption_sha: String = _verified_file_sha(consumption_path, consumption_sha_expected, "AUTHORIZATION_CONSUMPTION_RECEIPT")
    if runtime_auth_sha.is_empty() or consumption_sha.is_empty():
        return {"success": false, "error": "ONE_SHOT_AUTHORIZATION_EVIDENCE_SHA_MISMATCH"}
    var runtime_auth_result: Dictionary = _read_json_object(runtime_auth_path)
    var consumption_result: Dictionary = _read_json_object(consumption_path)
    if not bool(runtime_auth_result.get("success", false)) or not bool(consumption_result.get("success", false)):
        return {"success": false, "error": "ONE_SHOT_AUTHORIZATION_EVIDENCE_JSON_INVALID"}
    var runtime_auth: Dictionary = runtime_auth_result["value"]
    var consumption: Dictionary = consumption_result["value"]
    if str(runtime_auth.get("schema", "")) != "C11DE-E6-TEST-ONLY-CHALLENGE-VIEWPORT-RUNTIME-AUTHORIZATION-V1" or str(runtime_auth.get("status", "")) != "AUTHORIZED_ONE_SHOT" or runtime_auth.get("one_shot") != true or runtime_auth.get("runtime_authorized") != true or runtime_auth.get("dispatch_authorized") != true or str(runtime_auth.get("release_authority", "")) != "NONE":
        return {"success": false, "error": "RUNTIME_AUTHORIZATION_NOT_VALID_ONE_SHOT"}
    if str(consumption.get("schema", "")) != "C11DE-E1-VIEWPORT-AUTH-CONSUMPTION-RECEIPT-V1" or str(consumption.get("status", "")) != "CONSUMED_BY_E1_BEFORE_PROCESS_START" or consumption.get("one_shot_consumed") != true or str(consumption.get("process_owner", "")) != "E1_SERVICE_ONLY":
        return {"success": false, "error": "E1_AUTHORIZATION_CONSUMPTION_RECEIPT_INVALID"}
    var runtime_authorization_id: String = str(runtime_auth.get("authorization_id", ""))
    var runtime_d4_8_sha: String = str(runtime_auth.get("d4_8_resolution_sha256", ""))
    _runtime_authorization_id = runtime_authorization_id
    _runtime_authorization_sha256 = runtime_auth_sha
    _authorization_consumption_receipt_sha256 = consumption_sha
    _d4_8_resolution_sha256 = runtime_d4_8_sha
    if runtime_authorization_id.is_empty() or not _is_sha256(runtime_d4_8_sha) or runtime_d4_8_sha != str(manifest.get("d4_8_resolution_sha256", "")):
        return {"success": false, "error": "D4_8_TEST_ONLY_RESOLUTION_BINDING_REQUIRED"}
    if str(consumption.get("authorization_id", "")) != runtime_authorization_id or str(consumption.get("authorization_file_sha256", "")) != runtime_auth_sha or str(consumption.get("d4_8_resolution_sha256", "")) != runtime_d4_8_sha:
        return {"success": false, "error": "AUTHORIZATION_CONSUMPTION_IDENTITY_MISMATCH"}

    var config_declared: String = str(manifest.get("source_config_path", ""))
    var envelope_declared: String = str(manifest.get("editorial_envelope_path", ""))
    if not _same_path(config_declared, _config_path) or not _same_path(envelope_declared, _envelope_path):
        return {"success": false, "error": "CLI_PATHS_DO_NOT_MATCH_E1_MANIFEST"}

    _config_sha256 = _verified_file_sha(_config_path, str(manifest.get("source_config_sha256", "")), "SOURCE_CONFIG")
    if _config_sha256.is_empty():
        return {"success": false, "error": "SOURCE_CONFIG_SHA256_MISMATCH"}
    _envelope_sha256 = _verified_file_sha(_envelope_path, str(manifest.get("editorial_envelope_sha256", "")), "EDITORIAL_ENVELOPE")
    if _envelope_sha256.is_empty():
        return {"success": false, "error": "EDITORIAL_ENVELOPE_SHA256_MISMATCH"}
    var sidecar_result: Dictionary = _read_text_file(_envelope_path + ".sha256")
    if not bool(sidecar_result.get("success", false)):
        return {"success": false, "error": "EDITORIAL_ENVELOPE_SHA256_SIDECAR_MISSING"}
    var envelope_sidecar: String = str(sidecar_result.get("value", "")).strip_edges().substr(0, 64).to_lower()
    if envelope_sidecar != _envelope_sha256:
        return {"success": false, "error": "EDITORIAL_ENVELOPE_SHA256_SIDECAR_MISMATCH"}

    _intent_path = str(manifest.get("e1_intent_path", ""))
    _binding_path = str(manifest.get("e1_family_binding_path", ""))
    if _intent_path.is_empty() or _binding_path.is_empty() or not _intent_path.is_absolute_path() or not _binding_path.is_absolute_path():
        return {"success": false, "error": "E1_INTENT_AND_BINDING_ABSOLUTE_PATHS_REQUIRED"}
    _intent_file_sha256 = _verified_file_sha(_intent_path, str(manifest.get("e1_intent_file_sha256", "")), "E1_INTENT")
    if _intent_file_sha256.is_empty():
        return {"success": false, "error": "E1_INTENT_FILE_SHA256_MISMATCH"}
    _binding_file_sha256 = _verified_file_sha(_binding_path, str(manifest.get("e1_family_binding_file_sha256", "")), "E1_BINDING")
    if _binding_file_sha256.is_empty():
        return {"success": false, "error": "E1_BINDING_FILE_SHA256_MISMATCH"}

    var intent_result: Dictionary = _read_json_object(_intent_path)
    if not bool(intent_result.get("success", false)):
        return {"success": false, "error": "E1_INTENT_JSON_INVALID"}
    var intent: Dictionary = intent_result["value"]
    var intent_identity_value: Variant = intent.get("identity", null)
    if not (intent_identity_value is Dictionary):
        return {"success": false, "error": "E1_INTENT_IDENTITY_MISSING"}
    var intent_identity: Dictionary = intent_identity_value
    _intent_sha256 = str(intent.get("intent_sha256", ""))
    _intent_hash = str(intent_identity.get("intent_hash", ""))
    if not _is_sha256(_intent_sha256) or not _is_sha256(_intent_hash):
        return {"success": false, "error": "E1_INTENT_HASH_FIELDS_INVALID"}
    if _intent_sha256 != str(manifest.get("e1_intent_sha256", "")) or _intent_hash != str(manifest.get("e1_intent_hash", "")):
        return {"success": false, "error": "E1_INTENT_HASH_BINDING_MISMATCH"}
    if str(intent.get("schema", "")) != "C11-E-PRODUCTION-INTENT-V1" or str(intent.get("status", "")) != "PREPARED_E1_NOT_DISPATCHED":
        return {"success": false, "error": "E1_INTENT_NOT_PREPARE_ONLY"}
    var request_value: Variant = intent.get("request", null)
    if not (request_value is Dictionary):
        return {"success": false, "error": "E1_REQUEST_MISSING"}
    var request: Dictionary = request_value
    var selection_value: Variant = request.get("selection", null)
    if not (selection_value is Dictionary):
        return {"success": false, "error": "E1_SELECTOR_MISSING"}
    var selection: Dictionary = selection_value
    _selector = str(selection.get("variant_id", ""))
    if str(request.get("content_type", "")) != "challenges" or _selector.is_empty():
        return {"success": false, "error": "E1_CHALLENGE_SELECTOR_INVALID"}
    if str(manifest.get("selector", "")) != _selector or str(runtime_auth.get("selector", "")) != _selector or str(consumption.get("selector", "")) != _selector:
        return {"success": false, "error": "ONE_SHOT_AUTHORIZATION_SELECTOR_MISMATCH"}
    if str(runtime_auth.get("capture_route_id", "")) != "C11DE_CHALLENGE_VIEWPORT_FRAME_POST_DRAW_V3" or str(consumption.get("capture_route_id", "")) != "C11DE_CHALLENGE_VIEWPORT_FRAME_POST_DRAW_V3":
        return {"success": false, "error": "ONE_SHOT_AUTHORIZATION_ROUTE_MISMATCH"}
    if str(intent.get("family_adapter", {}).get("status", "")) != "NOT_CONNECTED_E1":
        return {"success": false, "error": "SEALED_E1_ADAPTER_STATE_CHANGED"}
    var boundary_value: Variant = intent.get("execution_boundary", null)
    if not (boundary_value is Dictionary):
        return {"success": false, "error": "E1_EXECUTION_BOUNDARY_MISSING"}
    var boundary: Dictionary = boundary_value
    if boundary.get("dispatch_authorized") != false or boundary.get("renderer_input_emitted") != false or boundary.get("media_created") != false or str(boundary.get("release_authority", "")) != "NONE":
        return {"success": false, "error": "E1_INTENT_GOVERNANCE_NOT_FAIL_CLOSED"}
    var delivery_value: Variant = intent.get("delivery", null)
    if not (delivery_value is Dictionary) or delivery_value.get("audio_enabled") != false:
        return {"success": false, "error": "E1_DELIVERY_AUDIO_MUST_BE_FALSE"}

    var binding_result: Dictionary = _read_json_object(_binding_path)
    if not bool(binding_result.get("success", false)):
        return {"success": false, "error": "E1_BINDING_JSON_INVALID"}
    var binding: Dictionary = binding_result["value"]
    _binding_sha256 = str(binding.get("binding_sha256", ""))
    if str(binding.get("schema", "")) != BINDING_SCHEMA or str(binding.get("status", "")) != BINDING_STATUS:
        return {"success": false, "error": "E1_VIEWPORT_BINDING_SCHEMA_OR_STATUS_MISMATCH"}
    if not _is_sha256(_binding_sha256) or _binding_sha256 != str(manifest.get("e1_family_binding_sha256", "")):
        return {"success": false, "error": "E1_VIEWPORT_BINDING_HASH_MISMATCH"}
    if str(binding.get("intent_sha256", "")) != _intent_sha256 or str(binding.get("intent_hash", "")) != _intent_hash:
        return {"success": false, "error": "E1_BINDING_INTENT_IDENTITY_MISMATCH"}
    var binding_selection_value: Variant = binding.get("selection", null)
    if not (binding_selection_value is Dictionary):
        return {"success": false, "error": "E1_BINDING_SELECTION_MISSING"}
    var binding_selection: Dictionary = binding_selection_value
    if str(binding.get("content_type", "")) != "challenges" or str(binding_selection.get("field", "")) != "variant_id" or str(binding_selection.get("value", "")) != _selector:
        return {"success": false, "error": "E1_BINDING_SELECTOR_MISMATCH"}
    var lifecycle_value: Variant = binding.get("lifecycle", null)
    if not (lifecycle_value is Dictionary):
        return {"success": false, "error": "E1_BINDING_LIFECYCLE_MISSING"}
    var lifecycle: Dictionary = lifecycle_value
    if str(lifecycle.get("process_owner", "")) != "E1_SERVICE_ONLY" or int(lifecycle.get("max_concurrent_godot_processes", 0)) != 1 or str(lifecycle.get("lock_scope", "")) != "OS_INTERPROCESS_EXCLUSIVE":
        return {"success": false, "error": "E1_SINGLE_PROCESS_OWNER_CONTRACT_MISMATCH"}
    var capture_route_value: Variant = binding.get("capture_route", null)
    if not (capture_route_value is Dictionary):
        return {"success": false, "error": "E1_VIEWPORT_CAPTURE_ROUTE_MISSING"}
    var capture_route: Dictionary = capture_route_value
    if str(capture_route.get("route_id", "")) != "C11DE_CHALLENGE_VIEWPORT_FRAME_POST_DRAW_V3" or str(capture_route.get("manifest_schema", "")) != MANIFEST_SCHEMA or int(capture_route.get("fps", 0)) != 60 or str(capture_route.get("sampling", "")) != "ALL_NATIVE_FRAMES_NO_DOWNSAMPLE":
        return {"success": false, "error": "E1_VIEWPORT_CAPTURE_ROUTE_CONTRACT_MISMATCH"}
    var binding_governance_value: Variant = binding.get("governance", null)
    if not (binding_governance_value is Dictionary):
        return {"success": false, "error": "E1_BINDING_GOVERNANCE_MISSING"}
    var binding_governance: Dictionary = binding_governance_value
    if binding_governance.get("runtime_authorized") != false or binding_governance.get("dispatch_authorized") != false or binding_governance.get("media_created") != false or binding_governance.get("movie_writer") != false or binding_governance.get("audio_output") != false or binding_governance.get("pcm_artifacts") != false or binding_governance.get("ffmpeg") != false or binding_governance.get("ffprobe") != false or binding_governance.get("mux") != false or str(binding_governance.get("release_authority", "")) != "NONE":
        return {"success": false, "error": "E1_BINDING_GOVERNANCE_NOT_PREPARE_ONLY"}

    var envelope_result: Dictionary = _read_json_object(_envelope_path)
    if not bool(envelope_result.get("success", false)):
        return {"success": false, "error": "D_ENVELOPE_JSON_INVALID"}
    var envelope: Dictionary = envelope_result["value"]
    if str(envelope.get("schema", "")) != "C11E-CHALLENGE-LIVE-EDITORIAL-ENVELOPE-V1" or str(envelope.get("status", "")) != "PREPARED_E1_NOT_DISPATCHED":
        return {"success": false, "error": "D_ENVELOPE_NOT_PREPARE_ONLY"}
    if str(envelope.get("content_type", "")) != "challenges" or str(envelope.get("challenge_id", "")) != _selector:
        return {"success": false, "error": "D_ENVELOPE_SELECTOR_MISMATCH"}
    if str(envelope.get("intent_hash", "")) != _intent_hash or str(envelope.get("request_id", "")) != str(request.get("request_id", "")):
        return {"success": false, "error": "D_ENVELOPE_E1_IDENTITY_MISMATCH"}
    var envelope_timebase_value: Variant = envelope.get("source_timebase", null)
    if not (envelope_timebase_value is Dictionary):
        return {"success": false, "error": "D_ENVELOPE_TIMEBASE_MISSING"}
    var envelope_timebase: Dictionary = envelope_timebase_value
    if int(envelope_timebase.get("fps", 0)) != 60:
        return {"success": false, "error": "D_ENVELOPE_FPS_NOT_NATIVE_60"}
    var envelope_governance_value: Variant = envelope.get("governance", null)
    if not (envelope_governance_value is Dictionary):
        return {"success": false, "error": "D_ENVELOPE_GOVERNANCE_MISSING"}
    var envelope_governance: Dictionary = envelope_governance_value
    if envelope_governance.get("production_dispatch") != false or envelope_governance.get("renderer_input_emitted") != false or envelope_governance.get("media_created") != false or str(envelope_governance.get("release_authority", "")) != "NONE" or str(envelope_governance.get("d4_8", "")) != "BLOCKED" or str(envelope_governance.get("d9_10", "")) != "PREPARE_ONLY":
        return {"success": false, "error": "D_ENVELOPE_GOVERNANCE_NOT_PREPARE_ONLY"}
    var d_field_check: Dictionary = _validate_d_fields(envelope.get("fields", null))
    if not bool(d_field_check.get("success", false)):
        return {"success": false, "error": str(d_field_check.get("error", "D_ENVELOPE_FIELDS_INVALID"))}

    var config_value: Variant = main_node.get("config_cache")
    if not (config_value is Dictionary):
        return {"success": false, "error": "MAIN_CONFIG_NOT_READY"}
    var config: Dictionary = config_value
    var config_selector: String = str(config.get("challenge_id", config.get("id", "")))
    if config_selector != _selector or str(manifest.get("selector", "")) != _selector:
        return {"success": false, "error": "MAIN_CONFIG_SELECTOR_MISMATCH"}
    var generation_value: Variant = config.get("generation", null)
    if not (generation_value is Dictionary):
        return {"success": false, "error": "MAIN_GENERATION_SEED_MISSING"}
    var generation: Dictionary = generation_value
    _expected_seed = int(generation.get("seed", -1))
    if _expected_seed < 0 or _expected_seed != int(manifest.get("expected_gameplay_seed", -2)):
        return {"success": false, "error": "GAMEPLAY_SEED_BINDING_MISMATCH"}

    var runtime_context_value: Variant = main_node.get("runtime_context")
    if runtime_context_value == null or not (runtime_context_value is Object):
        return {"success": false, "error": "RUNTIME_CONTEXT_NOT_READY"}
    var runtime_context: Object = runtime_context_value as Object
    var canonical_value: Variant = runtime_context.get("canonical_v2")
    if not (canonical_value is Dictionary):
        return {"success": false, "error": "CANONICAL_V2_NOT_READY"}
    var canonical: Dictionary = canonical_value
    if canonical.has("audio") and canonical.get("audio") != null:
        return {"success": false, "error": "CANONICAL_AUDIO_PRESENT_CAPTURE_BLOCKED"}

    var timeline_value: Variant = main_node.get("timeline")
    if timeline_value == null or not (timeline_value is Object):
        return {"success": false, "error": "TIMELINE_NOT_READY"}
    _timeline = timeline_value as Object
    _fps = int(_timeline.get("fps"))
    _expected_frames = int(_timeline.get("total_frames"))
    var current_cursor: int = int(_timeline.call("get_current_frame"))
    if _fps != 60 or _fps != int(manifest.get("expected_fps", -1)):
        return {"success": false, "error": "NATIVE_60FPS_CONTRACT_REQUIRED"}
    if _expected_frames <= 0 or _expected_frames != int(manifest.get("expected_frames", -1)) or int(envelope_timebase.get("total_frames", -1)) != _expected_frames:
        return {"success": false, "error": "FRAME_COUNT_BINDING_MISMATCH"}
    if current_cursor != 0:
        return {"success": false, "error": "TIMELINE_MUST_START_AT_ZERO"}

    var d_consumer_value: Variant = main_node.get("c11e_live_editorial_consumer")
    if d_consumer_value == null or not (d_consumer_value is Object):
        return {"success": false, "error": "D_LIVE_EDITORIAL_CONSUMER_NOT_CONFIGURED"}
    var d_consumer: Object = d_consumer_value as Object
    var d_summary: Dictionary = d_consumer.call("get_runtime_summary")
    if d_summary.get("enabled") != true or d_summary.get("failed") != false or int(d_summary.get("frames_seen", -1)) != 0:
        return {"success": false, "error": "D_LIVE_EDITORIAL_CONSUMER_NOT_ARMED_CLEANLY"}

    var viewport: Viewport = get_viewport()
    if viewport == null or viewport.size != Vector2i(540, 960):
        return {"success": false, "error": "ROOT_VIEWPORT_NOT_540X960"}
    var expected_size: Variant = manifest.get("expected_viewport_size", null)
    if not (expected_size is Array) or expected_size.size() != 2 or int(expected_size[0]) != 540 or int(expected_size[1]) != 960:
        return {"success": false, "error": "MANIFEST_VIEWPORT_CONTRACT_INVALID"}
    _expected_width = 540
    _expected_height = 960

    _output_dir = str(manifest.get("output_dir", "")).simplify_path()
    if _output_dir.is_empty() or not _output_dir.is_absolute_path() or _is_path_inside(_output_dir, project_root):
        return {"success": false, "error": "ABSOLUTE_EXTERNAL_OUTPUT_DIR_REQUIRED"}
    if DirAccess.dir_exists_absolute(_output_dir):
        if not _directory_is_empty(_output_dir):
            return {"success": false, "error": "OUTPUT_DIR_NOT_EMPTY_NO_OVERWRITE"}
    else:
        var make_error: Error = DirAccess.make_dir_recursive_absolute(_output_dir)
        if make_error != OK:
            return {"success": false, "error": "OUTPUT_DIR_CREATE_FAILED"}
    if FileAccess.file_exists(_output_dir.path_join(RECEIPT_NAME)):
        return {"success": false, "error": "CAPTURE_RECEIPT_ALREADY_EXISTS"}

    _main_node = main_node
    _started = true
    if not RenderingServer.frame_post_draw.is_connected(_on_frame_post_draw):
        RenderingServer.frame_post_draw.connect(_on_frame_post_draw)

    return {
        "success": true,
        "selector": _selector,
        "gameplay_seed": _expected_seed,
        "fps": _fps,
        "expected_frames": _expected_frames,
        "viewport": [_expected_width, _expected_height],
        "config_sha256": _config_sha256,
        "editorial_envelope_sha256": _envelope_sha256,
        "e1_intent_file_sha256": _intent_file_sha256,
        "e1_intent_sha256": _intent_sha256,
        "e1_intent_hash": _intent_hash,
        "e1_family_binding_file_sha256": _binding_file_sha256,
        "e1_family_binding_sha256": _binding_sha256,
        "runtime_authorization_id": _runtime_authorization_id,
        "runtime_authorization_file_sha256": _runtime_authorization_sha256,
        "authorization_consumption_receipt_sha256": _authorization_consumption_receipt_sha256,
        "d4_8_resolution_sha256": _d4_8_resolution_sha256,
        "d_consumer_enabled": true,
        "capture_signal": "RenderingServer.frame_post_draw",
        "frame_index_rule": "timeline_cursor_after_advance_minus_one"
    }


func _validate_d_fields(value: Variant) -> Dictionary:
    if not (value is Array):
        return {"success": false, "error": "D_ENVELOPE_FIELDS_ARRAY_REQUIRED"}
    var rows: Array = value
    if rows.size() != EXPECTED_D_FIELDS.size():
        return {"success": false, "error": "D_ENVELOPE_FIELDS_CARDINALITY_MISMATCH"}
    var seen: Dictionary = {}
    for row_value: Variant in rows:
        if not (row_value is Dictionary):
            return {"success": false, "error": "D_ENVELOPE_FIELD_ROW_INVALID"}
        var row: Dictionary = row_value
        var field_name: String = str(row.get("field", ""))
        var disposition: String = str(row.get("disposition", ""))
        if not EXPECTED_D_FIELDS.has(field_name) or seen.has(field_name):
            return {"success": false, "error": "D_ENVELOPE_FIELD_ALLOWLIST_INVALID"}
        seen[field_name] = true
        if REQUIRED_VISIBLE_D_FIELDS.has(field_name):
            if disposition != "READY_FOR_ISOLATED_TEST_PIXEL_DRAW":
                return {"success": false, "error": "D_REQUIRED_VISUAL_FIELD_NOT_READY:" + field_name + ":" + disposition}
        elif BLOCKED_GEOMETRY_D_FIELDS.has(field_name):
            # The pinned D consumer and adapter deliberately admit these two
            # fields as blocked and skip them. They must not be forced visible
            # or assigned an unapproved region by the capture observer.
            if disposition != "BLOCKED_GEOMETRY_UNRESOLVED":
                return {"success": false, "error": "D_BLOCKED_GEOMETRY_DISPOSITION_MISMATCH:" + field_name + ":" + disposition}
        elif field_name == "language":
            if disposition != "METADATA_ONLY":
                return {"success": false, "error": "D_LANGUAGE_DISPOSITION_INVALID"}
        else:
            return {"success": false, "error": "D_FIELD_DISPOSITION_NOT_ADMITTED:" + field_name}
    if seen.size() != EXPECTED_D_FIELDS.size():
        return {"success": false, "error": "D_ENVELOPE_REQUIRED_FIELD_MISSING"}
    return {"success": true}


func _on_frame_post_draw() -> void:
    if not _started or _completed or _failed:
        return
    var cursor_after_advance: int = int(_timeline.call("get_current_frame"))
    var expected_cursor: int = _next_frame_index + 1
    if cursor_after_advance != expected_cursor:
        _fail_capture("TIMELINE_CURSOR_DISCONTINUITY")
        return
    var viewport: Viewport = get_viewport()
    if viewport == null:
        _fail_capture("ROOT_VIEWPORT_MISSING")
        return
    var viewport_texture: ViewportTexture = viewport.get_texture()
    if viewport_texture == null:
        _fail_capture("ROOT_VIEWPORT_TEXTURE_MISSING")
        return
    var image: Image = viewport_texture.get_image()
    if image == null or image.is_empty() or image.get_width() != _expected_width or image.get_height() != _expected_height:
        _fail_capture("ROOT_VIEWPORT_IMAGE_OR_DIMENSION_INVALID")
        return
    var frame_path: String = _output_dir.path_join("frame_" + str(_next_frame_index).pad_zeros(6) + ".png")
    if FileAccess.file_exists(frame_path):
        _fail_capture("FRAME_PATH_ALREADY_EXISTS_NO_OVERWRITE")
        return
    var save_error: Error = image.save_png(frame_path)
    if save_error != OK:
        _fail_capture("PNG_SAVE_FAILED_" + str(save_error))
        return
    _next_frame_index += 1
    if _next_frame_index == _expected_frames:
        _write_capture_receipt(image)


func _write_capture_receipt(last_image: Image) -> void:
    if _next_frame_index != _expected_frames:
        _fail_capture("FINAL_FRAME_CARDINALITY_MISMATCH")
        return
    var d_consumer: Object = _main_node.get("c11e_live_editorial_consumer") as Object
    var d_summary: Dictionary = d_consumer.call("get_runtime_summary")
    if d_summary.get("enabled") != true or d_summary.get("failed") != false or int(d_summary.get("frames_seen", -1)) != _expected_frames or int(d_summary.get("mount_count", 0)) != 1:
        _fail_capture("D_LIVE_EDITORIAL_CONSUMER_FRAME_OR_MOUNT_AUDIT_FAILED")
        return
    var receipt: Dictionary = {
        "schema": RECEIPT_SCHEMA,
        "status": "PASS_FRAME_POST_DRAW_PNG_CAPTURE_WITH_D_CONSUMER",
        "selector": _selector,
        "gameplay_seed": _expected_seed,
        "fps": _fps,
        "expected_frames": _expected_frames,
        "captured_frames": _next_frame_index,
        "first_frame_index": 0,
        "last_frame_index": _expected_frames - 1,
        "first_post_draw_timeline_cursor": 1,
        "last_post_draw_timeline_cursor": _expected_frames,
        "frame_index_rule": "frame_index = timeline_cursor_after_advance - 1",
        "frame_time_rational": "frame_index/fps",
        "viewport_width": last_image.get_width(),
        "viewport_height": last_image.get_height(),
        "config_sha256": _config_sha256,
        "editorial_envelope_sha256": _envelope_sha256,
        "e1_intent_file_sha256": _intent_file_sha256,
        "e1_intent_sha256": _intent_sha256,
        "e1_intent_hash": _intent_hash,
        "e1_family_binding_file_sha256": _binding_file_sha256,
        "e1_family_binding_sha256": _binding_sha256,
        "runtime_authorization_id": _runtime_authorization_id,
        "runtime_authorization_file_sha256": _runtime_authorization_sha256,
        "authorization_consumption_receipt_sha256": _authorization_consumption_receipt_sha256,
        "d4_8_resolution_sha256": _d4_8_resolution_sha256,
        "d_consumer_summary": d_summary,
        "canonical_audio_absent_or_null": true,
        "audio_output_argument_absent": true,
        "movie_writer_argument_absent": true,
        "capture_method": "ROOT_VIEWPORT_TEXTURE_GET_IMAGE_AFTER_FRAME_POST_DRAW",
        "writer": "Image.save_png",
        "downsample": false,
        "expected_output_files": "frame_000000.png..frame_%06d.png plus receipt" % (_expected_frames - 1),
        "process_owner": "E1_SERVICE_ONLY",
        "release_authority": "NONE"
    }
    var receipt_path: String = _output_dir.path_join(RECEIPT_NAME)
    if FileAccess.file_exists(receipt_path):
        _fail_capture("RECEIPT_PATH_ALREADY_EXISTS_NO_OVERWRITE")
        return
    var receipt_file: FileAccess = FileAccess.open(receipt_path, FileAccess.WRITE)
    if receipt_file == null:
        _fail_capture("CAPTURE_RECEIPT_OPEN_FAILED")
        return
    receipt_file.store_string(JSON.stringify(receipt, "\t") + "\n")
    receipt_file.flush()
    receipt_file.close()
    _completed = true
    _started = false
    if RenderingServer.frame_post_draw.is_connected(_on_frame_post_draw):
        RenderingServer.frame_post_draw.disconnect(_on_frame_post_draw)
    print("C11DE_CHALLENGE_FRAME_CAPTURE_V2_RECEIPT=" + JSON.stringify(receipt))


func _fail_capture(code: String) -> void:
    if _failed or _completed:
        return
    _failed = true
    _started = false
    if RenderingServer.frame_post_draw.is_connected(_on_frame_post_draw):
        RenderingServer.frame_post_draw.disconnect(_on_frame_post_draw)
    push_error("C11DE_CHALLENGE_FRAME_CAPTURE_V2_FAILED=" + code)
    get_tree().quit(1)


func _exit_tree() -> void:
    if RenderingServer.frame_post_draw.is_connected(_on_frame_post_draw):
        RenderingServer.frame_post_draw.disconnect(_on_frame_post_draw)


func _single_argument_value(args: PackedStringArray, name: String) -> String:
    var prefix: String = name + "="
    var found: String = ""
    var count: int = 0
    for arg: String in args:
        if arg.begins_with(prefix):
            count += 1
            found = arg.substr(prefix.length())
    if count != 1:
        return ""
    return found


func _verified_file_sha(path: String, expected: String, label: String) -> String:
    if not path.is_absolute_path() or not _is_sha256(expected):
        return ""
    var actual: String = FileAccess.get_sha256(path).to_lower()
    if actual.is_empty() or actual != expected.to_lower():
        return ""
    return actual


func _read_json_object(path: String) -> Dictionary:
    var file: FileAccess = FileAccess.open(path, FileAccess.READ)
    if file == null:
        return {"success": false, "error": "OPEN_FAILED"}
    var text: String = file.get_as_text()
    file.close()
    var parsed: Variant = JSON.parse_string(text)
    if not (parsed is Dictionary):
        return {"success": false, "error": "JSON_OBJECT_REQUIRED"}
    return {"success": true, "value": parsed}


func _read_text_file(path: String) -> Dictionary:
    var file: FileAccess = FileAccess.open(path, FileAccess.READ)
    if file == null:
        return {"success": false, "error": "OPEN_FAILED"}
    var value: String = file.get_as_text()
    file.close()
    return {"success": true, "value": value}


func _same_path(left: String, right: String) -> bool:
    return _normalise_path(left) == _normalise_path(right)


func _is_path_inside(candidate_path: String, parent_path: String) -> bool:
    var candidate: String = _normalise_path(candidate_path)
    var parent: String = _normalise_path(parent_path)
    if candidate == parent:
        return true
    return candidate.begins_with(parent + "/")


func _normalise_path(value: String) -> String:
    var normalized: String = value.replace("\\", "/").simplify_path().trim_suffix("/")
    if OS.get_name() == "Windows":
        normalized = normalized.to_lower()
    return normalized


func _directory_is_empty(path: String) -> bool:
    var directory: DirAccess = DirAccess.open(path)
    if directory == null:
        return false
    directory.list_dir_begin()
    var entry: String = directory.get_next()
    var empty: bool = true
    while not entry.is_empty():
        if entry != "." and entry != "..":
            empty = false
            break
        entry = directory.get_next()
    directory.list_dir_end()
    return empty


func _is_sha256(value: String) -> bool:
    if value.length() != 64:
        return false
    for character in value.to_lower():
        if not "0123456789abcdef".contains(character):
            return false
    return true
