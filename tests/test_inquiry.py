import sys, types, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'backend'))
db = types.ModuleType('app.db')
db.USE_POSTGRES = False
db.MEMORY_STORE = {'products':[{'id':'P101','name':'滑鼠','price':890,'is_active':True}], 'inquiries':[], 'next_inquiry_id':1}
db.get_db_connection = None
sys.modules['app.db'] = db
from app.services import inquiry_service
class InquiryTest(unittest.TestCase):
 def setUp(self):
  db.MEMORY_STORE['products'][0]['is_active'] = True
 def payload(self):
  return dict(customer_name='A',company='B',email='a@b.c',product_id='P101',quantity=2,estimated_total=1,notes='')
 def test_recalculate_on_server(self):
  self.assertEqual(inquiry_service.create_inquiry(self.payload())['estimated_total'],1930)
 def test_reject_inactive(self):
  db.MEMORY_STORE['products'][0]['is_active'] = False
  with self.assertRaises(ValueError): inquiry_service.create_inquiry(self.payload())
if __name__=='__main__':unittest.main()
