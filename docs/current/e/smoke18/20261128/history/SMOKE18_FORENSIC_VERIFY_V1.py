#!/usr/bin/env python3
"""Read-only evidence reconciliation for Smoke18, against a supplied checkout ZIP extract.
No Godot, FFmpeg, FFprobe, media production, checkout writes, or git operations.
"""
from __future__ import annotations
import argparse, collections, hashlib, json, os, sys, zipfile, importlib.util, copy
from pathlib import Path

EXPECTED = {
    "c11c": "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953",
    "d4_8": "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07",
    "g0_receipt": "a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4",
    "g3_receipt": "f34b9b7fbd9fc822e686e82f0567b4a2d0e30bd1dd3ad76a8a1b55e08b488e9e",
    "g2_receipt": "cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94",
    "g2_report": "010304359ad609f73142c773c9cc8e9bf3e6ec6f820e723dec1947e5a9916bd5",
    "lseq_receipt": "054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f",
    "lseq_report": "6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6",
    "drill_readback_receipt": "04ea287ac6043a12de7aa2e0b7d0dee5847ed0dd69e3ebd534fe15b289f52867",
}
DRILL_ROWS = [
    ("E6-DR-01", "artifacts/production/c11e/E4C-TRK-T2-6239dd21/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83131, "f95e9b4e787f1b4f7db79b92428324f6de662ade55b260c7692d4440e2967ee7"),
    ("E6-DR-02", "artifacts/production/c11e/E4C-PRS-T1-b3abbe94/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83156, "57206b4560b917c7a7fe5e738c5afd5d900d293e01c99fcd554f0926acc6eee7"),
    ("E6-DR-03", "artifacts/production/c11e/E4C-SAC-T1-57fdf44b/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83133, "930ba103153fbca0226a0b7abd1226b46dfd3c2e523204e83e6cb39f1282e606"),
    ("E6-DR-04", "artifacts/production/c11e/E4C-PSC-T1-b342a227/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83256, "eb290666163df0e89daac9c683a95a39c38d536c5da735def15cd3a19964083b"),
    ("E6-DR-05", "artifacts/production/c11e/E4C-TRK-T5-6239dd21/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83132, "6e55dc3fd4fc13745347cc641d29103fbfb7fa90dee932910f920703690c3c61"),
    ("E6-DR-06", "artifacts/production/c11e/E4C-PSC-T5-b342a227/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83256, "5644ffa386c2d1388e7dd657cb566c796a87de93b22c28db84197dbb8ad3a224"),
]

def sha_bytes(b: bytes) -> str: return hashlib.sha256(b).hexdigest()
def sha_file(p: Path) -> str: return sha_bytes(p.read_bytes())
def load(p: Path): return json.loads(p.read_text(encoding="utf-8-sig"))
def canonical(obj) -> bytes: return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
def rel(p: str) -> str: return p.replace("\\", "/").lstrip("/")

class Audit:
    def __init__(self, root: Path):
        self.root=root; self.checks=[]; self.limits=[]; self.failures=[]; self.metrics={}
    def check(self, name, ok, detail=""):
        item={"name":name,"status":"PASS" if ok else "FAIL","detail":str(detail)}
        self.checks.append(item)
        if not ok: self.failures.append(item)
    def limit(self, name, detail): self.limits.append({"name":name,"status":"LIMITATION","detail":detail})
    def file(self, path):
        p=self.root/rel(path)
        if not p.is_file(): raise FileNotFoundError(path)
        return p
    def sha_pin(self, path, expected, size=None):
        p=self.file(path); b=p.read_bytes(); got=sha_bytes(b)
        self.check("sha:"+path, got==expected and (size is None or len(b)==size), f"bytes={len(b)} sha256={got} expected={expected}")
        return p
    def run(self):
        # Authority and matrix
        matrix_path=Path(args.matrix)
        m=load(matrix_path)
        rows=m["rows"]
        self.check("matrix:18_rows",len(rows)==18,len(rows))
        fam=collections.Counter(x["family"] for x in rows)
        self.check("matrix:6_6_6_family_split",fam=={"challenge":6,"visual_loop":6,"visual_drill":6},dict(fam))
        bad=[]
        for row in rows:
            core={k:v for k,v in row.items() if k!="row_identity_sha256"}
            digest=sha_bytes(canonical(core))
            if digest!=row.get("row_identity_sha256"): bad.append(row.get("scenario_id"))
        self.check("matrix:18_row_identity_hashes",not bad,f"bad={bad}")
        corem={k:v for k,v in m.items() if k!="matrix_identity_sha256"}
        md=sha_bytes(canonical(corem))
        self.check("matrix:matrix_identity_sha256",md==m.get("matrix_identity_sha256"),md)
        self.check("matrix:accepted_zero_not_frozen",m["summary"]["e6_accepted_rows"]==0 and not m["summary"]["matrix_frozen"],m["summary"])
        self.check("matrix:reference_snapshot_sha_is_well_formed",len(m["authority"]["snapshot_sha256"])==64 and all(c in "0123456789abcdef" for c in m["authority"]["snapshot_sha256"]),m["authority"]["snapshot_sha256"]); self.limit("Snapshot_archive_identity_differs_from_matrix_reference",f"Matrix references archive SHA {m["authority"]["snapshot_sha256"]}; the newly supplied ChallengeEngineV01_STATELESS.zip hashes to {args.snapshot_sha}. Critical source pins are independently checked below, but these are not the same ZIP identity.")
        self.check("authority:C11C_and_D4_8_pins",m["authority"]["c11c_manifest_sha256"]==EXPECTED["c11c"] and m["authority"]["d4_8_v2_sha256"]==EXPECTED["d4_8"],m["authority"])
        self.check("authority:renderer_dispatch_media_off",m["governance"]["renderer"]=="OFF" and m["governance"]["dispatch"] is False and m["governance"]["production_media"] is False and m["governance"]["release_authority"]=="NONE",m["governance"])

        # G0
        g0p="artifacts/tests/c11e/e6_g0_a3_active_lineage_reconciliation/G0A3_20261127T164951Z_CE264929/C11E_E6_G0_A3_ACTIVE_LINEAGE_RECONCILIATION_RECEIPT_V4_1_2.json"
        g0=self.sha_pin(g0p,EXPECTED["g0_receipt"],91425); g0j=load(g0)
        self.check("G0:receipt_terminal_pass",g0j.get("status")=="PASS_CURRENT_ACTIVE_LINEAGE_REHASHED",g0j.get("status"))

        # G3 plan/readbacks receipt, family plans, no side effects, source lineage
        g3dir="artifacts/tests/c11e/g3_cli_plan_readbacks/G3CLI_20261127T205708Z_1D456212/"
        g3p=g3dir+"C11E_E6_G3_CLI_PLAN_READBACK_RECEIPT_V1.json"
        g3f=self.sha_pin(g3p,EXPECTED["g3_receipt"],22698); g3=load(g3f)
        self.check("G3:terminal_pass",g3.get("status")=="PASS_G3_DRILL_REUSE_LINKED_AND_THREE_FAMILY_CLI_PLAN_READBACKS",g3.get("status"))
        famrows=g3.get("family_readbacks",[])
        self.check("G3:three_families_plan_only",len(famrows)==3 and {x.get("family") for x in famrows}=={"challenge","loop","drill"} and all(x.get("d9_status")=="PLANNED" and x.get("e1_status")=="PASS_E1_PREPARATION_ONLY" for x in famrows),[(x.get("family"),x.get("d9_status"),x.get("e1_status")) for x in famrows])
        side=g3.get("side_effects",{})
        self.check("G3:no_godot_media_renderer_dispatch",all(side.get(k) is False for k in ["godot_invoked","ffmpeg_invoked","ffprobe_invoked","audio_generated","mux_invoked","renderer_invoked","dispatch_invoked","media_created"]),side)
        before=g3.get("source_pins_before",{}).get("pins",[]); after=g3.get("source_pins_after",{}).get("pins",[])
        self.check("G3:11_pins_unchanged",len(before)==11 and len(after)==11 and before==after, f"before={len(before)} after={len(after)} equal={before==after}")
        pin_bad=[]
        for pin in before:
            path=rel(pin["path"].split("ChallengeEngineV01_STATELESS\\")[-1])
            pp=self.root/path
            if not pp.is_file() or pp.stat().st_size!=pin["bytes"] or sha_file(pp)!=pin["sha256"]: pin_bad.append(pin["path"])
        self.check("G3:11_source_pins_rehashed_against_snapshot",not pin_bad,f"mismatches={pin_bad}")
        g3link=load(self.file(g3dir+"G3_DRILL_REUSE_LINKAGE.json"))
        dr= g3link if isinstance(g3link,list) else g3link.get("drill_reuse_rows",[])
        self.check("G3:6_drill_reuse_rows",len(dr)==6,[x.get("scenario_id") for x in dr])
        self.check("G3:1680_historical_drill_checks",sum(x.get("historical_nested_checks",0) for x in dr)==1680, sum(x.get("historical_nested_checks",0) for x in dr))
        self.check("G3:91_source_pin_files_per_drill",all(x.get("historical_source_pin_files")==91 for x in dr),[x.get("historical_source_pin_files") for x in dr])

        # Challenge final G2: receipt/report, exact stdout/stderr, manifest source deps
        cdir="artifacts/tests/c11e/e6_challenge_runtime_readback/E6CHALLENGERB_20261126T162227Z_8A803EE5/"
        crp=cdir+"C11E_E6_CHALLENGE_RUNTIME_READBACK_RECEIPT_V1.json"
        crf=self.sha_pin(crp,EXPECTED["g2_receipt"],517); cr=load(crf)
        reportp=cdir+"C11E_E6_CHALLENGE_RUNTIME_READBACK_REPORT_V1.json"
        repf=self.sha_pin(reportp,EXPECTED["g2_report"],27437); crep=load(repf)
        self.check("Challenge:G2_receipt_links_report",cr.get("report_sha256")==EXPECTED["g2_report"] and cr.get("run_id")==crep.get("run_id"),cr)
        probes=crep.get("nested_probe_rows",[])
        self.check("Challenge:18_of_18_runtime_probes",len(probes)==18 and all(x.get("status")=="PASS_TEST_ONLY" and x.get("exit_code")==0 for x in probes),f"rows={len(probes)} status_counts={dict(collections.Counter(x.get('status') for x in probes))}")
        self.check("Challenge:6_selectors_x_3_variants",len({x.get("selector") for x in probes})==6 and len({x.get("variant") for x in probes})==3 and collections.Counter(x.get("selector") for x in probes)=={s:3 for s in ["CHALLENGE_001","CHALLENGE_002","CHALLENGE_004","CHALLENGE_005","CHALLENGE_006","CHALLENGE_007"]},[(x.get("selector"),x.get("variant")) for x in probes])
        logbad=[]
        for x in probes:
            for k in ("stdout_path","stderr_path"):
                pp=self.file(cdir+x[k])
                if sha_file(pp)!=x[k.replace("_path","_sha256")]: logbad.append(x[k])
        self.check("Challenge:36_runtime_log_hashes",not logbad and len(probes)==18,f"bad={logbad}")
        self.check("Challenge:19_Godot_processes",crep.get("godot_processes_completed_total")==19 and crep.get("godot_processes_planned_total")==19, f"completed={crep.get('godot_processes_completed_total')} planned={crep.get('godot_processes_planned_total')}")
        self.check("Challenge:no_media_or_renderer",crep.get("media_outputs_created")==0 and crep.get("audio_generated") is False and crep.get("ffmpeg_invoked") is False and crep.get("ffprobe_invoked") is False and crep.get("mux_invoked") is False and crep.get("production_dispatch") is False and crep.get("renderer_input_emitted") is False, {k:crep.get(k) for k in ["media_outputs_created","audio_generated","ffmpeg_invoked","ffprobe_invoked","mux_invoked","production_dispatch","renderer_input_emitted"]})
        consumed=load(self.file(cdir+"AUTHORIZATION_CONSUMED_ONCE.json"))
        self.check("Challenge:one_shot_authorization_consumed",bool(consumed), list(consumed) if isinstance(consumed,dict) else type(consumed).__name__)
        prep="artifacts/tests/c11e/e6_challenge_drill_next_gate_prepare/E6CDPREP_20261126T161402Z_32543F44/C11E_E6_CHALLENGE_RUNTIME_READBACK_EXECUTION_MANIFEST_DRAFT_V1.json"
        manifest=load(self.file(prep)); deps=manifest.get("source_dependency_pins",[]); depbad=[]
        for dep in deps:
            pp=self.root/rel(dep["path"])
            if not pp.is_file() or pp.stat().st_size!=dep["bytes"] or sha_file(pp)!=dep["sha256"]: depbad.append(dep["path"])
        self.check("Challenge:12_execution_manifest_dependencies_rehashed",len(deps)==12 and not depbad,f"count={len(deps)} mismatches={depbad}")
        self.check("Challenge:G2_manifest_digest_matches_report",manifest.get("manifest_sha256_binding")=="EXTERNAL_ONE_SHOT_AUTHORIZATION_RECORD" and crep.get("manifest_sha256")==m["lineage"]["g2_manifest_sha256"],crep.get("manifest_sha256"))
        # Historical failed runs remain explicitly classified as failed attempts.
        failruns=[]
        base=self.root/"artifacts/tests/c11e/e6_challenge_runtime_readback"
        for rp in base.glob("*/C11E_E6_CHALLENGE_RUNTIME_READBACK_RECEIPT_V1.json"):
            jj=load(rp)
            if jj.get("run_id")!=cr.get("run_id"):
                failruns.append({"run_id":jj.get("run_id"),"status":jj.get("status")})
        self.check("Challenge:earlier_failed_attempts_not_mixed_with_final",len(failruns)==2 and all(x["status"].startswith("FAIL") for x in failruns),failruns)

        # Loop LSEQ: receipt/report, per-selector JSONL integrity/counts/timebase
        ldir="artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1/LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF/"
        lrp=ldir+"receipt.json"; lrf=self.sha_pin(lrp,EXPECTED["lseq_receipt"],1185); lr=load(lrf)
        lreportp=ldir+"report.json"; lreportf=self.sha_pin(lreportp,EXPECTED["lseq_report"],23874); lrep=load(lreportf)
        self.check("Loop:LSEQ_receipt_links_report",lr.get("report_sha256")==EXPECTED["lseq_report"] and lr.get("run_id")==lrep.get("run_id"),lr)
        sels=lrep.get("completed_selectors",[])
        self.check("Loop:6_selectors_and_3990_frames",len(sels)==6 and sum(x.get("frame_count",0) for x in sels)==3990 and lr.get("source_png_frames")==3990 and lr.get("qimage_compositions")==3990,[(x.get("selector_id"),x.get("frame_count")) for x in sels])
        sm_total=cm_total=0; manifest_bad=[]; frame_bad=[]
        for s in sels:
            sid=s["selector_id"]
            sp=self.file(ldir+f"source/{sid}/source_frames.jsonl")
            cp=self.file(ldir+f"composited/{sid}/composited_frames.jsonl")
            sb=sp.read_bytes(); cb=cp.read_bytes()
            if sha_bytes(sb)!=s["source_manifest_sha256"]: manifest_bad.append(f"source:{sid}")
            if sha_bytes(cb)!=s["composite_manifest_sha256"]: manifest_bad.append(f"composite:{sid}")
            sl=[json.loads(z) for z in sb.splitlines() if z.strip()]
            cl=[json.loads(z) for z in cb.splitlines() if z.strip()]
            sm_total+=len(sl); cm_total+=len(cl)
            if len(sl)!=s["frame_count"] or len(cl)!=s["frame_count"]: frame_bad.append(f"count:{sid}:{len(sl)}/{len(cl)}")
            for i,(a,b) in enumerate(zip(sl,cl)):
                if a.get("frame_index")!=i or b.get("frame_index")!=i or a.get("pts")!=i*512 or b.get("pts")!=i*512 or b.get("time_base")!="1/15360":
                    frame_bad.append(f"sequence:{sid}:{i}"); break
            rp=self.file(ldir+s["receipt_path"])
            if rp.stat().st_size==0 or sha_file(rp)!=s["receipt_sha256"]: manifest_bad.append(f"receipt:{sid}")
        self.check("Loop:12_source_and_composite_manifests_hashes",not manifest_bad,f"bad={manifest_bad}")
        self.check("Loop:7980_manifest_records_contiguous",sm_total==3990 and cm_total==3990 and not frame_bad,f"source={sm_total} composite={cm_total} defects={frame_bad}")
        self.check("Loop:no_full_duration_media",lr.get("full_duration_mp4_created") is False and lr.get("audio_generated") is False and lr.get("ffmpeg")==0 and lr.get("ffprobe")==0 and lr.get("mux")==0 and lr.get("dispatch")==0,{k:lr.get(k) for k in ["full_duration_mp4_created","audio_generated","ffmpeg","ffprobe","mux","dispatch"]})
        # Source closure and frame-zero acceptance
        scp="artifacts/tests/c11e/e6_loop_source_closure_v2/E6LOOPSRCV2_20261120T073829Z_F66E421D/C11E_E6_LOOP_SOURCE_CLOSURE_RECEIPT_V2.json"
        sc=load(self.file(scp)); self.check("Loop:source_closure_116_pass_2_pending_0_fail",sc.get("check_count")==118 and sc.get("passed_checks")==116 and sc.get("pending_checks")==2 and sc.get("failed_checks")==0, {k:sc.get(k) for k in ["check_count","passed_checks","pending_checks","failed_checks","status"]})
        self.check("Loop:colorimetry_and_resampler_not_closed",sc.get("colorimetry_complete") is False and sc.get("visual_resampler_review")=="PENDING_OPERATOR_VISUAL_REVIEW" and sc.get("L2_ready") is False, {k:sc.get(k) for k in ["colorimetry_complete","visual_resampler_review","L2_ready"]})
        vap=load(self.file("artifacts/tests/c11e/e6_l4_visual_review_closeout/L4_VISUAL_ACCEPTANCE_V1.json"))
        self.check("Loop:visual_acceptance_scope_frame_zero_only",vap.get("status")=="PASS_FRAME_ZERO_QIMAGE_6_OF_6_VISUALLY_ACCEPTED" and vap.get("decision_scope")=="THE SIX FRAME-ZERO QIMAGE COMPOSITIONS LISTED BELOW ONLY" and len(vap.get("selectors",[]))==6,vap.get("decision_scope"))
        # Drill static readback + six exact receipt files
        dauditp="artifacts/tests/c11e/e6_challenge_drill_readback_audit/E6CDREADBACK_20261125T191800Z_FCEBD2BB/result/C11E_E6_CHALLENGE_DRILL_READBACK_AUDIT_RECEIPT_V1.json"
        daf=self.sha_pin(dauditp,EXPECTED["drill_readback_receipt"],946); da=load(daf)
        self.check("Drill:static_audit_terminal_pass_runtime_held",da.get("status")=="PASS_STATIC_CHALLENGE_AND_DRILL_RECONCILIATION_RUNTIME_HELD",da.get("status"))
        receipt_bad=[]; receipt_status=[]
        for scenario,path,size,digest in DRILL_ROWS:
            pp=self.root/rel(path)
            if not pp.is_file() or pp.stat().st_size!=size or sha_file(pp)!=digest: receipt_bad.append(scenario)
            else:
                jj=load(pp); receipt_status.append((scenario,jj.get("status")))
                if jj.get("status")!="PASS_E4C_DRILL_SINGLE_SELECTOR_A_V_QUALIFICATION": receipt_bad.append(scenario+":status")
        self.check("Drill:6_E4C_receipt_files_exact_hash_size",not receipt_bad and len(receipt_status)==6,f"bad={receipt_bad} statuses={receipt_status}")
        self.check("Drill:reuse_not_rerun_media_not_rehashed",all(x.get("media_rehash_this_run") is False and x.get("operator_review")=="E4C_OPERATOR_APPROVED_REUSED_NOT_REPEATED" for x in dr),"six E4C rows linked, no media rehash in G3")


        # Compare all matrix revisions explicitly; only the V3 candidate has a recalculated root.
        m1=load(Path(args.matrix_v1)); m2=load(Path(args.matrix_v2))
        def matrix_digest(obj):
            c=copy.deepcopy(obj); stored=c.pop("matrix_identity_sha256",None)
            return stored,sha_bytes(canonical(c))
        def row_digests(obj):
            bad=[]
            for rr in obj.get("rows",[]):
                cc={k:v for k,v in rr.items() if k!="row_identity_sha256"}
                if sha_bytes(canonical(cc))!=rr.get("row_identity_sha256"): bad.append(rr.get("scenario_id"))
            return bad
        v1stored,v1actual=matrix_digest(m1); v2stored,v2actual=matrix_digest(m2); v3stored,v3actual=matrix_digest(m)
        self.check("MatrixV1:18_row_hashes_valid",not row_digests(m1),"bad="+str(row_digests(m1)))
        self.check("MatrixV1:root_hash_matches_its_content",v1stored==v1actual,f"stored={v1stored}; actual={v1actual}")
        self.check("MatrixV1:D4_8_transcription_is_invalid",len(m1["authority"]["d4_8_v2_sha256"])!=64 and m1["authority"]["d4_8_v2_sha256"]!=EXPECTED["d4_8"],m1["authority"]["d4_8_v2_sha256"])
        self.check("MatrixV2:18_row_hashes_valid",not row_digests(m2),"bad="+str(row_digests(m2)))
        self.check("MatrixV2:D4_8_pin_is_correct",m2["authority"]["d4_8_v2_sha256"]==EXPECTED["d4_8"] and len(m2["authority"]["d4_8_v2_sha256"])==64,m2["authority"]["d4_8_v2_sha256"])
        self.check("MatrixV2:stale_root_hash_detected",v2stored!=v2actual,f"stored={v2stored}; recomputed={v2actual}")
        self.check("MatrixV3:18_row_hashes_valid_and_unchanged",not row_digests(m) and [x["row_identity_sha256"] for x in m["rows"]]==[x["row_identity_sha256"] for x in m2["rows"]],"V3 row identities match V2")
        self.check("MatrixV3:root_hash_matches_recomputed_content",v3stored==v3actual,f"stored={v3stored}; actual={v3actual}")
        actual_d4=self.file("definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json")
        self.check("MatrixV3:D4_8_matches_actual_checkout_file",m["authority"]["d4_8_v2_sha256"]==sha_file(actual_d4)==EXPECTED["d4_8"],sha_file(actual_d4))
        self.check("MatrixV3:remains_unfrozen_and_unaccepted",not m["summary"]["matrix_frozen"] and m["summary"]["e6_accepted_rows"]==0 and "NOT_FROZEN" in m["status"],m["status"])

        # Prior PLAN_ONLY runner source pins and actual integration readiness.
        rp=Path(args.prior_runner_v1)
        self.check("PriorRunnerV1:artifact_hash",rp.is_file() and sha_file(rp)=="32cde4e11fc26448bf3e4bfbb88a78f4ea34c690304789db6203241d158e6bd2", sha_file(rp) if rp.is_file() else "MISSING")
        if rp.is_file():
            spec=importlib.util.spec_from_file_location("smoke18_plan_runner_v1_readonly_audit",rp)
            mod=importlib.util.module_from_spec(spec); sys.modules[spec.name]=mod; spec.loader.exec_module(mod)
            sr=mod.check_source_pins(self.root); hr=mod.check_historical_evidence(self.root); defs=mod.check_row_source_definitions(self.root,m)
            self.check("PriorRunnerV1:22_source_pins_rehashed",sr["passed"]==22 and sr["failed"]==0, f"{sr['passed']}/{sr['expected']}")
            self.check("PriorRunnerV1:5_historical_receipts_rehashed",hr["passed"]==5 and hr["failed"]==0, f"{hr['passed']}/{hr['expected']}")
            self.check("PriorRunnerV1:6_challenge_definitions_rehashed",defs["passed"]==6 and defs["failed"]==0, f"{defs['passed']}/{defs['expected']}")
            default_matrix=self.root/mod.DEFAULT_MATRIX
            self.check("PriorRunnerV1:default_matrix_path_missing_confirmed",not default_matrix.exists(),str(default_matrix))
            try:
                mod.load_matrix(matrix_path)
                matrix_load_error="NONE"
            except Exception as exc:
                matrix_load_error=f"{type(exc).__name__}:{exc}"
            self.check("PriorRunnerV1:provided_matrix_rejected_for_snapshot_identity", "MATRIX_SOURCE_SNAPSHOT_PIN_MISMATCH" in matrix_load_error,matrix_load_error)
            self.metrics["prior_plan_runner_v1"]={"sha256":sha_file(rp),"source_pins":sr["passed"],"historical_receipts":hr["passed"],"challenge_definitions":defs["passed"],"default_matrix_exists":default_matrix.exists(),"available_matrix_error":matrix_load_error,"integrated_into_checkout":False}
            self.limit("MatrixV3_not_freezable_until_reference_snapshot_is_revalidated","V3 recalculates internal matrix identity and corrects the D4.8 pin, but authority.reference_snapshot remains dd050... while the uploaded checkout export is 0e8e...; full equivalence and missing media payloads are not proven. It remains a candidate only.")
        self.limit("Prior_PLAN_ONLY_runner_not_integrated","The generated PLAN_ONLY runner has 22/22 source pins, 5/5 historical receipt pins, and 6/6 Challenge definition pins against the uploaded checkout, but its configured default matrix V3 is absent; the only supplied row identity matrix refers to a different source snapshot hash. The preceding documentation overlay harness was applied and rolled back only in TEMP (LIVE_CHECKOUT_WRITES=0), so this runner is not installed in the active checkout.")

        # Policy/manifest arming remains deliberately closed.
        polp="definitions/c11e/test_only/C11E_E6_SMOKE18_SUCCESSOR_POLICY_DRAFT_V3.json"
        polf=self.file(polp); pol=load(polf)
        manp="definitions/c11e/test_only/C11E_E6_SMOKE18_EXECUTION_MANIFEST_DRAFT_V2.json"
        manf=self.file(manp); man=load(manf)
        self.check("G4:policy_is_draft_not_approved",pol.get("status")=="DRAFT_PREPARED_NOT_APPROVED_NOT_EXECUTION_AUTHORIZED",pol.get("status"))
        self.check("G4:manifest_is_unarmed",man.get("status")=="DRAFT_UNARMED_NOT_APPROVED_NOT_EXECUTION_AUTHORIZED" and man.get("execution_authorized") is False,man.get("status"))
        self.check("G4:argv_process_outputs_not_pinned",man.get("argv_allowlist",{}).get("status")!="PASS" and man.get("process_counts",{}).get("status")!="PASS" and man.get("output_roots",{}).get("status")!="PASS", {k:man.get(k,{}).get("status") for k in ["argv_allowlist","process_counts","output_roots"]})
        self.check("G4:13_prearming_items_present",len(man.get("missing_before_arming",[]))==13,man.get("missing_before_arming",[]))

        # Evidence scope: supplied checkout ZIP and available packages do not contain Loop PNG payloads or Drill WAV payloads.
        with zipfile.ZipFile(args.snapshot_zip) as z:
            badzip=z.testzip(); names=[i.filename for i in z.infolist() if not i.is_dir()]
            exts=collections.Counter(Path(n).suffix.lower() for n in names)
            self.check("snapshot:ZIP_CRC",badzip is None,badzip)
            self.check("snapshot:no_LSEQ_PNG_payloads",exts[".png"]==0,exts[".png"])
            self.check("snapshot:no_Drill_WAV_payloads",exts[".wav"]==0,exts[".wav"])
            self.metrics["snapshot_member_count"]=len(names); self.metrics["snapshot_media_ext_counts"]={x:exts[x] for x in [".png",".mp4",".wav",".mp3"]}
        self.limit("Loop_pixel_payloads_unavailable","The checkout snapshot contains no PNG payloads. The 3,990+3,990 JSONL records and frame hashes are present and validated, but the original PNG byte streams cannot be independently rehashed from the supplied inputs.")
        self.limit("Drill_media_payloads_unavailable","The supplied checkout snapshot contains no WAV payloads and only one unrelated challenge pilot MP4. The six E4C receipt JSON files are independently hash/size verified; source MP4/WAV media bytes and their 91-file source trees were not rehashed in this audit.")
        archive="e6_l4_attempt5_capture_namespace_alignment_v1.zip"
        self.limit("Missing_Loop_visual_source_archive",f"L4_VISUAL_ACCEPTANCE_V1 cites {archive} (12,914,785 bytes, SHA-256 fe3d1faa789cd4af6bfc41f5d5f67376cb7973a32502933355f19e667829b231), but it was not present in the supplied materials.")

        self.metrics.update({
          "matrix_rows":len(rows),"family_counts":dict(fam),"challenge_runtime_probes":len(probes),
          "loop_source_frames":sm_total,"loop_composited_frames":cm_total,"drill_e4c_receipts_verified":len(DRILL_ROWS),
          "g3_family_readbacks":len(famrows),"g3_drill_historical_checks":sum(x.get("historical_nested_checks",0) for x in dr),
          "g3_drill_source_pin_files_per_row":91,"e6_accepted":m["summary"]["e6_accepted_rows"],
          "matrix_frozen":m["summary"]["matrix_frozen"],
          "failed_challenge_attempts":failruns,
          "test_environment":{"python":sys.version.split()[0],"platform":sys.platform,"scope":"read-only snapshot audit; no Godot/FFmpeg/FFprobe/media/dispatch"}
        })
        return {"schema":"SMOKE18-FORENSIC-RECONCILIATION-V1","status":"PASS_EVIDENCE_RECONCILIATION_WITH_EXPLICIT_MEDIA_PAYLOAD_LIMITATIONS" if not self.failures else "FAIL","checks":self.checks,"check_count":len(self.checks),"passed_checks":sum(x['status']=='PASS' for x in self.checks),"failed_checks":len(self.failures),"limitations":self.limits,"metrics":self.metrics}

parser=argparse.ArgumentParser()
parser.add_argument("--root",required=True)
parser.add_argument("--matrix",required=True)
parser.add_argument("--matrix-v1",required=True)
parser.add_argument("--matrix-v2",required=True)
parser.add_argument("--snapshot-zip",required=True)
parser.add_argument("--snapshot-sha",required=True)
parser.add_argument("--prior-runner-v1",required=True)
parser.add_argument("--output",required=True)
args=parser.parse_args()
root=Path(args.root).resolve()
a=Audit(root); result=a.run()
out=Path(args.output); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("SMOKE18_FORENSIC_STATUS="+result["status"])
print(f"CHECKS={result['passed_checks']}/{result['check_count']} PASS; FAIL={result['failed_checks']}; LIMITATIONS={len(result['limitations'])}")
print("OUTPUT="+str(out))
for c in result["checks"]:
    if c["status"]!="PASS": print(c["status"]+" "+c["name"]+": "+c["detail"])
for x in result["limitations"]: print("LIMITATION "+x["name"]+": "+x["detail"])
sys.exit(0 if not result["failed_checks"] else 1)
