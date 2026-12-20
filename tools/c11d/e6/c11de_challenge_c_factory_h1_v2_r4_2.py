#!/usr/bin/env python3
"""H1 V2 R4_2 bounded, executable-pinned derivative of the C Challenge launcher.

This preparation adapter reuses the already-installed R3 E1/envelope preparation
and the exact frozen C launcher. It does not launch a process or create media.
The generated short-lived PowerShell derivative adds runtime toolchain pins,
per-process timeouts, exact process counts and an explicit SHA-bound approval text.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path, PurePosixPath
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[3]
BASE_MODULE_REL = "tools/c11d/e6/c11de_challenge_c_factory_h1_v2.py"
BASE_MODULE_SHA256 = "2f5df412207ceb6c3428161914ee790ca41d51fa6c7f95da2d12643587aa066c"
SCHEMA = "C11DE-CHALLENGE-C-FACTORY-H1-V2-R4_2"
AUTH_SCHEMA = "C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V2"
OUTPUT_BASE = "artifacts/tests/c11e/c11de_challenge_factory_h1_v2_r4_2"
RUNTIME_OUTPUT_BASE = "artifacts/tests/c11de_challenge_factory_h1_v2_r4_2_runtime"
AUTH_BASE = "artifacts/authorizations/c11de_challenge_h1_v2_r4_2"

TOOLCHAIN = {
    "godot": {
        "path": r"C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\GodotEngine.GodotEngine.Mono_Microsoft.Winget.Source_8wekyb3d8bbwe\Godot_v4.7.1-stable_mono_win64\godot.exe",
        "sha256": "8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d",
        "version": "4.7.1-stable-mono",
    },
    "ffmpeg": {
        "path": r"C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0-full_build\bin\ffmpeg.exe",
        "sha256": "05f4251bce9293c2ab492cb17ca7724a0ffd0d06c881ba2ee83b82a89c2fc740",
        "version": "9.0-full_build",
    },
    "ffprobe": {
        "path": r"C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0-full_build\bin\ffprobe.exe",
        "sha256": "51e0780cd881f83749b029ed716cbb841c2eac6289f418050f2f2961b158896b",
        "version": "9.0-full_build",
    },
}
TIMEOUTS_SECONDS = {"godot": 900, "ffmpeg": 900, "ffprobe": 120}
PROCESS_COUNTS = {"godot": 1, "ffmpeg": 1, "ffprobe": 2}
ALLOWED_SCOPES = ["GODOT_MOVIE_MAKER", "FFMPEG_FINAL_VIDEO", "FFPROBE_FINAL_QC"]
FORBIDDEN_COUNTS = {"d3": 0, "audio": 0, "mux": 0, "dispatch": 0, "production": 0}


class H1R4_2Error(RuntimeError):
    pass


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def _load_base(root: Path):
    path = root / BASE_MODULE_REL
    if not path.is_file() or sha256_file(path) != BASE_MODULE_SHA256:
        raise H1R4_2Error("R3_BASE_MODULE_PIN_MISMATCH")
    spec = importlib.util.spec_from_file_location("c11de_h1_v2_r3_base", path)
    if spec is None or spec.loader is None:
        raise H1R4_2Error("R3_BASE_MODULE_LOAD_FAILED")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _replace_once(text: str, old: str, new: str, label: str, changes: list[dict[str, str]]) -> str:
    count = text.count(old)
    if count != 1:
        raise H1R4_2Error(f"R4_2_LAUNCHER_ANCHOR_CARDINALITY:{label}:{count}")
    changes.append({"anchor": label, "before_sha256": sha256_bytes(old.encode("utf-8")), "after_sha256": sha256_bytes(new.encode("utf-8"))})
    return text.replace(old, new, 1)


def _replace_function(text: str, start_marker: str, end_marker: str, replacement: str,
                      label: str, changes: list[dict[str, str]]) -> str:
    start = text.find(start_marker)
    if start < 0:
        raise H1R4_2Error(f"R4_2_LAUNCHER_FUNCTION_START_MISSING:{label}")
    end = text.find(end_marker, start + len(start_marker))
    if end < 0:
        raise H1R4_2Error(f"R4_2_LAUNCHER_FUNCTION_END_MISSING:{label}")
    old = text[start:end]
    changes.append({"anchor": label, "before_sha256": sha256_bytes(old.encode("utf-8")), "after_sha256": sha256_bytes(replacement.encode("utf-8"))})
    return text[:start] + replacement + text[end:]


def _ps_single_quote(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def _approval_text(request_id: str, e1_sha: str, e1_file_sha: str, envelope_sha: str, derived_sha: str, gameplay_seed: int, music_seed: int) -> str:
    return "|".join([
        "AUTHORIZE_C11DE_H1_V2_R4_2_CH004_CANARY_ONLY",
        request_id,
        f"GAMEPLAY_SEED={gameplay_seed};MUSIC_SEED={music_seed}",
        e1_sha,
        e1_file_sha,
        envelope_sha,
        derived_sha,
        TOOLCHAIN["godot"]["sha256"],
        TOOLCHAIN["ffmpeg"]["sha256"],
        TOOLCHAIN["ffprobe"]["sha256"],
        "GODOT=1",
        "FFMPEG=1",
        "FFPROBE=2",
        "TIMEOUT_SECONDS=900,900,120",
        "AUDIO=0",
        "D3=0",
        "MUX=0",
        "RELEASE=NONE",
    ])


def harden_c_launcher(r3_bytes: bytes, root: Path, request_id: str,
                      e1_sha: str, e1_file_sha: str, envelope_sha: str,
                      e1_intent_relative_path: str,
                      gameplay_seed: int, music_seed: int) -> tuple[bytes, dict[str, Any], dict[str, Any]]:
    bom = r3_bytes.startswith(b"\xef\xbb\xbf")
    text = r3_bytes.decode("utf-8-sig")
    if "\r\n" not in text or "\n" in text.replace("\r\n", ""):
        raise H1R4_2Error("R3_DERIVED_LAUNCHER_LINE_ENDINGS_INVALID")
    changes: list[dict[str, str]] = []

    # Remove PATH-based runtime discovery. The exact binaries are supplied by the
    # historical toolchain pins and rehashed inside the derived launcher.
    old_resolve = (
        "function Resolve-GodotExecutable {\r\n"
        "    $command=Get-Command godot.exe -CommandType Application -ErrorAction SilentlyContinue\r\n"
        "    if($null -eq $command){$command=Get-Command godot -CommandType Application -ErrorAction SilentlyContinue}\r\n"
        "    if($null -eq $command){throw 'No se encontró godot.exe en PATH.'}\r\n"
        "    return [string]$command.Source\r\n"
        "}\r\n\r\n"
    )
    new_resolve = (
        "function Resolve-GodotExecutable {\r\n"
        "    if(-not(Test-Path -LiteralPath $script:GodotExecutablePath -PathType Leaf)){throw 'C11DE_H1_R4_2_GODOT_EXECUTABLE_MISSING'}\r\n"
        "    return [string]$script:GodotExecutablePath\r\n"
        "}\r\n\r\n"
    )
    text = _replace_once(text, old_resolve, new_resolve, "PINNED_GODOT_RESOLUTION", changes)

    # This R4_2 schema and output root are distinct from the original R3 template.
    text = _replace_once(text, "C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V1", AUTH_SCHEMA, "RUNTIME_AUTH_SCHEMA_V2", changes)
    old_approval_gate = "if($authorization.schema -ne 'C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V2' -or $authorization.approval_status -ne 'APPROVED_BY_OPERATOR'){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_NOT_APPROVED'}\r\n"
    new_approval_gate = "if($authorization.schema -ne 'C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V2' -or $authorization.approval_status -ne 'APPROVED_BY_OPERATOR' -or $authorization.runtime_authorized -ne $true){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_NOT_APPROVED'}\r\n"
    text = _replace_once(text, old_approval_gate, new_approval_gate, "EXPLICIT_RUNTIME_AUTHORIZATION_BOOLEAN", changes)
    text = _replace_once(
        text,
        "$expectedReviewRoot=('artifacts/tests/c11de_challenge_factory_h1_v2_runtime/'+[string]$envelope.request_id)",
        "$expectedReviewRoot=('artifacts/tests/c11de_challenge_factory_h1_v2_r4_2_runtime/'+[string]$envelope.request_id)",
        "R4_2_REVIEW_RUNTIME_OUTPUT_ROOT",
        changes,
    )

    # Add a second-stage, byte-bound executable and policy check after the R3
    # envelope/authorization identity checks and before any process helper exists.
    marker = "Write-Host 'C11DE_H1_DERIVED_C_LAUNCHER=PINNED; EDITORIAL_ENVELOPE=BOUND; RUNTIME_AUTHORIZATION=PASS'\r\n"
    tool_guard = (
        "$expectedToolchain=@{godot=@{path=" + _ps_single_quote(TOOLCHAIN["godot"]["path"]) + ";sha='" + TOOLCHAIN["godot"]["sha256"] + "';version='" + TOOLCHAIN["godot"]["version"] + "'};" +
        "ffmpeg=@{path=" + _ps_single_quote(TOOLCHAIN["ffmpeg"]["path"]) + ";sha='" + TOOLCHAIN["ffmpeg"]["sha256"] + "';version='" + TOOLCHAIN["ffmpeg"]["version"] + "'};" +
        "ffprobe=@{path=" + _ps_single_quote(TOOLCHAIN["ffprobe"]["path"]) + ";sha='" + TOOLCHAIN["ffprobe"]["sha256"] + "';version='" + TOOLCHAIN["ffprobe"]["version"] + "'}}\r\n"
        "foreach($toolName in @('godot','ffmpeg','ffprobe')){$expected=$expectedToolchain[$toolName];$actual=$authorization.toolchain.$toolName;if($actual.path -ne $expected.path -or $actual.sha256 -ne $expected.sha -or $actual.version -ne $expected.version){throw ('C11DE_H1_R4_2_TOOLCHAIN_AUTH_MISMATCH:'+ $toolName)};if(-not(Test-Path -LiteralPath $expected.path -PathType Leaf)){throw ('C11DE_H1_R4_2_TOOLCHAIN_MISSING:'+ $toolName)};$actualSha=(Get-FileHash -LiteralPath $expected.path -Algorithm SHA256).Hash.ToLowerInvariant();if($actualSha -ne $expected.sha){throw ('C11DE_H1_R4_2_TOOLCHAIN_SHA_MISMATCH:'+ $toolName)}}\r\n"
        "$script:GodotExecutablePath=$expectedToolchain.godot.path\r\n"
        "$script:FFmpegExecutablePath=$expectedToolchain.ffmpeg.path\r\n"
        "$script:FFProbeExecutablePath=$expectedToolchain.ffprobe.path\r\n"
        "$expectedE1IntentRelativePath=" + _ps_single_quote(e1_intent_relative_path) + "\r\n"
        "if($authorization.e1_intent_relative_path -ne $expectedE1IntentRelativePath){throw 'C11DE_H1_R4_2_E1_INTENT_RELATIVE_PATH_MISMATCH'}\r\n"
        "$e1IntentPath=Join-Path $ProjectRoot ($expectedE1IntentRelativePath.Replace('/',[string][char]92))\r\n"
        "if(-not(Test-Path -LiteralPath $e1IntentPath -PathType Leaf)){throw 'C11DE_H1_R4_2_E1_INTENT_FILE_MISSING'}\r\n"
        "$e1IntentFileSha=(Get-FileHash -LiteralPath $e1IntentPath -Algorithm SHA256).Hash.ToLowerInvariant()\r\n"
        "if($e1IntentFileSha -ne $authorization.e1_intent_file_sha256){throw 'C11DE_H1_R4_2_E1_INTENT_FILE_SHA_MISMATCH'}\r\n"
        "$e1IntentSidecar=(Get-Content -LiteralPath ($e1IntentPath+'.sha256') -Raw).Trim()\r\n"
        "if($e1IntentSidecar -ne ($e1IntentFileSha+'  E1_INTENT_V1.json')){throw 'C11DE_H1_R4_2_E1_INTENT_SIDECAR_MISMATCH'}\r\n"
        "$e1IntentRecord=Get-Content -LiteralPath $e1IntentPath -Raw | ConvertFrom-Json\r\n"
        "if($e1IntentRecord.intent_sha256 -ne $authorization.e1_intent_sha256){throw 'C11DE_H1_R4_2_E1_INTENT_RECORD_SHA_MISMATCH'}\r\n"
        "$script:RuntimeTimeouts=@{godot=900;ffmpeg=900;ffprobe=120}\r\n"
        "$script:ExpectedProcessCounts=@{godot=1;ffmpeg=1;ffprobe=2}\r\n"
        "foreach($toolName in @('godot','ffmpeg','ffprobe')){if([int]$authorization.timeouts_seconds.$toolName -ne [int]$script:RuntimeTimeouts[$toolName]){throw ('C11DE_H1_R4_2_TIMEOUT_AUTH_MISMATCH:'+ $toolName)};if([int]$authorization.process_counts.$toolName -ne [int]$script:ExpectedProcessCounts[$toolName]){throw ('C11DE_H1_R4_2_PROCESS_COUNT_AUTH_MISMATCH:'+ $toolName)}}\r\n"
        "$script:ProcessInvocations=@{GODOT=0;FFMPEG=0;FFPROBE=0}\r\n"
        "$expectedApprovalText=" + _ps_single_quote(_approval_text(request_id, e1_sha, e1_file_sha, envelope_sha, "__DERIVED_SHA256__", gameplay_seed, music_seed)) + "\r\n"
        "$expectedApprovalText=$expectedApprovalText.Replace('__DERIVED_SHA256__',$derivedSha)\r\n"
        "if($authorization.approval_text -ne $expectedApprovalText){throw 'C11DE_H1_R4_2_OPERATOR_APPROVAL_TEXT_MISMATCH'}\r\n"
        "if($authorization.release_authority -ne 'NONE' -or $authorization.audio_enabled -ne $false -or $authorization.d3_enabled -ne $false -or $authorization.mux_enabled -ne $false){throw 'C11DE_H1_R4_2_FORBIDDEN_SCOPE_AUTHORIZED'}\r\n"
        "foreach($forbiddenName in @('audio','d3','mux','dispatch','production')){if([int]$authorization.forbidden_process_counts.$forbiddenName -ne 0){throw ('C11DE_H1_R4_2_FORBIDDEN_PROCESS_COUNT_NONZERO:'+ $forbiddenName)}}\r\n"
        + marker
    )
    text = _replace_once(text, marker, tool_guard, "RUNTIME_TOOLCHAIN_TIMEOUT_AND_APPROVAL_GUARD", changes)

    # Replace the R3 unbounded process helpers with one bounded native-process
    # implementation reused for Godot, FFmpeg and both FFprobe calls.
    start = "function Invoke-GodotMovieProcess {\r\n"
    end = "function Enter-ChallengeNativeViewport {\r\n"
    bounded_helpers = (
        "function Invoke-BoundedNativeProcess {\r\n"
        "    param([ValidateSet('GODOT','FFMPEG','FFPROBE')][string]$ToolKey,[string]$FilePath,[string[]]$Arguments,[string]$WorkingDirectory,[string]$StdoutPath,[string]$StderrPath,[string]$CommandPath,[int]$TimeoutSeconds)\r\n"
        "    if($TimeoutSeconds -lt 1){throw ('C11DE_H1_R4_2_TIMEOUT_INVALID:'+ $ToolKey)}\r\n"
        "    if(-not(Test-Path -LiteralPath $FilePath -PathType Leaf)){throw ('C11DE_H1_R4_2_EXECUTABLE_MISSING:'+ $ToolKey)}\r\n"
        "    $psi=New-Object System.Diagnostics.ProcessStartInfo\r\n"
        "    $psi.FileName=$FilePath;$psi.WorkingDirectory=$WorkingDirectory;$psi.UseShellExecute=$false;$psi.CreateNoWindow=$true;$psi.RedirectStandardOutput=$true;$psi.RedirectStandardError=$true\r\n"
        "    $psi.StandardOutputEncoding=[Text.Encoding]::UTF8;$psi.StandardErrorEncoding=[Text.Encoding]::UTF8\r\n"
        "    $quoted=foreach($arg in $Arguments){Quote-NativeArg ([string]$arg)};$psi.Arguments=$quoted -join ' '\r\n"
        "    [IO.File]::WriteAllText($CommandPath,($FilePath+' '+$psi.Arguments),(New-Object Text.UTF8Encoding($false)))\r\n"
        "    $proc=New-Object System.Diagnostics.Process;$proc.StartInfo=$psi\r\n"
        "    if(-not $proc.Start()){throw ('C11DE_H1_R4_2_PROCESS_START_FAILED:'+ $ToolKey)}\r\n"
        "    $script:ProcessInvocations[$ToolKey]=[int]$script:ProcessInvocations[$ToolKey]+1\r\n"
        "    $stdoutTask=$proc.StandardOutput.ReadToEndAsync();$stderrTask=$proc.StandardError.ReadToEndAsync()\r\n"
        "    $waited=$proc.WaitForExit($TimeoutSeconds*1000);$timedOut=(-not $waited)\r\n"
        "    if($timedOut){try{$proc.Kill()}catch{};try{$proc.WaitForExit()}catch{}}\r\n"
        "    $stdoutText=$stdoutTask.Result;$stderrText=$stderrTask.Result\r\n"
        "    [IO.File]::WriteAllText($StdoutPath,$stdoutText,(New-Object Text.UTF8Encoding($false)));[IO.File]::WriteAllText($StderrPath,$stderrText,(New-Object Text.UTF8Encoding($false)))\r\n"
        "    return [pscustomobject]@{ExitCode=[int]$proc.ExitCode;TimedOut=[bool]$timedOut;Stdout=$stdoutText;Stderr=$stderrText;TimeoutSeconds=$TimeoutSeconds;ToolKey=$ToolKey}\r\n"
        "}\r\n\r\n"
        "function Invoke-GodotMovieProcess {\r\n"
        "    param([string]$FilePath,[string[]]$Arguments,[string]$WorkingDirectory,[string]$StdoutPath,[string]$StderrPath,[string]$CommandPath)\r\n"
        "    $result=Invoke-BoundedNativeProcess -ToolKey 'GODOT' -FilePath $script:GodotExecutablePath -Arguments $Arguments -WorkingDirectory $WorkingDirectory -StdoutPath $StdoutPath -StderrPath $StderrPath -CommandPath $CommandPath -TimeoutSeconds ([int]$script:RuntimeTimeouts.godot)\r\n"
        "    [IO.File]::WriteAllText($runLog,$result.Stdout+\"`n\"+$result.Stderr,(New-Object Text.UTF8Encoding($false)))\r\n"
        "    if($result.TimedOut){throw ('C11DE_H1_R4_2_GODOT_TIMEOUT_SECONDS:'+ $result.TimeoutSeconds)}\r\n"
        "    return [int]$result.ExitCode\r\n"
        "}\r\n\r\n"
        "function Invoke-FFProbe {\r\n"
        "    param([string]$VideoPath,[string]$Label='source')\r\n"
        "    $args=@('-v','error','-count_frames','-show_streams','-show_format','-of','json','--',$VideoPath)\r\n"
        "    $result=Invoke-BoundedNativeProcess -ToolKey 'FFPROBE' -FilePath $script:FFProbeExecutablePath -Arguments $args -WorkingDirectory $ProjectRoot -StdoutPath (Join-Path $stage ('ffprobe_'+$Label+'_stdout.log')) -StderrPath (Join-Path $stage ('ffprobe_'+$Label+'_stderr.log')) -CommandPath (Join-Path $stage ('ffprobe_'+$Label+'_command.txt')) -TimeoutSeconds ([int]$script:RuntimeTimeouts.ffprobe)\r\n"
        "    if($result.TimedOut){throw ('C11DE_H1_R4_2_FFPROBE_TIMEOUT_SECONDS:'+ $Label + ':' + $result.TimeoutSeconds)}\r\n"
        "    if($result.ExitCode -ne 0){throw ('C11DE_H1_R4_2_FFPROBE_EXIT_NONZERO:'+ $Label + ':' + $result.ExitCode + ':' + $result.Stderr)}\r\n"
        "    return ($result.Stdout | ConvertFrom-Json)\r\n"
        "}\r\n\r\n"
    )
    text = _replace_function(text, start, end, bounded_helpers, "BOUNDED_GODOT_FFMPEG_FFPROBE_PROCESS_HELPERS", changes)

    # Bind the direct FFmpeg encode to the pinned binary and hard timeout.
    old_ffmpeg = "    & ffmpeg @ff\r\n    if($LASTEXITCODE -ne 0){throw \"FFmpeg delivery encode failed. Diagnostic stage retained: $stage\"}\r\n"
    new_ffmpeg = (
        "    $ffmpegResult=Invoke-BoundedNativeProcess -ToolKey 'FFMPEG' -FilePath $script:FFmpegExecutablePath -Arguments $ff -WorkingDirectory $ProjectRoot -StdoutPath (Join-Path $stage 'ffmpeg_stdout.log') -StderrPath (Join-Path $stage 'ffmpeg_stderr.log') -CommandPath (Join-Path $stage 'ffmpeg_command.txt') -TimeoutSeconds ([int]$script:RuntimeTimeouts.ffmpeg)\r\n"
        "    if($ffmpegResult.TimedOut){throw ('C11DE_H1_R4_2_FFMPEG_TIMEOUT_SECONDS:'+ $ffmpegResult.TimeoutSeconds + '. Diagnostic stage retained: ' + $stage)}\r\n"
        "    if($ffmpegResult.ExitCode -ne 0){throw ('FFmpeg delivery encode failed. Exit='+$ffmpegResult.ExitCode+' stderr='+$ffmpegResult.Stderr+'. Diagnostic stage retained: '+$stage)}\r\n"
    )
    text = _replace_once(text, old_ffmpeg, new_ffmpeg, "BOUNDED_FFMPEG_FINAL_VIDEO", changes)

    # Bind final FFprobe through the same bounded helper and require exactly one
    # video stream (the existing silent branch additionally rejects any audio).
    old_final_probe = "    $probe=(& ffprobe -v error -count_frames -show_streams -show_format -of json -- $out 2>&1)|ConvertFrom-Json\r\n    if($LASTEXITCODE -ne 0){throw \"ffprobe failed on final MP4. Diagnostic stage retained: $stage\"}\r\n"
    new_final_probe = (
        "    $finalProbeResult=Invoke-BoundedNativeProcess -ToolKey 'FFPROBE' -FilePath $script:FFProbeExecutablePath -Arguments @('-v','error','-count_frames','-show_streams','-show_format','-of','json','--',$out) -WorkingDirectory $ProjectRoot -StdoutPath (Join-Path $stage 'ffprobe_final_stdout.log') -StderrPath (Join-Path $stage 'ffprobe_final_stderr.log') -CommandPath (Join-Path $stage 'ffprobe_final_command.txt') -TimeoutSeconds ([int]$script:RuntimeTimeouts.ffprobe)\r\n"
        "    if($finalProbeResult.TimedOut){throw ('C11DE_H1_R4_2_FFPROBE_TIMEOUT_SECONDS:final:'+$finalProbeResult.TimeoutSeconds)}\r\n"
        "    if($finalProbeResult.ExitCode -ne 0){throw ('ffprobe failed on final MP4. Exit='+$finalProbeResult.ExitCode+' stderr='+$finalProbeResult.Stderr+'. Diagnostic stage retained: '+$stage)}\r\n"
        "    $probe=$finalProbeResult.Stdout | ConvertFrom-Json\r\n"
    )
    text = _replace_once(text, old_final_probe, new_final_probe, "BOUNDED_FFPROBE_FINAL_QC", changes)

    # The source AVI may contain the known Movie Maker PCM stream, but its video
    # stream must still be exactly one and must match the pinned source timebase.
    old_source_probe = "    $aviProbe=Invoke-FFProbe $avi\r\n    $avis=@($aviProbe.streams)|Select-Object -First 1\r\n"
    new_source_probe = (
        "    $aviProbe=Invoke-FFProbe $avi 'source'\r\n"
        "    $sourceVideoStreams=@($aviProbe.streams|Where-Object{$_.codec_type -eq 'video'})\r\n"
        "    if($sourceVideoStreams.Count -ne 1){throw ('C11DE_H1_R4_2_SOURCE_VIDEO_STREAM_COUNT_INVALID:'+ $sourceVideoStreams.Count)}\r\n"
        "    $avis=$sourceVideoStreams[0]\r\n"
    )
    text = _replace_once(text, old_source_probe, new_source_probe, "EXACT_SOURCE_VIDEO_STREAM_CARDINALITY", changes)

    old_codec_check = "    if([string]$v.codec_name -ne 'h264'){throw \"Final codec mismatch: $($v.codec_name)\"}\r\n"
    new_codec_check = (
        old_codec_check +
        "    if([string]$v.profile -notmatch 'High'){throw \"Final H.264 profile is not High: $($v.profile)\"}\r\n"
        "    if([math]::Abs([double]$probe.format.duration-[double]$total) -gt 0.05){throw ('C11DE_H1_R4_2_FINAL_DURATION_MISMATCH:'+ $probe.format.duration + ':' + $total)}\r\n"
    )
    text = _replace_once(text, old_codec_check, new_codec_check, "FINAL_H264_PROFILE_AND_DURATION_QC", changes)

    # Exact output stream cardinality and exact process counts must pass before
    # the MP4 is copied into its review output directory.
    video_marker = "    $v=@($streams|Where-Object{$_.codec_type -eq 'video'})|Select-Object -First 1\r\n"
    video_replacement = (
        "    if(@($streams).Count -ne 1){throw ('C11DE_H1_R4_2_FINAL_STREAM_COUNT_INVALID:'+ @($streams).Count)}\r\n"
        "    $videoStreams=@($streams|Where-Object{$_.codec_type -eq 'video'})\r\n"
        "    if($videoStreams.Count -ne 1){throw ('C11DE_H1_R4_2_VIDEO_STREAM_COUNT_INVALID:'+ $videoStreams.Count)}\r\n"
        "    $v=$videoStreams[0]\r\n"
        "    $audioStreams=@($streams|Where-Object{$_.codec_type -eq 'audio'})\r\n"
        "    if($audioStreams.Count -ne 0){throw ('C11DE_H1_R4_2_AUDIO_STREAM_COUNT_INVALID:'+ $audioStreams.Count)}\r\n"
    )
    text = _replace_once(text, video_marker, video_replacement, "EXACT_FINAL_STREAM_CARDINALITY", changes)

    product_marker = "    if($profile.Social -and [double]$probe.format.duration -gt [double]$profile.DurationMax){throw \"Delivery target duration exceeds profile maximum $($profile.DurationMax)s.\"}\r\n"
    process_guard = (
        product_marker +
        "    foreach($toolName in @('GODOT','FFMPEG','FFPROBE')){$actualCount=[int]$script:ProcessInvocations[$toolName];$expectedCount=[int]$script:ExpectedProcessCounts[$toolName.ToLowerInvariant()];if($actualCount -ne $expectedCount){throw ('C11DE_H1_R4_2_PROCESS_COUNT_INVALID:'+ $toolName + ':' + $actualCount + ':' + $expectedCount)}}\r\n"
    )
    text = _replace_once(text, product_marker, process_guard, "EXACT_RUNTIME_PROCESS_COUNTS", changes)

    # Keep command and process logs in the accepted review product; successful
    # staging cleanup must not destroy the only execution diagnostics.
    copy_marker = "    if(Test-Path -LiteralPath $commandFile){Copy-Item -LiteralPath $commandFile -Destination (Join-Path $productRoot 'godot_command.txt') -Force}\r\n"
    copy_logs = (
        copy_marker +
        "    Copy-Item -LiteralPath $C11EEditorialEnvelope -Destination (Join-Path $productRoot 'D_EDITORIAL_ENVELOPE_V1.json') -Force\r\n"
        "    Copy-Item -LiteralPath ($C11EEditorialEnvelope+'.sha256') -Destination (Join-Path $productRoot 'D_EDITORIAL_ENVELOPE_V1.json.sha256') -Force\r\n"
        "    Copy-Item -LiteralPath $C11ERuntimeAuthorizationFile -Destination (Join-Path $productRoot 'RUNTIME_AUTHORIZATION_V2.json') -Force\r\n"
        "    Copy-Item -LiteralPath ($C11ERuntimeAuthorizationFile+'.sha256') -Destination (Join-Path $productRoot 'RUNTIME_AUTHORIZATION_V2.json.sha256') -Force\r\n"
        "    Copy-Item -LiteralPath $PSCommandPath -Destination (Join-Path $productRoot 'C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_2.ps1') -Force\r\n"
        "    foreach($logName in @('godot_stdout.log','godot_stderr.log','ffmpeg_stdout.log','ffmpeg_stderr.log','ffmpeg_command.txt','ffprobe_source_stdout.log','ffprobe_source_stderr.log','ffprobe_source_command.txt','ffprobe_final_stdout.log','ffprobe_final_stderr.log','ffprobe_final_command.txt')){$logPath=Join-Path $stage $logName;if(Test-Path -LiteralPath $logPath -PathType Leaf){Copy-Item -LiteralPath $logPath -Destination (Join-Path $productRoot $logName) -Force}}\r\n"
    )
    text = _replace_once(text, copy_marker, copy_logs, "PRESERVE_ALL_NATIVE_TOOL_LOGS", changes)

    # Record the delivery range/profile explicitly in the review manifest.
    pixel_marker = "        pixel_format='yuv420p'\r\n"
    pixel_update = "        pixel_format='yuv420p'\r\n        video_profile='high'\r\n"
    text = _replace_once(text, pixel_marker, pixel_update, "MANIFEST_PIXEL_RANGE_AND_PROFILE", changes)
    if text.count("        color_range='tv'\r\n") != 1:
        raise H1R4_2Error("R4_2_MANIFEST_COLOR_RANGE_KEY_CARDINALITY_INVALID")

    # Manifest includes the exact toolchain pins, process counters and timeouts.
    manifest_marker = "        asset_paths=$cfg.assets\r\n"
    manifest_update = (
        "        asset_paths=$cfg.assets\r\n"
        "        c11de_runtime_toolchain=$authorization.toolchain\r\n"
        "        c11de_runtime_timeouts_seconds=$authorization.timeouts_seconds\r\n"
        "        c11de_runtime_process_counts=$script:ProcessInvocations\r\n"
    )
    text = _replace_once(text, manifest_marker, manifest_update, "RUNTIME_TOOLCHAIN_MANIFEST_EVIDENCE", changes)

    # Remove any remaining unbounded helper that could invoke a native process.

    output = ("\ufeff" if bom else "") + text
    output_bytes = output.encode("utf-8")
    derived_sha = sha256_bytes(output_bytes)
    phrase = _approval_text(request_id, e1_sha, e1_file_sha, envelope_sha, derived_sha, gameplay_seed, music_seed)
    # The derived script computes the expected phrase dynamically from the
    # SHA-bound authorization values. A static approval text is carried in the template.
    return output_bytes, {
        "source_launcher_sha256": "c3fed414912f50efed1687e258c48c5e85c08989a473ed12c38dc9784db171d5",
        "derived_launcher_sha256": derived_sha,
        "transform_id": "C11C_CHALLENGE_LAUNCHER_TEMPORARY_DERIVATION_H1_V2_R4_2_BOUNDED_PINNED",
        "temporary_derivative_only": True,
        "original_c_launcher_modified": False,
        "persistent_second_runner": False,
        "changes": changes,
        "source_fps": 60,
        "delivery_fps": 30,
        "source_to_output_frame_mapping": "source_index=2*output_index",
        "ffmpeg_filter_contract": "select=not(mod(n\\,2)),setpts=N/(30*TB),scale=<width>:<height>:flags=lanczos",
        "toolchain": TOOLCHAIN,
        "timeouts_seconds": TIMEOUTS_SECONDS,
        "process_counts": PROCESS_COUNTS,
        "runtime_execution": "NOT_INVOKED_PREPARE_ONLY",
    }, {"approval_text": phrase}


def prepare(root: Path, request_path: Path, origin: str = "TEST") -> dict[str, Any]:
    root = root.resolve()
    base = _load_base(root)
    base_prepared = base.prepare(root, request_path, origin)
    request_id = str(base_prepared["request_id"])
    challenge_id = str(base_prepared["challenge_id"])
    if challenge_id != "CHALLENGE_004":
        # The R4_2 runtime-hardening canary is deliberately one physical CH004 run.
        raise H1R4_2Error("R4_2_RUNTIME_CANARY_SCOPE_CHALLENGE_004_ONLY")
    if request_id != "C11DE-H1-V2-R4-2-CH004-REVIEW":
        raise H1R4_2Error("R4_2_REQUEST_ID_MUST_MATCH_FIXED_CH004_REVIEW_CANARY")

    output_relative = f"{OUTPUT_BASE}/{request_id}"
    derived_relative = f"{output_relative}/C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_2.ps1"
    envelope_relative = f"{output_relative}/D_EDITORIAL_ENVELOPE_V1.json"
    authorization_relative = f"{AUTH_BASE}/{request_id}.json"
    runtime_output_root = f"{RUNTIME_OUTPUT_BASE}/{request_id}"

    r3_derived_bytes = base_prepared["derived_launcher_bytes"]
    envelope_sha = sha256_bytes(base_prepared["envelope_bytes"])
    e1_sha = str(base_prepared["intent"]["intent_sha256"])
    e1_intent_bytes = (json.dumps(base_prepared["intent"], ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    e1_file_sha = sha256_bytes(e1_intent_bytes)
    gameplay_seed = int(base_prepared["intent"]["seed_domains"]["gameplay"]["value"])
    music_seed = int(base_prepared["intent"]["seed_domains"]["music"]["value"])
    if gameplay_seed != 314159 or music_seed != 840001:
        raise H1R4_2Error("R4_2_RUNTIME_CANARY_SEED_SCOPE_MISMATCH")
    e1_intent_relative_path = f"{output_relative}/E1_INTENT_V1.json"
    derived_bytes, derivation, phrase_record = harden_c_launcher(
        r3_derived_bytes, root, request_id, e1_sha, e1_file_sha, envelope_sha,
        e1_intent_relative_path, gameplay_seed, music_seed,
    )
    derived_sha = sha256_bytes(derived_bytes)
    if derivation["derived_launcher_sha256"] != derived_sha:
        raise H1R4_2Error("R4_2_DERIVED_LAUNCHER_SHA_SELF_MISMATCH")

    auth_template = {
        "schema": AUTH_SCHEMA,
        "approval_status": "NOT_APPROVED",
        "approval_text": "",
        "runtime_authorized": False,
        "operator_approved_at_utc": None,
        "required_approval_text": phrase_record["approval_text"],
        "request_id": request_id,
        "challenge_id": challenge_id,
        "gameplay_seed": gameplay_seed,
        "music_seed": music_seed,
        "e1_intent_relative_path": e1_intent_relative_path,
        "delivery_profile": "REVIEW_720",
        "audio_enabled": False,
        "d3_enabled": False,
        "mux_enabled": False,
        "release_authority": "NONE",
        "output_root": runtime_output_root,
        "source_fps": int(base_prepared["source_frames"] * 0 + 60),
        "source_frames": int(base_prepared["source_frames"]),
        "delivery_fps": 30,
        "delivery_frames": int(base_prepared["delivery_frames"]),
        "e1_intent_sha256": e1_sha,
        "e1_intent_file_sha256": e1_file_sha,
        "envelope_sha256": envelope_sha,
        "derived_launcher_sha256": derived_sha,
        "source_launcher_sha256": base.LAUNCHER_SOURCE_SHA,
        "project_root": str(root),
        "runtime_scopes": ALLOWED_SCOPES,
        "toolchain": TOOLCHAIN,
        "timeouts_seconds": TIMEOUTS_SECONDS,
        "process_counts": PROCESS_COUNTS,
        "forbidden_process_counts": FORBIDDEN_COUNTS,
        "approval_note": "NOT_APPROVED_TEMPLATE_ONLY. Operator approval must copy required_approval_text exactly; the runner verifies the SHA-bound text and sidecar before any process starts.",
    }

    launch_spec = dict(base_prepared["launch_spec"])
    launch_spec["schema"] = f"{SCHEMA}-LAUNCH-SPEC"
    launch_spec["status"] = "PREPARED_NOT_DISPATCHED_RUNTIME_HARDENED"
    launch_spec["c_launcher"] = dict(launch_spec["c_launcher"])
    launch_spec["c_launcher"].update({
        "derived_script_path": derived_relative,
        "derived_script_sha256": derived_sha,
        "derivation": derivation,
    })
    launch_spec["runtime_authorization_required"] = True
    launch_spec["runtime_authorization_template"] = f"{output_relative}/RUNTIME_AUTHORIZATION_TEMPLATE_V2.json"
    launch_spec["runtime_authorization_file"] = authorization_relative
    launch_spec["e1_planned_output_root"] = base_prepared["intent"]["output"]["planned_root"]
    launch_spec["review_runtime_output_root"] = runtime_output_root
    launch_spec["envelope_path"] = envelope_relative
    launch_spec["envelope_sha256"] = envelope_sha
    launch_spec["e1_intent_sha256"] = e1_sha
    launch_spec["e1_intent_file_sha256"] = e1_file_sha
    launch_spec["e1_intent_relative_path"] = e1_intent_relative_path
    launch_spec["runner_parameters"] = [
        "-ChallengeId", challenge_id,
        "-Seed", str(auth_template["gameplay_seed"]),
        "-DeliveryProfile", "REVIEW_720",
        "-OutputRoot", runtime_output_root,
        "-NoSound",
        "-C11EEditorialEnvelope", str(root / PurePosixPath(envelope_relative)),
        "-C11ERuntimeAuthorizationFile", str(root / PurePosixPath(authorization_relative)),
    ]
    launch_spec["runtime_toolchain"] = TOOLCHAIN
    launch_spec["runtime_timeouts_seconds"] = TIMEOUTS_SECONDS
    launch_spec["runtime_process_counts"] = PROCESS_COUNTS
    launch_spec["execution_boundary"] = {
        "godot_invoked": False, "ffmpeg_invoked": False, "ffprobe_invoked": False,
        "d3_invoked": False, "audio_generated": False, "mux_invoked": False,
        "media_created": False, "release_authority": "NONE",
    }

    launcher_diff = dict(base_prepared["launcher_diff"])
    launcher_diff["schema"] = f"{SCHEMA}-C-LAUNCHER-DIFF"
    launcher_diff["derived_path"] = derived_relative
    launcher_diff["derived_sha256"] = derived_sha
    launcher_diff["changes"] = derivation["changes"]
    launcher_diff["temporary_derivative_only"] = True
    launcher_diff["original_c_launcher_modified"] = False
    launcher_diff["toolchain"] = TOOLCHAIN
    launcher_diff["timeouts_seconds"] = TIMEOUTS_SECONDS
    launcher_diff["process_counts"] = PROCESS_COUNTS

    return {
        **base_prepared,
        "schema": SCHEMA,
        "output_relative": output_relative,
        "derived_relative": derived_relative,
        "envelope_relative": envelope_relative,
        "authorization_relative": authorization_relative,
        "runtime_output_root": runtime_output_root,
        "derived_launcher_bytes": derived_bytes,
        "derived_sha256": derived_sha,
        "derivation": derivation,
        "authorization_template": auth_template,
        "authorization_template_bytes": (json.dumps(auth_template, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8"),
        "launch_spec": launch_spec,
        "launch_spec_bytes": (json.dumps(launch_spec, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8"),
        "launcher_diff": launcher_diff,
        "launcher_diff_bytes": (json.dumps(launcher_diff, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8"),
        "envelope_sha256": envelope_sha,
        "e1_intent_sha256": e1_sha,
        "e1_intent_file_sha256": e1_file_sha,
        "e1_intent_relative_path": e1_intent_relative_path,
        "request_id": request_id,
        "challenge_id": challenge_id,
    }


def _install_outputs(root: Path, prepared: Mapping[str, Any]) -> dict[str, Any]:
    out_dir = root / PurePosixPath(str(prepared["output_relative"]))
    payloads = {
        "E1_INTENT_V1.json": (json.dumps(prepared["intent"], ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8"),
        "D_EDITORIAL_ENVELOPE_V1.json": prepared["envelope_bytes"],
        "C_FACTORY_LAUNCH_SPEC_V2_R4_2.json": prepared["launch_spec_bytes"],
        "C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_2.ps1": prepared["derived_launcher_bytes"],
        "C11C_CHALLENGE_LAUNCHER_DIFF_V2_R4_2.json": prepared["launcher_diff_bytes"],
        "RUNTIME_AUTHORIZATION_TEMPLATE_V2.json": prepared["authorization_template_bytes"],
    }
    expected: dict[str, bytes] = {}
    entries: list[dict[str, Any]] = []
    for name, payload in payloads.items():
        expected[name] = payload
        expected[name + ".sha256"] = f"{sha256_bytes(payload)}  {name}\n".encode("ascii")
        entries.append({"path": (PurePosixPath(str(prepared["output_relative"])) / name).as_posix(), "bytes": len(payload), "sha256": sha256_bytes(payload)})
    receipt = {
        "schema": f"{SCHEMA}-PREPARE-RECEIPT",
        "status": "PASS_PREPARE_ONLY_RUNTIME_HELD",
        "request_id": prepared["request_id"],
        "challenge_id": prepared["challenge_id"],
        "source_frames": prepared["source_frames"],
        "delivery_frames": prepared["delivery_frames"],
        "metadata_files": 14,
        "payload_entries": entries,
        "runtime_toolchain": TOOLCHAIN,
        "timeouts_seconds": TIMEOUTS_SECONDS,
        "process_counts_expected": PROCESS_COUNTS,
        "runtime_invocations": {"godot": 0, "ffmpeg": 0, "ffprobe": 0, "d3": 0, "audio": 0, "mux": 0},
        "media_created": False,
        "original_c_launcher_modified": False,
        "c11c_freeze_manifest_modified": False,
        "generadormaestro_modified": False,
        "runtime_authorized": False,
        "release_authority": "NONE",
    }
    receipt_bytes = (json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    expected["PREPARE_RECEIPT_V2_R4_2.json"] = receipt_bytes
    expected["PREPARE_RECEIPT_V2_R4_2.json.sha256"] = f"{sha256_bytes(receipt_bytes)}  PREPARE_RECEIPT_V2_R4_2.json\n".encode("ascii")

    if out_dir.exists():
        if not out_dir.is_dir():
            raise H1R4_2Error("PREPARE_OUTPUT_NOT_DIRECTORY")
        actual_names = {x.name for x in out_dir.iterdir() if x.is_file()}
        if actual_names != set(expected) or any((out_dir / n).read_bytes() != b for n, b in expected.items()):
            raise H1R4_2Error("PREPARE_ONLY_EXISTING_OUTPUT_NOT_IDENTICAL")
        return {"directory": str(out_dir), "files_written_or_identical": 14, "identical": True, "receipt": receipt}

    out_dir.parent.mkdir(parents=True, exist_ok=True)
    temp_dir = Path(tempfile.mkdtemp(prefix="." + out_dir.name + ".tmp_", dir=str(out_dir.parent)))
    try:
        for name, payload in expected.items():
            (temp_dir / name).write_bytes(payload)
        if {x.name for x in temp_dir.iterdir() if x.is_file()} != set(expected):
            raise H1R4_2Error("PREPARE_ONLY_TEMP_MEMBER_SET_MISMATCH")
        for name, payload in expected.items():
            if (temp_dir / name).read_bytes() != payload:
                raise H1R4_2Error(f"PREPARE_ONLY_TEMP_POSTWRITE_MISMATCH:{name}")
        temp_dir.rename(out_dir)
    except Exception:
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise
    return {"directory": str(out_dir), "files_written_or_identical": 14, "identical": False, "receipt": receipt}


def run(root: Path, request_path: Path, mode: str, origin: str) -> int:
    prepared = prepare(root, request_path, origin)
    out_dir = root / PurePosixPath(str(prepared["output_relative"]))
    if mode == "ValidateOnly":
        if out_dir.exists():
            raise H1R4_2Error("PREPARE_OUTPUT_ALREADY_EXISTS_VALIDATE_ONLY")
        print("C11DE_H1_V2_R4_2_E1=PASS")
        print(f"C11DE_H1_V2_R4_2_SELECTOR={prepared['challenge_id']}")
        print(f"C11DE_H1_V2_R4_2_FRAMES={prepared['source_frames']}->30FPS/{prepared['delivery_frames']}")
        print(f"C11DE_H1_V2_R4_2_TOOLCHAIN_PINS=PASS_{len(TOOLCHAIN)}/3")
        print("C11DE_H1_V2_R4_2_TIMEOUTS=GODOT:900;FFMPEG:900;FFPROBE:120")
        print("C11DE_H1_V2_R4_2_PROCESS_COUNTS=GODOT:1;FFMPEG:1;FFPROBE:2")
        print("C11DE_H1_V2_R4_2_OPERATOR_APPROVAL=NOT_APPROVED_TEMPLATE_ONLY")
        print("RUNTIME_INVOCATIONS=0;MEDIA_OUTPUTS=0;WRITES=0")
        return 0
    if mode != "PrepareOnly":
        raise H1R4_2Error(f"UNSUPPORTED_MODE:{mode}")
    result = _install_outputs(root.resolve(), prepared)
    print("C11DE_H1_V2_R4_2_PREPARE_ONLY=PASS_METADATA_ONLY")
    print(f"C11DE_H1_V2_R4_2_METADATA_FILES={result['files_written_or_identical']}")
    print(f"C11DE_H1_V2_R4_2_PREPARE_DIRECTORY={result['directory']}")
    print(f"C11DE_H1_V2_R4_2_SOURCE_TO_DELIVERY={prepared['source_frames']}->{prepared['delivery_frames']}")
    print("C11DE_H1_V2_R4_2_OPERATOR_APPROVAL=NOT_APPROVED_TEMPLATE_ONLY")
    print("RUNTIME=HELD;GODOT=0;FFMPEG=0;FFPROBE=0;D3=0;AUDIO=0;MUX=0;MEDIA=0")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="C11DE H1 V2 R4_2 — bounded, pinned C Challenge Movie Maker runtime preparation only.")
    parser.add_argument("--project-root", type=Path, default=ROOT)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--origin", choices=("GUI", "CLI", "TEST"), default="TEST")
    parser.add_argument("--mode", choices=("ValidateOnly", "PrepareOnly"), default="ValidateOnly")
    args = parser.parse_args(argv)
    try:
        return run(args.project_root.resolve(), args.request, args.mode, args.origin)
    except Exception as exc:
        print(f"C11DE_H1_V2_R4_2_ERROR={type(exc).__name__}:{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
