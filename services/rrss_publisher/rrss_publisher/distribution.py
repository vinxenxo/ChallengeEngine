from __future__ import annotations
import json
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from uuid import uuid4
from .database import connect

def stamp(): return datetime.now(UTC).isoformat()
def canonical(value): return json.dumps(value, sort_keys=True, separators=(",", ":"))
def intent(settings, draft_id):
    conn=connect(settings.database_path)
    try:
        row=conn.execute("SELECT d.*,a.sha256 FROM editorial_drafts d JOIN assets a ON a.asset_id=d.asset_id AND a.revision=d.asset_revision WHERE d.id=?",(draft_id,)).fetchone()
        if not row: raise LookupError("draft not found")
        approval=conn.execute("SELECT id,video_sha256,status FROM editorial_approvals WHERE draft_id=? AND draft_version=? AND status='VALID' ORDER BY created_at DESC LIMIT 1",(draft_id,row['version'])).fetchone()
        if row['state']!='APPROVED' or not approval or approval['video_sha256'] != row['sha256']: raise ValueError("draft has no matching valid approval")
        content=json.loads(row['content_json']); data={'asset_id':row['asset_id'],'asset_revision':row['asset_revision'],'video_sha256':row['sha256'],'draft_id':draft_id,'draft_version':row['version'],'editorial_content_hash':row['content_hash'],'platform':row['platform'],'privacy':content['privacy'],'approval_id':approval['id'],'approval_status':approval['status'],'scheduled_at':None,'schema_version':'1.0','policy_version':'local-v1'}; digest=sha256(canonical(data).encode()).hexdigest(); data['intent_hash']=digest; body=canonical(data); existing=conn.execute("SELECT intent_id FROM distribution_intents WHERE intent_hash=?",(digest,)).fetchone()
        if existing: return dict(conn.execute("SELECT * FROM distribution_intents WHERE intent_id=?",(existing[0],)).fetchone())
        iid=str(uuid4()); conn.execute("BEGIN IMMEDIATE"); conn.execute("INSERT INTO distribution_intents VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",(iid,data['asset_id'],data['asset_revision'],data['video_sha256'],data['draft_id'],data['draft_version'],data['editorial_content_hash'],data['platform'],data['privacy'],data['approval_id'],data['approval_status'],None,data['schema_version'],data['policy_version'],body,digest,stamp())); conn.execute("COMMIT"); data['intent_id']=iid; return data
    finally: conn.close()
def enqueue(settings, intent_id):
    conn=connect(settings.database_path)
    try:
        if not conn.execute("SELECT 1 FROM distribution_intents WHERE intent_id=?",(intent_id,)).fetchone(): raise LookupError("intent not found")
        existing=conn.execute("SELECT job_id FROM distribution_jobs WHERE intent_id=?",(intent_id,)).fetchone()
        if existing: return existing[0]
        jid=str(uuid4()); now=stamp(); conn.execute("INSERT INTO distribution_jobs(job_id,intent_id,state,available_at,created_at,updated_at) VALUES(?,?,?,?,?,?)",(jid,intent_id,'QUEUED',now,now,now)); return jid
    finally: conn.close()

def claim(settings, worker_id='sim-worker', now=None):
    now = now or stamp(); conn=connect(settings.database_path)
    try:
        conn.execute("BEGIN IMMEDIATE"); row=conn.execute("SELECT * FROM distribution_jobs WHERE state='QUEUED' AND available_at<=? ORDER BY available_at LIMIT 1",(now,)).fetchone()
        if not row: conn.execute("COMMIT"); return None
        token=str(uuid4()); until=(datetime.fromisoformat(now)+timedelta(minutes=5)).isoformat(); attempt=row['attempts']+1
        conn.execute("UPDATE distribution_jobs SET state='RUNNING',lease_owner=?,lease_token=?,lease_until=?,attempts=?,updated_at=? WHERE job_id=? AND state='QUEUED'",(worker_id,token,until,attempt,now,row['job_id']))
        conn.execute("INSERT INTO distribution_attempts(job_id,attempt_no,outcome,provider_id,detail_json,created_at,worker_id,lease_token,started_at) VALUES(?,?,?,?,?,?,?,?,?)",(row['job_id'],attempt,'STARTED',None,'{}',now,worker_id,token,now)); conn.execute("COMMIT"); return {'job_id':row['job_id'],'token':token,'attempt':attempt,'lease_until':until}
    finally: conn.close()
def work_once(settings, worker_id='sim-worker'):
    conn=connect(settings.database_path)
    try:
        conn.execute("BEGIN IMMEDIATE"); row=conn.execute("SELECT * FROM distribution_jobs WHERE state='QUEUED' AND available_at<=? ORDER BY available_at LIMIT 1",(stamp(),)).fetchone()
        if not row: conn.execute("COMMIT"); return None
        token=str(uuid4()); until=(datetime.now(UTC)+timedelta(minutes=5)).isoformat(); started=stamp(); attempt_no=row['attempts']+1; conn.execute("UPDATE distribution_jobs SET state='RUNNING',lease_owner=?,lease_token=?,lease_until=?,attempts=?,updated_at=? WHERE job_id=?",(worker_id,token,until,attempt_no,started,row['job_id'])); conn.execute("INSERT INTO distribution_attempts(job_id,attempt_no,outcome,provider_id,detail_json,created_at,worker_id,lease_token,started_at) VALUES(?,?,?,?,?,?,?,?,?)",(row['job_id'],attempt_no,'STARTED',None,'{}',started,worker_id,token,started)); conn.execute("COMMIT")
        now=stamp(); conn.execute("BEGIN IMMEDIATE"); current=conn.execute("SELECT * FROM distribution_jobs WHERE job_id=? AND state='RUNNING' AND lease_owner=? AND lease_token=? AND lease_until>?",(row['job_id'],worker_id,token,now)).fetchone()
        if not current: conn.execute("ROLLBACK"); return 'LEASE_REJECTED'
        changed=conn.execute("UPDATE distribution_jobs SET state='SIMULATION_COMPLETED',updated_at=? WHERE job_id=? AND state='RUNNING' AND lease_owner=? AND lease_token=?",(now,row['job_id'],worker_id,token)).rowcount
        if changed != 1: conn.execute("ROLLBACK"); return 'LEASE_REJECTED'
        conn.execute("UPDATE distribution_attempts SET outcome='SIMULATION_COMPLETED',detail_json=?,finished_at=? WHERE job_id=? AND attempt_no=? AND outcome='STARTED'",('{"publication_enabled":false}',now,row['job_id'],current['attempts'])); conn.execute("COMMIT"); return 'SIMULATION_COMPLETED'
    finally: conn.close()

def reclaim_expired(settings, worker_id='recovery', now=None):
    conn=connect(settings.database_path)
    try:
        now=now or stamp(); conn.execute("BEGIN IMMEDIATE"); rows=conn.execute("SELECT job_id FROM distribution_jobs WHERE state='RUNNING' AND lease_until<=?",(now,)).fetchall(); recovered=[]
        for row in rows:
            conn.execute("UPDATE distribution_attempts SET outcome='LEASE_EXPIRED',finished_at=? WHERE job_id=? AND outcome='STARTED'",(now,row['job_id']))
            conn.execute("UPDATE distribution_jobs SET state='QUEUED',lease_owner=NULL,lease_token=NULL,lease_until=NULL,available_at=?,updated_at=? WHERE job_id=? AND state='RUNNING'",(now,now,row['job_id'])); recovered.append(row['job_id'])
        conn.execute("COMMIT"); return recovered
    finally: conn.close()

def finalize_simulation(settings, job_id, worker_id, token, now=None):
    now=now or stamp(); conn=connect(settings.database_path)
    try:
        conn.execute("BEGIN IMMEDIATE"); row=conn.execute("SELECT * FROM distribution_jobs WHERE job_id=? AND state='RUNNING' AND lease_owner=? AND lease_token=? AND lease_until>?",(job_id,worker_id,token,now)).fetchone()
        if not row: conn.execute("ROLLBACK"); return False
        changed=conn.execute("UPDATE distribution_jobs SET state='SIMULATION_COMPLETED',updated_at=? WHERE job_id=? AND state='RUNNING' AND lease_owner=? AND lease_token=?",(now,job_id,worker_id,token)).rowcount
        if changed != 1: conn.execute("ROLLBACK"); return False
        conn.execute("UPDATE distribution_attempts SET outcome='SIMULATION_COMPLETED',detail_json=?,finished_at=? WHERE job_id=? AND attempt_no=? AND outcome='STARTED'",('{"publication_enabled":false}',now,job_id,row['attempts'])); conn.execute("COMMIT"); return True
    finally: conn.close()

def retry_job(settings, job_id, transient=True, max_attempts=3, now=None):
    now=now or stamp(); conn=connect(settings.database_path)
    try:
        conn.execute("BEGIN IMMEDIATE"); row=conn.execute("SELECT * FROM distribution_jobs WHERE job_id=?",(job_id,)).fetchone()
        if not row: raise LookupError("job not found")
        if not transient: conn.execute("UPDATE distribution_jobs SET state='FAILED_PERMANENT',last_error='permanent',updated_at=? WHERE job_id=?",(now,job_id)); conn.execute("COMMIT"); return 'FAILED_PERMANENT'
        if row['attempts'] >= max_attempts: conn.execute("UPDATE distribution_jobs SET state='FAILED_PERMANENT',last_error='max attempts',updated_at=? WHERE job_id=?",(now,job_id)); conn.execute("COMMIT"); return 'FAILED_PERMANENT'
        delay=2 ** max(0,row['attempts']-1); available=(datetime.fromisoformat(now)+timedelta(seconds=delay)).isoformat(); conn.execute("UPDATE distribution_jobs SET state='RETRY_WAIT',available_at=?,updated_at=? WHERE job_id=?",(available,now,job_id)); conn.execute("COMMIT"); return 'RETRY_WAIT'
    finally: conn.close()

def mark_unknown(settings, job_id, reason='possible external effect'):
    conn=connect(settings.database_path)
    try:
        conn.execute("BEGIN IMMEDIATE"); changed=conn.execute("UPDATE distribution_jobs SET state='UNKNOWN_OUTCOME',last_error=? WHERE job_id=? AND state='RUNNING'",(reason,job_id)).rowcount
        if changed != 1: conn.execute("ROLLBACK"); return False
        conn.execute("UPDATE distribution_attempts SET outcome='UNKNOWN_OUTCOME',detail_json=? WHERE job_id=? AND outcome='STARTED'",(json.dumps({'reason':reason}),job_id)); conn.execute("COMMIT"); return True
    finally: conn.close()

def reconcile(settings, job_id, result):
    if result not in {'CONFIRMED','NOT_PERFORMED','UNRESOLVED'}: raise ValueError('invalid reconciliation result')
    conn=connect(settings.database_path)
    try:
        conn.execute("BEGIN IMMEDIATE"); row=conn.execute("SELECT state FROM distribution_jobs WHERE job_id=?",(job_id,)).fetchone()
        if not row or row['state']!='UNKNOWN_OUTCOME': raise ValueError('job is not uncertain')
        state={'CONFIRMED':'SUCCEEDED','NOT_PERFORMED':'RETRY_WAIT','UNRESOLVED':'UNKNOWN_OUTCOME'}[result]; conn.execute("UPDATE distribution_jobs SET state=?,last_error=? WHERE job_id=?",(state,'reconciled:'+result,job_id)); conn.execute("COMMIT"); return state
    finally: conn.close()

def cancel(settings, job_id):
    conn=connect(settings.database_path)
    try:
        conn.execute("BEGIN IMMEDIATE"); row=conn.execute("SELECT state FROM distribution_jobs WHERE job_id=?",(job_id,)).fetchone()
        if not row: raise LookupError('job not found')
        if row['state'] not in {'QUEUED','RETRY_WAIT'}: raise ValueError('job cannot be cancelled in current state')
        conn.execute("UPDATE distribution_jobs SET state='CANCELLED',updated_at=? WHERE job_id=?",(stamp(),job_id)); conn.execute("COMMIT"); return 'CANCELLED'
    finally: conn.close()
