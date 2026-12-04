import os, sys, unittest
from pathlib import Path
os.environ['SESSION_SECRET']='test-secret-not-for-production'
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
from fastapi.testclient import TestClient
from app.main import app

class SecurityTests(unittest.TestCase):
 def setUp(self):
  self.a=TestClient(app); self.b=TestClient(app)
 def test_admin_authorization(self):
  self.assertEqual(self.a.patch('/api/products/P101',json={'price':123}).status_code,401)
  self.assertEqual(self.a.get('/api/inquiries').status_code,401)
  self.assertEqual(self.a.post('/api/auth/login',json={'username':'guest','password':'guest123'}).status_code,200)
  self.assertEqual(self.a.patch('/api/products/P101',json={'price':123}).status_code,403)
  self.assertEqual(self.a.post('/api/auth/login',json={'username':'jack','password':'aero123'}).status_code,200)
  self.assertEqual(self.a.patch('/api/products/P101',json={'price':890}).status_code,200)
  self.assertEqual(self.a.get('/api/inquiries').status_code,200)
  self.a.post('/api/auth/logout')
  self.assertEqual(self.a.get('/api/inquiries').status_code,401)
 def test_inquiry_private(self):
  payload={'customer_name':'test','company':'test','email':'test@example.com','product_id':'P101','quantity':1,'estimated_total':0,'notes':''}
  self.assertEqual(self.a.post('/api/inquiries',json=payload).status_code,201)
  mine=self.a.get('/api/inquiries/mine').json()
  self.assertEqual(len(mine),1)
  self.assertEqual(self.b.get('/api/inquiries/mine').json(),[])
if __name__=='__main__':unittest.main()
