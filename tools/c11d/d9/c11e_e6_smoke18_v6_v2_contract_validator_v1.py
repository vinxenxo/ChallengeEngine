#!/usr/bin/env python3
"""Read-only exact-hash and gate-consistency validator for Smoke18 Policy V6 / Contract V2."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
from typing import Any

EXPECTED_POLICY_SHA256 = "246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d"
EXPECTED_CONTRACT_SHA256 = "cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a"
EXPECTED_BINDING_SHA256 = "ff6a9d9db869bf6678ba69b71add762861c221915daa6bf3c424dd72c1e4a7d5"
POLICY_REL = Path("docs/current/e/smoke18/20261210/C11E_D4_8_SMOKE18_VISUAL_SUCCESSOR_POLICY_DRAFT_V6_20261212.json")
CONTRACT_REL = Path("docs/current/e/smoke18/20261210/C11E_SMOKE18_LOOP_DRILL_OUTPUT_CONTRACT_V2_20261212.json")
BINDING_REL = Path("docs/current/e/smoke18/20261210/C11E_SMOKE18_EXACT_HASH_APPROVAL_BINDING_V2_20261212.json")

def sha256_file(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def _get(obj:dict, path:str, default=None):
    cur:Any=obj
    for part in path.split("."):
        if not isinstance(cur,dict) or part not in cur: return default
        cur=cur[part]
    return cur

def validate_objects(policy:dict, contract:dict, binding:dict) -> list[str]:
    errors=[]
    def eq(label,actual,expected):
        if actual != expected: errors.append(f"{label}: expected {expected!r}; got {actual!r}")
    eq("policy.policy_id",policy.get("policy_id"),"C11E_E6_SMOKE18_VISUAL_SUCCESSOR_POLICY_DRAFT_V6_20261212")
    eq("contract.schema",contract.get("schema"),"C11E-E6-SMOKE18-LOOP-DRILL-OUTPUT-CONTRACT-DRAFT-V2")
    eq("policy.output_contract.sha256",_get(policy,"output_contract.sha256"),EXPECTED_CONTRACT_SHA256)
    eq("policy.matrix.sha256",_get(policy,"matrix_identity.file_sha256"),"aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f")
    eq("policy.matrix.root",_get(policy,"matrix_identity.canonical_row_root_identity_sha256"),"7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9")
    eq("policy.exception.scope",_get(policy,"exception_boundary.scope"),"SMOKE18_ONLY")
    eq("policy.exception.rows",_get(policy,"exception_boundary.rows"),18)
    eq("policy.exception.purpose",_get(policy,"exception_boundary.purpose"),"TEST_ONLY")
    eq("policy.immutable.D4_8",_get(policy,"successor_relationship.immutable_original.sha256"),"0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07")
    eq("policy.predecessor.V5",_get(policy,"successor_relationship.approved_predecessor.sha256"),"28198f9b25bed1c0f092dced8c8c44054a6dcdf0062986fb8ce4096c9127be57")
    eq("contract.predecessor.V1",_get(contract,"source_contract_predecessor.sha256"),"c7e1644068d916a2bbf97ea6885eea50814abe9ff4b66fb834961887c9f869de")
    eq("policy.governance.G4_authorized",_get(policy,"governance.G4_authorized"),False)
    eq("policy.governance.G5_authorized",_get(policy,"governance.G5_authorized"),False)
    eq("policy.governance.E6_ACCEPTED",_get(policy,"governance.E6_ACCEPTED"),"0/18")
    eq("policy.governance.release_authority",_get(policy,"governance.release_authority"),"NONE")
    eq("contract.governance.G4_authorized",_get(contract,"governance.G4_authorized"),False)
    eq("contract.governance.G5_authorized",_get(contract,"governance.G5_authorized"),False)
    eq("contract.governance.E6_ACCEPTED",_get(contract,"governance.E6_ACCEPTED"),"0/18")
    eq("contract.governance.release_authority",_get(contract,"governance.release_authority"),"NONE")
    eq("policy.challenge.nested",_get(policy,"permitted_after_all_authorizations.challenge.nested_processes"),18)
    eq("policy.challenge.auths",_get(policy,"permitted_after_all_authorizations.challenge.runtime_authorizations_currently_granted"),0)
    eq("policy.challenge.retries",_get(policy,"permitted_after_all_authorizations.challenge.automatic_retries"),False)
    eq("policy.drill.method",_get(policy,"permitted_after_all_authorizations.visual_drill.frame_acquisition_route"),"ESTABLISHED_FFMPEG_CLI_DECODE_ONLY_RGB24_RAWVIDEO_STDOUT_PIPE_TO_IN_MEMORY_QIMAGE")
    drill_ff=_get(policy,"permitted_after_all_authorizations.visual_drill.ffmpeg_g4_allowance",{})
    eq("policy.drill.ffmpeg.invocations",drill_ff.get("invocations"),6)
    eq("policy.drill.ffmpeg.concurrency",drill_ff.get("max_concurrency"),1)
    eq("policy.drill.ffmpeg.output",drill_ff.get("output"),"RAWVIDEO_RGB24_STDOUT_PIPE_ONLY")
    eq("policy.drill.ffmpeg.filesystem_outputs",drill_ff.get("filesystem_media_outputs"),False)
    eq("policy.drill.ffmpeg.version_pin",drill_ff.get("exact_executable_version_sha256_argv"),"MUST_BE_PINNED_IN_FINAL_G4_MANIFEST_FROM_ESTABLISHED_RUNNER")
    eq("policy.loop.source",_get(policy,"permitted_after_all_authorizations.visual_loop.source_branch"),"LSEQ_DIRECT_CAPTURE_ONLY")
    eq("policy.loop.frames",_get(policy,"permitted_after_all_authorizations.visual_loop.total_frames"),3990)
    eq("policy.loop.text_color",_get(policy,"permitted_after_all_authorizations.visual_loop.text_color"),"UNDECLARED_NO_INFERENCE")
    eq("policy.loop.composition_block",_get(policy,"permitted_after_all_authorizations.visual_loop.composition_blocked_until_text_color_source_approved"),True)
    # Exact-hash approval binding is independent and supersedes only the historical draft status fields.
    if binding.get("schema") != "C11E-SMOKE18-APPROVAL-BINDING-RECORD-V2": errors.append("binding.schema: invalid")
    approvals=binding.get("approvals",[])
    by_id={x.get("id"):x for x in approvals if isinstance(x,dict)}
    for key,artifact,digest in [
        ("P10","Smoke18 Loop/Drill G4 Output Contract V2",EXPECTED_CONTRACT_SHA256),
        ("P11","C11E D4.8 Smoke18 Visual Successor Policy V6",EXPECTED_POLICY_SHA256),
    ]:
        row=by_id.get(key,{})
        eq(f"binding.{key}.artifact",row.get("artifact"),artifact)
        eq(f"binding.{key}.sha256",row.get("sha256"),digest)
        eq(f"binding.{key}.decision",row.get("decision"),"APPROVED_BY_OPERATOR_EXACT_HASH")
    eq("binding.P08",_get(binding,"current_gate_disposition.P08_LOOP_TEXT_COLOR"),"OPEN_BLOCKING_LOOP_PIXEL_COMPOSITION")
    eq("binding.P09",_get(binding,"current_gate_disposition.P09_D_ONLY_QIMAGE_COMPOSITOR"),"OPEN_IMPLEMENTATION_AND_FOCUSED_TESTS_REQUIRED")
    eq("binding.P12",_get(binding,"current_gate_disposition.P12_FINAL_G4_MANIFEST"),"OPEN_NOT_YET_PUBLISHED")
    eq("binding.P13",_get(binding,"current_gate_disposition.P13_CHALLENGE_INDIVIDUAL_AUTHORIZATIONS"),"0_OF_18_PENDING")
    eq("binding.P14",_get(binding,"current_gate_disposition.P14_G4_ONE_SHOT"),"NOT_APPROVED")
    eq("binding.G4",_get(binding,"current_gate_disposition.G4"),"BLOCKED")
    eq("binding.G5",_get(binding,"current_gate_disposition.G5"),"NOT_AUTHORIZED")
    # Contract output frame and family cardinalities.
    eq("contract.frame.format",_get(contract,"canonical_frame_representation.normalized_pixel_format"),"QImage::Format_RGBA8888")
    eq("contract.frame.width",_get(contract,"canonical_frame_representation.width"),720)
    eq("contract.frame.height",_get(contract,"canonical_frame_representation.height"),1280)
    eq("contract.global.rows",_get(contract,"global_output.top_level_rows"),18)
    eq("contract.global.receipts",_get(contract,"global_output.row_receipts"),18)
    eq("contract.drill.rows",_get(contract,"drill.rows"),6)
    eq("contract.drill.total_frames",_get(contract,"drill.total_frames"),4380)
    eq("contract.drill.samples",_get(contract,"drill.review_sample_rule.png_total"),54)
    eq("contract.loop.rows",_get(contract,"loop.rows"),6)
    eq("contract.loop.total_frames",_get(contract,"loop.total_frames"),3990)
    eq("contract.loop.samples",_get(contract,"loop.review_sample_rule.png_total"),18)
    challenge_pngs=_get(policy,"permitted_after_all_authorizations.challenge.png_captures")
    eq("contract.challenge.review_pngs",challenge_pngs,234)
    eq("contract.global.review_pngs",challenge_pngs + int(_get(contract,"loop.review_sample_rule.png_total",0)) + int(_get(contract,"drill.review_sample_rule.png_total",0)),306)
    # Explicitly disallow Foundation route and any G4 audio/mux/encode.
    forbidden=drill_ff.get("outside_scope","")
    for token in ("FFPROBE","AUDIO_DECODE","AAC_EXTRACTION","MUX","G5","PRODUCTION","RELEASE"):
        if token not in forbidden: errors.append(f"policy.drill.ffmpeg.outside_scope missing {token}")
    forbid_alts=_get(contract,"drill.decoder_route.forbidden_alternatives",[])
    if "Media Foundation or other new Foundation decoder route" not in forbid_alts:
        errors.append("contract.drill.decoder_route: Foundation alternative not explicitly forbidden")
    eq("contract.failure.retry",_get(contract,"failure_and_retry.same_run_retry"),"PROHIBITED")
    return errors

def validate_paths(root:Path)->dict:
    paths={"policy":root/POLICY_REL,"contract":root/CONTRACT_REL,"binding":root/BINDING_REL}
    for k,p in paths.items():
        if not p.is_file(): raise FileNotFoundError(f"{k.upper()}_FILE_MISSING:{p}")
    actual={k:sha256_file(p) for k,p in paths.items()}
    if actual["policy"] != EXPECTED_POLICY_SHA256: raise ValueError(f"POLICY_SHA256_MISMATCH:{actual['policy']}")
    if actual["contract"] != EXPECTED_CONTRACT_SHA256: raise ValueError(f"CONTRACT_SHA256_MISMATCH:{actual['contract']}")
    if actual["binding"] != EXPECTED_BINDING_SHA256: raise ValueError(f"BINDING_SHA256_MISMATCH:{actual['binding']}")
    objects={k:json.loads(p.read_text(encoding="utf-8-sig")) for k,p in paths.items()}
    errors=validate_objects(objects["policy"],objects["contract"],objects["binding"])
    if errors: raise ValueError("CONTRACT_INVARIANT_FAILURES:"+" | ".join(errors))
    return {"status":"PASS_POLICY_V6_CONTRACT_V2_EXACT_HASH_AND_APPROVAL_BINDING","sha256":actual,"checks":39,"P10":"APPROVED_EXACT_HASH","P11":"APPROVED_EXACT_HASH","P08":"OPEN_BLOCKING","P09":"OPEN","P12":"OPEN","P13":"0_OF_18","P14":"NOT_APPROVED","G4":"BLOCKED","G5":"NOT_AUTHORIZED","E6_ACCEPTED":"0/18","release_authority":"NONE","runtime_invoked":False,"writes":0}

def main()->int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root",default=".")
    args=parser.parse_args()
    try:
        result=validate_paths(Path(args.project_root).resolve())
    except Exception as exc:
        print(json.dumps({"status":"FAIL_CLOSED","error":f"{type(exc).__name__}:{exc}","runtime_invoked":False,"writes":0},ensure_ascii=False,indent=2))
        return 2
    print(json.dumps(result,ensure_ascii=False,indent=2))
    print("SMOKE18_V6_V2_CONTRACT_VALIDATOR=PASS")
    return 0
if __name__=="__main__": raise SystemExit(main())
