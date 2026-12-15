import unittest
from graph import *
class Tests(unittest.TestCase):
    def test_location(self): self.assertIn((EX.Charminar,EX.locatedIn,EX.Hyderabad),build())
    def test_inference(self): self.assertEqual(len(set(infer(build()).subjects(RDF.type,EX.Attraction))),2)
if __name__=='__main__': unittest.main()
