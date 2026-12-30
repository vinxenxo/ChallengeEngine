extends Node

## V2 static candidate. Main.tscn remains the only Challenge scene/renderer.
## This wrapper never creates or supervises a process.

const OBSERVER_SCRIPT: Script = preload(
    "res://tools/c11d/e6/challenge_viewport_capture_v3/C11DEChallengeViewportFramePostDrawObserverV3.gd"
)


func _ready() -> void:
    var main_node: Node = get_node_or_null("Main") as Node
    if main_node == null:
        push_error("C11DE_CAPTURE_V2_MAIN_SCENE_MISSING")
        get_tree().quit(1)
        return

    var observer: Node = OBSERVER_SCRIPT.new() as Node
    if observer == null:
        push_error("C11DE_CAPTURE_V2_OBSERVER_INSTANTIATION_FAILED")
        get_tree().quit(1)
        return

    observer.name = "FramePostDrawObserverV2"
    add_child(observer)

    var configured: Dictionary = observer.call(
        "configure_and_start",
        main_node,
        OS.get_cmdline_user_args()
    )
    if not bool(configured.get("success", false)):
        push_error(
            "C11DE_CAPTURE_V2_OBSERVER_CONFIG_FAILED: "
            + str(configured.get("error", "unknown"))
        )
        get_tree().quit(1)
        return

    print("C11DE_VIEWPORT_FRAME_CAPTURE_V2_ARMED=" + JSON.stringify(configured))
