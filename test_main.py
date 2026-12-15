import unittest
from main import *
class Tests(unittest.TestCase):
 def setUp(self):self.records=json.loads((BASE/'case.json').read_text());self.g=build(self.records)
 def test_relationship(self):self.assertIn((N.Record_O1,N.providedBy,N.WitnessA),self.g)
 def test_shared_location(self):self.assertEqual(len(retrieve(self.g,'LocationX')),3)
 def test_conflict(self):self.assertTrue(any('O1 / O2' in f for f in flags(self.records)))
 def test_missing(self):self.assertIn('O4: missing source',flags(self.records))
 def test_uncertainty(self):self.assertGreater(posterior(.8),posterior(.2))
if __name__=='__main__':unittest.main()
