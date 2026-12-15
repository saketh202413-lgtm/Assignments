import unittest
from bayes import *
class Tests(unittest.TestCase):
    def test_normalization(self): self.assertAlmostEqual(sum(joint(*v) for v in product([False,True],repeat=5)),1)
    def test_prior(self): self.assertAlmostEqual(infer('B',{}),.001)
    def test_posterior(self): self.assertAlmostEqual(infer('B',{'J':True,'M':True}),.284171835,places=8)
    def test_pgmpy(self):
        try: from pgmpy.inference import VariableElimination
        except ImportError: self.skipTest('pgmpy not installed')
        result=VariableElimination(pgmpy_model()).query(['B'],evidence={'J':1,'M':1}); self.assertAlmostEqual(result.values[1],infer('B',{'J':True,'M':True}))
if __name__=='__main__': unittest.main()
