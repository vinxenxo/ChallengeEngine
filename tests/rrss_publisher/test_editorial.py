import json, tempfile, unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from rrss_publisher.database import connect
from rrss_publisher.editorial import create, edit, transition, InvalidTransitionError
from rrss_publisher.settings import Settings

class EditorialTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory(); self.t=t; root=Path(t.name); c=root/'checkout'; c.mkdir(); (c/'AGENTS.md').write_text('x'); self.s=Settings(root/'db',root/'storage',c)
        db=connect(self.s.database_path); db.execute("INSERT INTO blobs VALUES(?,?,?,?)",('a'*64,1,str(root/'v.mp4'),'now')); db.execute("INSERT INTO assets VALUES(?,?,?,?,?,?,?)",('asset',1,'a'*64,'{}','{}','READY_FOR_REVIEW','now')); db.close()
        self.content={"language":"es","title":"Título","description":"Desc","hashtags":["#x"],"privacy":"private"}
    def tearDown(self): self.t.cleanup()
    def test_exact_approval_and_edit_invalidation(self):
        d=create(self.s,'asset','youtube',self.content); self.assertEqual(d['state'],'DRAFT'); transition(self.s,d['id'],'submit'); approved=transition(self.s,d['id'],'approve'); self.assertEqual(approved['state'],'APPROVED'); conn=connect(self.s.database_path); old=conn.execute("SELECT video_sha256,content_hash,draft_version,status FROM editorial_approvals").fetchone(); self.assertEqual(old['video_sha256'],'a'*64); conn.close(); changed=dict(self.content); changed['title']='Nuevo'; edited=edit(self.s,d['id'],changed,expected_version=1); self.assertEqual(edited['state'],'DRAFT'); self.assertEqual(edited['version'],2); conn=connect(self.s.database_path); invalid=conn.execute("SELECT status,content_hash,draft_version FROM editorial_approvals").fetchone(); conn.close(); self.assertEqual((invalid['status'],invalid['content_hash'],invalid['draft_version']),('INVALIDATED',old['content_hash'],1))
    def test_invalid_transition(self):
        content=dict(self.content); content['privacy']='public'
        d=create(self.s,'asset','instagram',content)
        with self.assertRaises(InvalidTransitionError): transition(self.s,d['id'],'approve')

    def test_invalid_nested_editorial_types(self):
        bad=dict(self.content); bad['language']=3
        with self.assertRaisesRegex(ValueError,'types'): create(self.s,'asset','youtube',bad)
        bad=dict(self.content); bad['hashtags']=['broken']
        with self.assertRaisesRegex(ValueError,'types'): create(self.s,'asset','youtube',bad)

    def test_two_independent_edits_one_stale(self):
        d=create(self.s,'asset','youtube',self.content)
        def attempt(title):
            value=dict(self.content); value['title']=title
            try: edit(self.s,d['id'],value,expected_version=1); return 'ok'
            except Exception as exc: return type(exc).__name__
        with ThreadPoolExecutor(max_workers=2) as pool: results=list(pool.map(attempt,['A','B']))
        self.assertEqual(results.count('ok'),1); self.assertEqual(results.count('StaleVersionError'),1)

    def test_two_concurrent_approvals_one_valid(self):
        d=create(self.s,'asset','youtube',self.content); transition(self.s,d['id'],'submit')
        def attempt(_):
            try: transition(self.s,d['id'],'approve'); return 'ok'
            except Exception as exc: return type(exc).__name__
        with ThreadPoolExecutor(max_workers=2) as pool: results=list(pool.map(attempt,[1,2]))
        self.assertEqual(results.count('ok'),1); self.assertEqual(results.count('InvalidTransitionError'),1)
        conn=connect(self.s.database_path); self.assertEqual(conn.execute("SELECT COUNT(*) FROM editorial_approvals WHERE status='VALID'").fetchone()[0],1); self.assertEqual(conn.execute("SELECT state FROM editorial_drafts WHERE id=?",(d['id'],)).fetchone()[0],'APPROVED'); conn.close()

    def test_edit_and_approval_race_is_consistent(self):
        d=create(self.s,'asset','youtube',self.content); transition(self.s,d['id'],'submit')
        def approve():
            try: transition(self.s,d['id'],'approve'); return 'approved'
            except Exception as exc: return type(exc).__name__
        def edit_it():
            changed=dict(self.content); changed['title']='raced'
            try: edit(self.s,d['id'],changed,expected_version=1); return 'edited'
            except Exception as exc: return type(exc).__name__
        with ThreadPoolExecutor(max_workers=2) as pool: results=list(pool.map(lambda f:f(),[approve,edit_it]))
        conn=connect(self.s.database_path); row=conn.execute("SELECT state,version,content_hash FROM editorial_drafts WHERE id=?",(d['id'],)).fetchone(); approvals=conn.execute("SELECT draft_version,content_hash,status FROM editorial_approvals").fetchall(); conn.close()
        self.assertIn(row['state'], {'APPROVED','DRAFT'}); self.assertLessEqual(sum(a['status']=='VALID' for a in approvals),1)

    def test_transition_matrix(self):
        # Matrix follows the implemented state machine; edit is the only
        # operation that creates a new revision and is valid from any state.
        expected = {'DRAFT': {'submit':'PENDING_REVIEW','edit':'DRAFT','approve':None,'reject':None,'cancel':'CANCELLED'}, 'PENDING_REVIEW': {'approve':'APPROVED','reject':'REJECTED','cancel':'CANCELLED','edit':'DRAFT','submit':None}, 'APPROVED': {'submit':None,'approve':None,'reject':None,'cancel':None,'edit':'DRAFT'}, 'REJECTED': {'submit':None,'approve':None,'reject':None,'cancel':'CANCELLED','edit':'DRAFT'}, 'CANCELLED': {'submit':None,'approve':None,'reject':None,'cancel':None,'edit':'DRAFT'}}
        for state, actions in expected.items():
            for action, target in actions.items():
                d=create(self.s,'asset','youtube',self.content); conn=connect(self.s.database_path); conn.execute("UPDATE editorial_drafts SET state=? WHERE id=?",(state,d['id'])); conn.close()
                if action == 'edit':
                    result=edit(self.s,d['id'],{**self.content,'title':'matrix'},expected_version=1); self.assertEqual(result['state'],target)
                else:
                    try: result=transition(self.s,d['id'],action)
                    except InvalidTransitionError:
                        self.assertIsNone(target)
                        cleanup=connect(self.s.database_path); cleanup.execute("DELETE FROM editorial_audit WHERE draft_id=?",(d['id'],)); cleanup.execute("DELETE FROM editorial_drafts WHERE id=?",(d['id'],)); cleanup.close(); continue
                    self.assertEqual(result['state'],target)
                cleanup=connect(self.s.database_path); cleanup.execute("DELETE FROM editorial_approvals WHERE draft_id=?",(d['id'],)); cleanup.execute("DELETE FROM editorial_audit WHERE draft_id=?",(d['id'],)); cleanup.execute("DELETE FROM editorial_drafts WHERE id=?",(d['id'],)); cleanup.close()
