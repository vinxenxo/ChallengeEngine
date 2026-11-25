extends SceneTree

const WIDTH := 720
const HEIGHT := 1280
const FPS := 30
const PTS_STEP := 512
const TIME_BASE := "1/15360"
const EXPECTED_SELECTORS := [
    {"selector_id":"E6-L-01","family_id":"c11c_fractal_bloom_v1","grammar_id":"radial_bloom","gameplay_seed":100006,"music_seed":500006,"duration_seconds":22,"frame_count":660,"scene_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.tscn","prototype_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.gd","renderer_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomRenderer.gd"},
    {"selector_id":"E6-L-02","family_id":"c11c_geometric_waves_v1","grammar_id":"harmonic_membrane","gameplay_seed":100001,"music_seed":500001,"duration_seconds":23,"frame_count":690,"scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd","renderer_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesRenderer.gd"},
    {"selector_id":"E6-L-03","family_id":"c11c_invisible_forces_v1","grammar_id":"dipole_field","gameplay_seed":100021,"music_seed":500021,"duration_seconds":22,"frame_count":660,"scene_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.tscn","prototype_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.gd","renderer_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesRenderer.gd"},
    {"selector_id":"E6-L-04","family_id":"c11c_living_particles_v1","grammar_id":"swarm","gameplay_seed":100016,"music_seed":500016,"duration_seconds":20,"frame_count":600,"scene_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.tscn","prototype_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.gd","renderer_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesRenderer.gd"},
    {"selector_id":"E6-L-05","family_id":"c11c_sacred_symmetry_v1","grammar_id":"astrolabe","gameplay_seed":100011,"music_seed":500011,"duration_seconds":23,"frame_count":690,"scene_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.tscn","prototype_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.gd","renderer_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryRenderer.gd"},
    {"selector_id":"E6-L-06","family_id":"c11c_geometric_waves_v1","grammar_id":"interference_plane","gameplay_seed":100002,"music_seed":500002,"duration_seconds":23,"frame_count":690,"scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd","renderer_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesRenderer.gd"}
]

func _initialize() -> void:
    call_deferred("_capture_all")

func _fail(code: String) -> void:
    print("C11E_LOOP_FULL_SEQUENCE=BLOCKED/" + code)
    quit(2)

func _read_json(path: String) -> Variant:
    if not FileAccess.file_exists(path):
        return null
    var file := FileAccess.open(path, FileAccess.READ)
    if file == null:
        return null
    var parsed: Variant = JSON.parse_string(file.get_as_text())
    file.close()
    return parsed

func _sha256_bytes(data: PackedByteArray) -> String:
    var context := HashingContext.new()
    if context.start(HashingContext.HASH_SHA256) != OK:
        return ""
    context.update(data)
    return context.finish().hex_encode()

func _capture_all() -> void:
    var spec_path := OS.get_environment("C11E_LOOP_SEQUENCE_CAPTURE_SPEC").strip_edges()
    var spec_value: Variant = _read_json(spec_path)
    if typeof(spec_value) != TYPE_DICTIONARY:
        _fail("CAPTURE_SPEC_MISSING_OR_INVALID")
        return
    var spec: Dictionary = spec_value
    if spec.get("schema") != "C11E-E6-LOOP-FULL-TIMEBASE-CAPTURE-SPEC-V1":
        _fail("CAPTURE_SPEC_SCHEMA_MISMATCH")
        return
    var output_root := str(spec.get("source_output_root", "")).strip_edges().replace("\\", "/").simplify_path()
    if output_root.is_empty() or not output_root.is_absolute_path():
        _fail("SOURCE_OUTPUT_ROOT_MUST_BE_ABSOLUTE")
        return
    var project_root := ProjectSettings.globalize_path("res://").replace("\\", "/").simplify_path()
    if output_root.to_lower().begins_with(project_root.to_lower()):
        _fail("SOURCE_OUTPUT_ROOT_MUST_BE_OUTSIDE_TEMP_PROJECT")
        return
    if not output_root.to_lower().contains("/artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1/"):
        _fail("SOURCE_OUTPUT_ROOT_OUTSIDE_TEST_ONLY_NAMESPACE")
        return
    if not DirAccess.dir_exists_absolute(output_root):
        _fail("SOURCE_OUTPUT_ROOT_NOT_PRECREATED")
        return
    var selectors: Array = spec.get("selectors", [])
    if selectors.size() != EXPECTED_SELECTORS.size():
        _fail("SELECTOR_CARDINALITY_MISMATCH")
        return
    for selector_index in range(EXPECTED_SELECTORS.size()):
        if typeof(selectors[selector_index]) != TYPE_DICTIONARY:
            _fail("SELECTOR_ROW_NOT_OBJECT")
            return
        var supplied: Dictionary = selectors[selector_index]
        var expected: Dictionary = EXPECTED_SELECTORS[selector_index]
        for key in expected.keys():
            if supplied.get(key) != expected[key]:
                _fail("SELECTOR_CONTRACT_MISMATCH:%s:%s" % [str(selector_index), str(key)])
                return
        if int(supplied.get("pts_step", -1)) != PTS_STEP or str(supplied.get("time_base", "")) != TIME_BASE:
            _fail("SELECTOR_TIMEBASE_MISMATCH:%s" % str(selector_index))
            return

    var completed: Array = []
    var total_frames := 0
    for selector_value in selectors:
        var selector: Dictionary = selector_value
        var result: Dictionary = await _capture_selector(selector, output_root)
        if not bool(result.get("ok", false)):
            return
        completed.append(result)
        total_frames += int(result.get("frame_count", 0))
        print("LOOP_SEQUENCE_CAPTURE=PASS/%s/%s" % [str(result.get("selector_id", "")), str(result.get("frame_count", 0))])

    if total_frames != 3990:
        _fail("TOTAL_FRAME_COUNT_MISMATCH:%s" % str(total_frames))
        return
    var summary := {
        "schema":"C11E-E6-LOOP-FULL-TIMEBASE-GODOT-CAPTURE-SUMMARY-V1",
        "status":"PASS_SIX_DIRECT_SCENE_SOURCE_PNG_SEQUENCES_TEST_ONLY",
        "selector_ids":["E6-L-01","E6-L-02","E6-L-03","E6-L-04","E6-L-05","E6-L-06"],
        "selectors":completed,
        "selector_count":completed.size(),
        "captured_frame_count":total_frames,
        "fps":FPS,
        "time_base":TIME_BASE,
        "pts_step":PTS_STEP,
        "source_origin":"C11C_SCENE_DIRECT_SUBVIEWPORT_CAPTURE_NOT_HISTORICAL_MP4_DECODE",
        "manual_frame_driver":true,
        "source_root_process_disabled":true,
        "editorial_frame_index_driven":true,
        "colorimetry":"UNDECLARED",
        "color_transform_applied":false,
        "historical_mp4_decoded":false,
        "audio_generated":false,
        "ffmpeg_invocations":0,
        "ffprobe_invocations":0,
        "mux_invocations":0,
        "dispatch_invocations":0,
        "batch_id_created":false,
        "smoke18":false,
        "e6_accepted":0,
        "release_authority":"NONE"
    }
    var summary_path := output_root.path_join("godot_capture_summary.json")
    var summary_file := FileAccess.open(summary_path, FileAccess.WRITE)
    if summary_file == null:
        _fail("CAPTURE_SUMMARY_OPEN_FAILED")
        return
    summary_file.store_string(JSON.stringify(summary, "\t") + "\n")
    summary_file.flush()
    summary_file.close()
    print("C11E_LOOP_FULL_SEQUENCE_CAPTURE=PASS/6_OF_6")
    print("SOURCE_FRAMES=3990; FPS=30; PTS_STEP=512; TIME_BASE=1/15360")
    print("AUDIO=OFF; FFMPEG=OFF; FFPROBE=OFF; MUX=OFF; DISPATCH=OFF")
    quit(0)

func _capture_selector(selector: Dictionary, output_root: String) -> Dictionary:
    var selector_id := str(selector.get("selector_id", ""))
    var grammar := str(selector.get("grammar_id", ""))
    var gameplay_seed := int(selector.get("gameplay_seed", -1))
    var expected_frames := int(selector.get("frame_count", 0))
    var duration_seconds := int(selector.get("duration_seconds", 0))
    var scene_rel := str(selector.get("scene_path", ""))
    var prototype_rel := str(selector.get("prototype_path", ""))
    var renderer_rel := str(selector.get("renderer_path", ""))
    if selector_id.is_empty() or gameplay_seed < 0 or expected_frames != duration_seconds * FPS:
        _fail("SELECTOR_FIELDS_INVALID:" + selector_id)
        return {"ok":false}
    var selector_output := output_root.path_join(selector_id)
    if DirAccess.dir_exists_absolute(selector_output) or FileAccess.file_exists(selector_output):
        _fail("SELECTOR_OUTPUT_ALREADY_EXISTS:" + selector_id)
        return {"ok":false}
    if DirAccess.make_dir_recursive_absolute(selector_output) != OK:
        _fail("SELECTOR_OUTPUT_CREATE_FAILED:" + selector_id)
        return {"ok":false}

    OS.set_environment("C11C_SEED", str(gameplay_seed))
    OS.set_environment("C11C_VISUAL_GRAMMAR", grammar)
    OS.set_environment("C11C_DURATION_SECONDS", str(duration_seconds))
    OS.set_environment("C11C_SHOW_FOOTER", "1")
    OS.set_environment("C11C_SOUND_ENABLED", "0")
    OS.set_environment("C11C_AUTHORING_OUTPUT_PATH", selector_output.path_join("isolated_authoring_snapshot.json"))

    var scene_resource := load("res://" + scene_rel) as PackedScene
    if scene_resource == null:
        _fail("SOURCE_SCENE_LOAD_FAILED:" + selector_id)
        return {"ok":false}
    var capture_viewport := SubViewport.new()
    capture_viewport.name = "C11E_LoopFullSequence_" + selector_id.replace("-", "_")
    capture_viewport.size = Vector2i(WIDTH, HEIGHT)
    capture_viewport.disable_3d = true
    capture_viewport.transparent_bg = false
    capture_viewport.render_target_clear_mode = SubViewport.CLEAR_MODE_ALWAYS
    capture_viewport.render_target_update_mode = SubViewport.UPDATE_DISABLED
    root.add_child(capture_viewport)

    var scene_instance := scene_resource.instantiate()
    if scene_instance == null:
        _fail("SOURCE_SCENE_INSTANTIATE_FAILED:" + selector_id)
        return {"ok":false}
    capture_viewport.add_child(scene_instance)
    scene_instance.set_process(false)
    scene_instance.set_physics_process(false)
    var prototype_script := scene_instance.get_script() as Script
    if prototype_script == null or prototype_script.resource_path != "res://" + prototype_rel:
        _fail("SCENE_PROTOTYPE_SCRIPT_PIN_MISMATCH:" + selector_id)
        return {"ok":false}

    var resolved_seed := int(scene_instance.get("_seed"))
    var variation_value: Variant = scene_instance.get("_variation")
    if typeof(variation_value) != TYPE_DICTIONARY:
        _fail("SCENE_VARIATION_NOT_DICTIONARY:" + selector_id)
        return {"ok":false}
    var variation: Dictionary = variation_value
    var resolved_grammar := str(variation.get("grammar_name", ""))
    var resolved_frames := int(scene_instance.get("_frame_count"))
    if resolved_seed != gameplay_seed or resolved_grammar != grammar or resolved_frames != expected_frames:
        _fail("SCENE_SELECTOR_IDENTITY_OR_FRAME_COUNT_MISMATCH:%s:%s:%s" % [selector_id, resolved_grammar, str(resolved_frames)])
        return {"ok":false}
    if scene_instance.get_viewport() != capture_viewport:
        _fail("SCENE_NOT_IN_FIXED_SUBVIEWPORT:" + selector_id)
        return {"ok":false}
    var renderer_value: Variant = scene_instance.get("_renderer")
    if renderer_value == null or not (renderer_value is Node2D) or not renderer_value.has_method("set_frame"):
        _fail("SCENE_RENDERER_INVALID:" + selector_id)
        return {"ok":false}
    var renderer := renderer_value as Node2D
    var renderer_script := renderer.get_script() as Script
    if renderer_script == null or renderer_script.resource_path != "res://" + renderer_rel:
        _fail("SCENE_RENDERER_SCRIPT_PIN_MISMATCH:" + selector_id)
        return {"ok":false}
    var editorial_layer: Variant = scene_instance.get("_editorial_layer")
    var editorial_model_value: Variant = scene_instance.get("_editorial_model")
    if editorial_layer == null or not editorial_layer.has_method("apply_render_model") or typeof(editorial_model_value) != TYPE_DICTIONARY:
        _fail("SCENE_EDITORIAL_LAYER_OR_MODEL_INVALID:" + selector_id)
        return {"ok":false}
    var editorial_model: Dictionary = editorial_model_value
    if int(editorial_model.get("editorial_frame_count", -1)) != expected_frames:
        _fail("EDITORIAL_FRAME_COUNT_MISMATCH:" + selector_id)
        return {"ok":false}
    var seed_phase := float(scene_instance.call("_seed_phase", gameplay_seed))
    var loop_cycles := float(variation.get("loop_cycles", 0.0))
    var source_frames_dir := selector_output.path_join("source_frames")
    if DirAccess.make_dir_recursive_absolute(source_frames_dir) != OK:
        _fail("SOURCE_FRAMES_DIR_CREATE_FAILED:" + selector_id)
        return {"ok":false}
    var frame_manifest_path := selector_output.path_join("source_frames.jsonl")
    var frame_manifest := FileAccess.open(frame_manifest_path, FileAccess.WRITE)
    if frame_manifest == null:
        _fail("SOURCE_FRAME_MANIFEST_OPEN_FAILED:" + selector_id)
        return {"ok":false}

    for frame_index in range(expected_frames):
        scene_instance.set("_frame_index", frame_index)
        renderer.call("set_frame", frame_index, expected_frames, seed_phase, loop_cycles)
        editorial_model["editorial_frame_index"] = frame_index
        editorial_model["editorial_frame_count"] = expected_frames
        scene_instance.set("_editorial_model", editorial_model)
        editorial_layer.call("apply_render_model", editorial_model)
        capture_viewport.render_target_update_mode = SubViewport.UPDATE_ONCE
        await RenderingServer.frame_post_draw

        var image: Image = capture_viewport.get_texture().get_image()
        if image == null or image.is_empty():
            _fail("SUBVIEWPORT_IMAGE_EMPTY:%s:%s" % [selector_id, str(frame_index)])
            return {"ok":false}
        if image.get_width() != WIDTH or image.get_height() != HEIGHT or image.get_format() != Image.FORMAT_RGBA8:
            _fail("SUBVIEWPORT_IMAGE_FORMAT_OR_DIMENSIONS_MISMATCH:%s:%s" % [selector_id, str(frame_index)])
            return {"ok":false}
        if image.detect_alpha() != Image.ALPHA_NONE:
            _fail("SUBVIEWPORT_ALPHA_NOT_FULLY_OPAQUE:%s:%s:%s" % [selector_id, str(frame_index), str(image.detect_alpha())])
            frame_manifest.close()
            return {"ok":false}
        var rgb_image: Image = image.duplicate() as Image
        if rgb_image == null or rgb_image.is_empty():
            _fail("SOURCE_RGB24_DUPLICATE_FAILED:%s:%s" % [selector_id, str(frame_index)])
            frame_manifest.close()
            return {"ok":false}
        rgb_image.convert(Image.FORMAT_RGB8)
        if rgb_image.get_format() != Image.FORMAT_RGB8:
            _fail("SOURCE_RGB24_CONVERSION_FORMAT_MISMATCH:%s:%s" % [selector_id, str(frame_index)])
            frame_manifest.close()
            return {"ok":false}
        var source_rgb24: PackedByteArray = rgb_image.get_data()
        if source_rgb24.size() != WIDTH * HEIGHT * 3:
            _fail("SOURCE_RGB24_BYTE_COUNT_MISMATCH:%s:%s" % [selector_id, str(frame_index)])
            frame_manifest.close()
            return {"ok":false}
        var source_rgb24_sha256 := _sha256_bytes(source_rgb24)
        if source_rgb24_sha256.is_empty():
            _fail("SOURCE_RGB24_HASH_FAILED:%s:%s" % [selector_id, str(frame_index)])
            frame_manifest.close()
            return {"ok":false}
        var frame_name := "frame_%08d.png" % frame_index
        var png_path := source_frames_dir.path_join(frame_name)
        if image.save_png(png_path) != OK:
            _fail("SOURCE_FRAME_PNG_WRITE_FAILED:%s:%s" % [selector_id, str(frame_index)])
            frame_manifest.close()
            return {"ok":false}
        var frame_record := {
            "frame_index":frame_index,
            "pts":frame_index * PTS_STEP,
            "duration_ticks":PTS_STEP,
            "time_base":TIME_BASE,
            "source_png_path":"source_frames/" + frame_name,
            "source_rgb24_sha256":source_rgb24_sha256,
            "source_rgb24_bytes":WIDTH * HEIGHT * 3,
            "source_width":WIDTH,
            "source_height":HEIGHT,
            "source_pixel_format":"RGB24",
            "source_capture_format":"RGBA8",
            "source_alpha":"OPAQUE"
        }
        frame_manifest.store_line(JSON.stringify(frame_record))
        if frame_index == 0:
            print("LOOP_SEQUENCE_FRAME_ZERO_CAPTURED=" + selector_id)
        if (frame_index + 1) % 60 == 0 or frame_index + 1 == expected_frames:
            frame_manifest.flush()
            print("LOOP_SEQUENCE_PROGRESS=%s/%s/%s" % [selector_id, str(frame_index + 1), str(expected_frames)])

    frame_manifest.flush()
    frame_manifest.close()

    var selector_summary := {
        "selector_id":selector_id,
        "family_id":str(selector.get("family_id", "")),
        "grammar_id":grammar,
        "gameplay_seed":gameplay_seed,
        "music_seed":int(selector.get("music_seed", -1)),
        "duration_seconds":duration_seconds,
        "fps":FPS,
        "frame_count":expected_frames,
        "time_base":TIME_BASE,
        "pts_start":0,
        "pts_step":PTS_STEP,
        "source_frames_dir":selector_id + "/source_frames",
        "source_frame_manifest":selector_id + "/source_frames.jsonl",
        "renderer_script":"res://" + renderer_rel,
        "prototype_script":"res://" + str(selector.get("prototype_path", "")),
        "manual_frame_driver":true,
        "root_process_disabled":true,
        "editorial_frame_index_driven":true,
        "source_png_format":"PNG_RGBA8_OPAQUE",
        "colorimetry":"UNDECLARED",
        "color_transform_applied":false
    }
    var summary_path := selector_output.path_join("source_sequence_metadata.json")
    var summary_file := FileAccess.open(summary_path, FileAccess.WRITE)
    if summary_file == null:
        _fail("SELECTOR_SEQUENCE_METADATA_OPEN_FAILED:" + selector_id)
        return {"ok":false}
    summary_file.store_string(JSON.stringify(selector_summary, "\t") + "\n")
    summary_file.flush()
    summary_file.close()

    capture_viewport.render_target_update_mode = SubViewport.UPDATE_DISABLED
    scene_instance.queue_free()
    capture_viewport.queue_free()
    await process_frame
    return {"ok":true,"selector_id":selector_id,"frame_count":expected_frames,"duration_seconds":duration_seconds,"fps":FPS,"time_base":TIME_BASE,"pts_step":PTS_STEP}
