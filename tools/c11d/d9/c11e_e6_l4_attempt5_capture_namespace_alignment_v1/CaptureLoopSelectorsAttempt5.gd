extends SceneTree

const WIDTH := 720
const HEIGHT := 1280
const EXPECTED_SELECTORS := [
    {"selector_id":"E6-L-01","family_id":"c11c_fractal_bloom_v1","grammar_id":"radial_bloom","gameplay_seed":100006,"music_seed":500006,"fps":30,"duration_seconds":22,"origin":"R1V","r1p_index":6,"r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/06_E4B_R1P_20261107_032743_5F75045C_06.json","r1p_receipt_sha256":"ae2c4e61c8cac93af28872fe46037d178f15d6fb96c7e30ed2d90be9144c303c","r1p_receipt_bytes":11604,"scene_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.tscn","prototype_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.gd"},
    {"selector_id":"E6-L-02","family_id":"c11c_geometric_waves_v1","grammar_id":"harmonic_membrane","gameplay_seed":100001,"music_seed":500001,"fps":30,"duration_seconds":23,"origin":"R1V","r1p_index":1,"r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/01_E4B_R1P_20261107_032743_5F75045C_01.json","r1p_receipt_sha256":"aee4ce82d046ea20c1caf4a46029f02d9562b161fb4398c2e91c78998d7cd444","r1p_receipt_bytes":11821,"scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd"},
    {"selector_id":"E6-L-03","family_id":"c11c_invisible_forces_v1","grammar_id":"dipole_field","gameplay_seed":100021,"music_seed":500021,"fps":30,"duration_seconds":22,"origin":"R1V","r1p_index":21,"r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/21_E4B_R1P_20261107_032743_5F75045C_21.json","r1p_receipt_sha256":"54d69c33bcbfcd8bee62c4c80b053319252d63bfdfa7b1d139ded3d71920aec8","r1p_receipt_bytes":11642,"scene_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.tscn","prototype_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.gd"},
    {"selector_id":"E6-L-04","family_id":"c11c_living_particles_v1","grammar_id":"swarm","gameplay_seed":100016,"music_seed":500016,"fps":30,"duration_seconds":20,"origin":"R1V","r1p_index":16,"r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/16_E4B_R1P_20261107_032743_5F75045C_16.json","r1p_receipt_sha256":"c6ad01b6cac403a8d08e1240dccdb664fb524caadab3ad208bf5f4d69008ae5a","r1p_receipt_bytes":11766,"scene_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.tscn","prototype_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.gd"},
    {"selector_id":"E6-L-05","family_id":"c11c_sacred_symmetry_v1","grammar_id":"astrolabe","gameplay_seed":100011,"music_seed":500011,"fps":30,"duration_seconds":23,"origin":"R1V","r1p_index":11,"r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/11_E4B_R1P_20261107_032743_5F75045C_11.json","r1p_receipt_sha256":"44d15e63ca6bfc976e8aa9326eb6add7f0f18381da3ecd706bb66974959c18f3","r1p_receipt_bytes":11465,"scene_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.tscn","prototype_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.gd"},
    {"selector_id":"E6-L-06","family_id":"c11c_geometric_waves_v1","grammar_id":"interference_plane","gameplay_seed":100002,"music_seed":500002,"fps":30,"duration_seconds":23,"origin":"LOOP22","r1p_index":2,"r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/02_E4B_R1P_20261107_032743_5F75045C_02.json","r1p_receipt_sha256":"b7f230e69e251798aa426a8c818dddcb5c278acdb5590f854e46f42b1caa0679","r1p_receipt_bytes":11724,"scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd"}
]

func _initialize() -> void:
    call_deferred("_capture_all")

func _fail(code: String) -> void:
    print("C11E_L4_CAPTURE=BLOCKED/" + code)
    quit(2)

func _sha256_bytes(data: PackedByteArray) -> String:
    var context := HashingContext.new()
    var result := context.start(HashingContext.HASH_SHA256)
    if result != OK:
        return ""
    context.update(data)
    return context.finish().hex_encode()

func _capture_all() -> void:
    var spec_path := OS.get_environment("C11E_L4_CAPTURE_SPEC").strip_edges()
    if spec_path.is_empty() or not FileAccess.file_exists(spec_path):
        _fail("CAPTURE_SPEC_MISSING")
        return
    var spec_file := FileAccess.open(spec_path, FileAccess.READ)
    if spec_file == null:
        _fail("CAPTURE_SPEC_OPEN_FAILED")
        return
    var parsed: Variant = JSON.parse_string(spec_file.get_as_text())
    spec_file.close()
    if typeof(parsed) != TYPE_DICTIONARY:
        _fail("CAPTURE_SPEC_NOT_OBJECT")
        return
    var spec: Dictionary = parsed
    var selectors: Array = spec.get("selectors", [])
    var output_root := str(spec.get("output_root", "")).strip_edges()
    if selectors.size() != EXPECTED_SELECTORS.size() or output_root.is_empty():
        _fail("CAPTURE_SPEC_CARDINALITY_OR_OUTPUT_ROOT")
        return
    var normalized_output_root := output_root.replace("\\", "/").simplify_path()
    var normalized_project_root := ProjectSettings.globalize_path("res://").replace("\\", "/").simplify_path()
    if not normalized_output_root.is_absolute_path():
        _fail("CAPTURE_OUTPUT_ROOT_MUST_BE_ABSOLUTE")
        return
    if normalized_output_root.to_lower().begins_with(normalized_project_root.to_lower()):
        _fail("CAPTURE_OUTPUT_ROOT_MUST_BE_OUTSIDE_TEMP_PROJECT")
        return
    if not normalized_output_root.to_lower().contains("/artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1/"):
        _fail("CAPTURE_OUTPUT_ROOT_OUTSIDE_APPROVED_TEST_ONLY_NAMESPACE")
        return
    if DirAccess.dir_exists_absolute(normalized_output_root) or FileAccess.file_exists(normalized_output_root):
        _fail("CAPTURE_OUTPUT_ROOT_ALREADY_EXISTS")
        return
    output_root = normalized_output_root
    for i in range(EXPECTED_SELECTORS.size()):
        if typeof(selectors[i]) != TYPE_DICTIONARY:
            _fail("CAPTURE_SELECTOR_ROW_NOT_OBJECT:%s" % str(i))
            return
        var provided: Dictionary = selectors[i]
        var expected: Dictionary = EXPECTED_SELECTORS[i]
        for key in expected.keys():
            if provided.get(key) != expected[key]:
                _fail("CAPTURE_SELECTOR_CONTRACT_MISMATCH:%s:%s" % [str(i), str(key)])
                return

    var completed: Array[String] = []
    for selector_value in selectors:
        var selector: Dictionary = selector_value
        var selector_id := str(selector.get("selector_id", ""))
        var grammar := str(selector.get("grammar_id", ""))
        var gameplay_seed := int(selector.get("gameplay_seed", -1))
        var scene_rel := str(selector.get("scene_path", ""))
        var prototype_rel := str(selector.get("prototype_path", ""))
        var output_dir := output_root.path_join(selector_id)
        if selector_id.is_empty() or grammar.is_empty() or gameplay_seed < 0 or scene_rel.is_empty() or prototype_rel.is_empty():
            _fail("SELECTOR_FIELDS_MISSING:" + selector_id)
            return
        if scene_rel.begins_with("/") or scene_rel.contains("..") or prototype_rel.begins_with("/") or prototype_rel.contains(".."):
            _fail("SELECTOR_PATH_UNSAFE:" + selector_id)
            return
        if DirAccess.dir_exists_absolute(output_dir) or FileAccess.file_exists(output_dir):
            _fail("SELECTOR_OUTPUT_ALREADY_EXISTS:" + selector_id)
            return

        # Set existing C11-C seed/grammar overrides before loading the pinned scene.
        # Keep family-native music out of this silent first-frame visual proof.
        OS.set_environment("C11C_SEED", str(gameplay_seed))
        OS.set_environment("C11C_VISUAL_GRAMMAR", grammar)
        OS.set_environment("C11C_SHOW_FOOTER", "1")
        OS.set_environment("C11C_SOUND_ENABLED", "0")

        var scene_resource := load("res://" + scene_rel) as PackedScene
        if scene_resource == null:
            _fail("SOURCE_SCENE_LOAD_FAILED:" + selector_id)
            return

        # Explicit pixel target avoids root-window/DPI dimensions.
        var capture_viewport := SubViewport.new()
        capture_viewport.name = "C11E_L4_FixedViewport_" + selector_id.replace("-", "_")
        capture_viewport.size = Vector2i(WIDTH, HEIGHT)
        capture_viewport.disable_3d = true
        capture_viewport.transparent_bg = false
        capture_viewport.render_target_clear_mode = SubViewport.CLEAR_MODE_ALWAYS
        capture_viewport.render_target_update_mode = SubViewport.UPDATE_ALWAYS
        root.add_child(capture_viewport)

        var scene_instance := scene_resource.instantiate()
        if scene_instance == null:
            _fail("SOURCE_SCENE_INSTANTIATE_FAILED:" + selector_id)
            return
        capture_viewport.add_child(scene_instance)
        # Match the accepted L2 capture contract: _ready() materializes frame zero;
        # disable subsequent source-root process and physics processing before the first post-draw readback.
        scene_instance.set_process(false)
        scene_instance.set_physics_process(false)

        # Attempt 5: fail closed when a prototype script did not attach after a parse/preload failure.
        var attached_script: Script = scene_instance.get_script() as Script
        if attached_script == null:
            _fail("SOURCE_SCRIPT_NOT_ATTACHED_OR_PARSE_FAILED:" + selector_id)
            return
        var seed_value: Variant = scene_instance.get("_seed")
        if typeof(seed_value) != TYPE_INT:
            _fail("SCENE_SEED_NOT_INTEGER:" + selector_id)
            return
        var resolved_seed: int = seed_value
        var variation_value: Variant = scene_instance.get("_variation")
        if typeof(variation_value) != TYPE_DICTIONARY:
            _fail("SCENE_VARIATION_NOT_DICTIONARY:" + selector_id)
            return
        var variation: Dictionary = variation_value
        var resolved_grammar := str(variation.get("grammar_name", ""))
        if resolved_seed != gameplay_seed or resolved_grammar != grammar:
            _fail("SCENE_SELECTOR_IDENTITY_MISMATCH:" + selector_id)
            return
        if scene_instance.get_viewport() != capture_viewport:
            _fail("SCENE_NOT_IN_FIXED_CAPTURE_SUBVIEWPORT:" + selector_id)
            return

        await RenderingServer.frame_post_draw
        var viewport_size := capture_viewport.size
        if viewport_size != Vector2i(WIDTH, HEIGHT):
            _fail("SUBVIEWPORT_DIMENSIONS_MISMATCH:" + selector_id)
            return
        var image: Image = capture_viewport.get_texture().get_image()
        if image == null or image.is_empty() or image.get_width() != WIDTH or image.get_height() != HEIGHT:
            _fail("SUBVIEWPORT_IMAGE_INVALID:" + selector_id)
            return
        if image.get_format() != Image.FORMAT_RGBA8:
            _fail("IMAGE_FORMAT_NOT_RGBA8:" + selector_id)
            return
        var rgba := image.get_data()
        if rgba.size() != WIDTH * HEIGHT * 4:
            _fail("RGBA_BYTE_COUNT_MISMATCH:" + selector_id)
            return
        var rgb := PackedByteArray()
        rgb.resize(WIDTH * HEIGHT * 3)
        var src := 0
        var dst := 0
        while src < rgba.size():
            if rgba[src + 3] != 255:
                _fail("NON_OPAQUE_ALPHA_FOUND:" + selector_id)
                return
            rgb[dst] = rgba[src]
            rgb[dst + 1] = rgba[src + 1]
            rgb[dst + 2] = rgba[src + 2]
            src += 4
            dst += 3
        if rgb.size() != WIDTH * HEIGHT * 3:
            _fail("RGB24_BYTE_COUNT_MISMATCH:" + selector_id)
            return

        var dir_error := DirAccess.make_dir_recursive_absolute(output_dir)
        if dir_error != OK:
            _fail("OUTPUT_DIRECTORY_CREATE_FAILED:" + selector_id + ":" + str(dir_error))
            return
        var rgb_path := output_dir.path_join("source_frame.rgb24")
        var rgb_file := FileAccess.open(rgb_path, FileAccess.WRITE)
        if rgb_file == null:
            _fail("RGB24_OUTPUT_OPEN_FAILED:" + selector_id)
            return
        rgb_file.store_buffer(rgb)
        rgb_file.flush()
        rgb_file.close()
        var png_path := output_dir.path_join("source_frame.png")
        var png_error := image.save_png(png_path)
        if png_error != OK:
            _fail("SOURCE_PREVIEW_PNG_WRITE_FAILED:" + selector_id)
            return

        var metadata := {
            "schema": "C11E-E6-L4-DIRECT-RGB24-LOOP-SELECTOR-CAPTURE-V2",
            "status": "PASS_CAPTURED_ONE_DIRECT_RGB24_FRAME",
            "selector_id": selector_id,
            "family_id": str(selector.get("family_id", "")),
            "grammar_id": grammar,
            "gameplay_seed": gameplay_seed,
            "music_seed": int(selector.get("music_seed", -1)),
            "duration_seconds": int(selector.get("duration_seconds", 0)),
            "fps": int(selector.get("fps", 0)),
            "expected_video_frames": int(selector.get("duration_seconds", 0)) * int(selector.get("fps", 0)),
            "origin": str(selector.get("origin", "")),
            "r1p_index": int(selector.get("r1p_index", -1)),
            "r1p_receipt_sha256": str(selector.get("r1p_receipt_sha256", "")),
            "source_scene": scene_rel,
            "prototype_script": prototype_rel,
            "source_origin": "C11C_SCENE_DIRECT_VIEWPORT_RECAPTURE_NOT_HISTORICAL_MP4_FRAME",
            "frame_index": 0,
            "viewport_source": "FIXED_SUBVIEWPORT_NO_WINDOW_DPI_DEPENDENCY",
            "viewport_width": WIDTH,
            "viewport_height": HEIGHT,
            "source_image_format": "RGBA8",
            "source_rgba_bytes": rgba.size(),
            "alpha_all_opaque": true,
            "rgb_pixel_format": "RGB24",
            "rgb_stride_bytes": WIDTH * 3,
            "rgb_bytes": rgb.size(),
            "rgb_sha256": _sha256_bytes(rgb),
            "color_space": "UNDECLARED",
            "color_primaries": "UNDECLARED",
            "color_transfer": "UNDECLARED",
            "color_transform_applied": false,
            "channel_operation": "BYTE_EXACT_RGBA8_TO_RGB24_CHANNEL_EXTRACTION_ALPHA_VERIFIED_OPAQUE",
            "historical_mp4_consumed": false,
            "audio_generated": false,
            "ffmpeg_invoked": false,
            "ffprobe_invoked": false,
            "mux_invoked": false
        }
        var metadata_path := output_dir.path_join("capture_metadata.json")
        var metadata_file := FileAccess.open(metadata_path, FileAccess.WRITE)
        if metadata_file == null:
            _fail("METADATA_OUTPUT_OPEN_FAILED:" + selector_id)
            return
        metadata_file.store_string(JSON.stringify(metadata, "\t") + "\n")
        metadata_file.flush()
        metadata_file.close()
        completed.append(selector_id)
        print("C11E_L4_SELECTOR_CAPTURE=PASS/" + selector_id)
        print("RGB24_SHA256/" + selector_id + "=" + str(metadata["rgb_sha256"]))

        capture_viewport.render_target_update_mode = SubViewport.UPDATE_DISABLED
        capture_viewport.queue_free()
        await process_frame

    var summary := {
        "schema": "C11E-E6-L4-SIX-SELECTOR-GODOT-CAPTURE-SUMMARY-V2",
        "status": "PASS_CAPTURED_SIX_DIRECT_RGB24_FRAMES",
        "selector_ids": completed,
        "captured_count": completed.size(),
        "godot_capture_processes": 1,
        "qimage_compositions": 0,
        "historical_mp4_consumed": false,
        "audio_generated": false,
        "ffmpeg_invoked": false,
        "ffprobe_invoked": false,
        "mux_invoked": false
    }
    var summary_path := output_root.path_join("godot_capture_summary.json")
    var summary_file := FileAccess.open(summary_path, FileAccess.WRITE)
    if summary_file == null:
        _fail("SUMMARY_OUTPUT_OPEN_FAILED")
        return
    summary_file.store_string(JSON.stringify(summary, "\t") + "\n")
    summary_file.flush()
    summary_file.close()
    print("C11E_L4_CAPTURE=PASS/6_OF_6_DIRECT_RGB24_FRAMES")
    print("GODOT=1; QIMAGE=0; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0")
    quit(0)
