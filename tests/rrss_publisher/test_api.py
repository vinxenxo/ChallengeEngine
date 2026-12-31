import tempfile, unittest
from pathlib import Path
from fastapi.testclient import TestClient
from rrss_publisher.app import create_app
from rrss_publisher.database import connect
from rrss_publisher.settings import Settings

class ApiTests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory(); root=Path(self.t.name); c=root/'checkout'; c.mkdir(); (c/'AGENTS.md').write_text('x'); self.s=Settings(root/'db',root/'storage',c); db=connect(self.s.database_path); db.execute("INSERT INTO blobs VALUES(?,?,?,?)",('b'*64,2,str(root/'v'),'now')); db.execute("INSERT INTO assets VALUES(?,?,?,?,?,?,?)",('asset',1,'b'*64,'{}','{}','READY_FOR_REVIEW','now')); db.close(); self.client=TestClient(create_app(self.s))
    def tearDown(self): self.t.cleanup()
    def test_health_assets_and_strict_draft_api(self):
        self.assertEqual(self.client.get('/health/live').status_code,200); self.assertEqual(self.client.get('/health/ready').status_code,200); self.assertEqual(self.client.get('/api/v1/assets').status_code,200)
        body={'asset_id':'asset','platform':'youtube','content':{'language':'es','title':'x','description':'d','hashtags':[],'privacy':'private'}}
        response=self.client.post('/api/v1/editorial/drafts',json={**body,'unexpected':1}); self.assertEqual(response.status_code,422)
        response=self.client.post('/api/v1/editorial/drafts',json=body); self.assertEqual(response.status_code,200); draft=response.json(); self.assertNotIn('storage_path',draft)
        missing=dict(body); missing['asset_id']='missing'; self.assertEqual(self.client.post('/api/v1/editorial/drafts',json=missing).status_code,404)
        self.assertEqual(self.client.post(f"/api/v1/editorial/drafts/{draft['id']}/approve").status_code,409)
        self.assertEqual(self.client.patch(f"/api/v1/editorial/drafts/{draft['id']}",json={'content':body['content']}).status_code,422)
        self.assertEqual(self.client.get(f"/api/v1/editorial/drafts/{draft['id']}/history").status_code,200)
        history=self.client.get(f"/api/v1/editorial/drafts/{draft['id']}/history").json(); self.assertEqual(history['audit'][0]['action'],'CREATED'); self.assertEqual(history['audit'][0]['actor'],'operator')
        self.assertEqual(self.client.get('/api/v1/editorial/drafts?limit=0').status_code,422)
        self.assertEqual(self.client.get('/api/v1/editorial/drafts?limit=101').status_code,422)
