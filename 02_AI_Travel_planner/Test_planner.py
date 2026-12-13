import unittest
from unittest.mock import patch,Mock
from planner import *
class Tests(unittest.TestCase):
    def test_budget_and_preferences(self):
        p=[{'name':'A','kind':'museum'},{'name':'B','kind':'park'}]
        r=plan(p,1,2100,['museum']); self.assertEqual(r['days'][0][0]['name'],'A'); self.assertLessEqual(r['estimated_total'],2100)
    def test_low_budget(self): self.assertIsNone(plan([],2,100,[])['estimated_total'])
    def test_empty(self): self.assertEqual(plan([],1,2000,[])['days'],[[]])
    @patch('planner.requests.get')
    def test_kb_parsing(self,get):
        a,b=Mock(),Mock(); a.json.return_value={'search':[{'id':'Q1'}]}; b.json.return_value={'results':{'bindings':[{'place':{'value':'http://www.wikidata.org/entity/Q2'},'placeLabel':{'value':'Example park'},'kind':{'value':'park'}}]}}; get.side_effect=[a,b]
        self.assertEqual(fetch_places('Example')[0]['kind'],'park')
if __name__=='__main__': unittest.main()
