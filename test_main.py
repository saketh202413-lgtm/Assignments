import unittest
from main import *
class Tests(unittest.TestCase):
 def test_semantic(self):self.assertIn('MuseumA',[r['id'] for r in candidates(['heritage'])])
 def test_membership(self):self.assertEqual(triangle(.5,0,.5,1),1)
 def test_budget(self):self.assertLessEqual(plan(['heritage','nature'],400,2)[1],400)
 def test_access(self):self.assertTrue(all(r['accessibilityStatus']=='supported' for _,vs in plan(['heritage','nature'],1500,2,True)[0] for r,*_ in vs))
 def test_closure(self):self.assertNotIn('MuseumA',[r['id'] for _,vs in plan(['heritage'],1500,2,closed=['MuseumA'])[0] for r,*_ in vs])
 def test_hours(self):self.assertTrue(all(a>=r['openingTime'] and b<=r['closingTime'] and (b<=780 or a>=840) for _,vs in plan(['heritage','nature'],1500,2)[0] for r,a,b,_ in vs))
if __name__=='__main__':unittest.main()
