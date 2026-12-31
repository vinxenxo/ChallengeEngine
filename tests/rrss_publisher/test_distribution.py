import tempfile, unittest
from pathlib import Path
from rrss_publisher.database import connect
from rrss_publisher.editorial import create, transition
from rrss_publisher.distribution import intent, enqueue, work_once
from rrss_publisher.settings import Settings

class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory(); root=Path(self.t.name); c=root/'checkout'; c.mkdir(); (c/'AGENTS.md').write_text('x'); self.s=Settings(root/'db',root/'storage',c)
        db=connect(self.s.database_path); db.execute("INSERT INTO blobs VALUES(?,?,?,?)",('c'*64,1,str(root/'v'),'now')); db.execute("INSERT INTO assets VALUES(?,?,?,?,?,?,?)",('asset',1,'c'*64,'{}','{}','READY_FOR_REVIEW','now')); db.close(); self.content={'language':'es','title':'x','description':'d','hashtags':[],'privacy':'private'}
    def tearDown(self): self.t.cleanup()
    def test_immutable_intent_idempotent_and_disabled_worker(self):
        d=create(self.s,'asset','youtube',self.content); transition(self.s,d['id'],'submit'); transition(self.s,d['id'],'approve'); first=intent(self.s,d['id']); second=intent(self.s,d['id']); self.assertEqual(first['intent_hash'],second['intent_hash']); jid=enqueue(self.s,first['intent_id']); self.assertEqual(jid,enqueue(self.s,first['intent_id'])); self.assertEqual(work_once(self.s),'SIMULATION_COMPLETED'); db=connect(self.s.database_path); self.assertEqual(db.execute("SELECT state FROM distribution_jobs").fetchone()[0],'SIMULATION_COMPLETED'); self.assertEqual(db.execute("SELECT outcome FROM distribution_attempts").fetchone()[0],'SIMULATION_COMPLETED'); db.close()
    def test_invalid_approval_rejected(self):
        d=create(self.s,'asset','youtube',self.content)
        with self.assertRaises(ValueError): intent(self.s,d['id'])
