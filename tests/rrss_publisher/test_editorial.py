import json, tempfile, unittest
from pathlib import Path
from rrss_publisher.database import connect
from rrss_publisher.editorial import create, edit, transition
from rrss_publisher.settings import Settings

class EditorialTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory(); self.t=t; root=Path(t.name); c=root/'checkout'; c.mkdir(); (c/'AGENTS.md').write_text('x'); self.s=Settings(root/'db',root/'storage',c)
        db=connect(self.s.database_path); db.execute("INSERT INTO blobs VALUES(?,?,?,?)",('a'*64,1,str(root/'v.mp4'),'now')); db.execute("INSERT INTO assets VALUES(?,?,?,?,?,?,?)",('asset',1,'a'*64,'{}','{}','READY_FOR_REVIEW','now')); db.close()
        self.content={"language":"es","title":"Título","description":"Desc","hashtags":["#x"],"privacy":"private"}
    def tearDown(self): self.t.cleanup()
    def test_exact_approval_and_edit_invalidation(self):
        d=create(self.s,'asset','youtube',self.content); self.assertEqual(d['state'],'DRAFT'); transition(self.s,d['id'],'submit'); approved=transition(self.s,d['id'],'approve'); self.assertEqual(approved['state'],'APPROVED'); changed=dict(self.content); changed['title']='Nuevo'; edited=edit(self.s,d['id'],changed); self.assertEqual(edited['state'],'DRAFT'); self.assertEqual(edited['version'],2)
    def test_invalid_transition(self):
        content=dict(self.content); content['privacy']='public'
        d=create(self.s,'asset','instagram',content)
        with self.assertRaises(ValueError): transition(self.s,d['id'],'approve')
