#!/usr/bin/env python3
from __future__ import annotations
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]

def sha(path: pathlib.Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):
            h.update(chunk)
    return h.hexdigest()

m_path=ROOT/'MANIFEST.json'
m_bytes=m_path.read_bytes()
m=json.loads(m_bytes)
expected=hashlib.sha256(m_bytes).hexdigest()
sc=(ROOT/'MANIFEST.json.sha256').read_text(encoding='ascii').split()[0]
assert sc==expected, 'MANIFEST_SIDECAR_MISMATCH'
assert m['payload_count']==len(m['payloads']), 'PAYLOAD_COUNT_MISMATCH'
for item in m['payloads']:
    p=(ROOT/item['path']).resolve()
    p.relative_to(ROOT)
    assert p.is_file(), f"PAYLOAD_MISSING:{item['path']}"
    assert p.stat().st_size==item['bytes'], f"PAYLOAD_SIZE_MISMATCH:{item['path']}"
    assert sha(p)==item['sha256'], f"PAYLOAD_SHA256_MISMATCH:{item['path']}"
# Check the included evidence is self-consistent.
a=json.loads((ROOT/'evidence/SNAPSHOT_MEDIA_AUDIT.json').read_text(encoding='utf-8'))
assert a['status']=='BLOCKED_SOURCE_MEDIA_REVALIDATION'
assert a['loop']['source_manifests_pass']==6 and a['loop']['composite_manifests_pass']==6
assert a['loop']['source_frames_manifest_records']==3990 and a['loop']['composite_manifest_records']==3990
assert a['loop']['png_payloads_missing']==7980
assert a['drill']['receipts_pass']==6 and a['drill']['native_mp4_present_and_rehashed']==0 and a['drill']['wav_present_and_rehashed']==0
print('DROP_VERIFY=PASS')
print(f"PAYLOADS={m['payload_count']}/{m['payload_count']}")
print('SNAPSHOT_AUDIT=BLOCKED_EXPECTED;LOOP_MANIFESTS=12/12;RECORDS=3990+3990;PNG_MISSING=7980;DRILL_RECEIPTS=6/6;DRILL_MEDIA=0/24')
print('NO_PROCESS_LAUNCH;NO_MEDIA;NO_PROJECT_WRITES')
