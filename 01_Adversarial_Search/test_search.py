import unittest
from search import *
class Tests(unittest.TestCase):
    def test_win(self):
        for fn in [minimax,alpha_beta,heuristic_alpha_beta,mcts]: self.assertEqual(fn('XX.OO....','X')[0],2)
    def test_block(self):
        for fn in [minimax,alpha_beta,heuristic_alpha_beta,mcts]: self.assertEqual(fn('OO.X...X.','X')[0],2)
    def test_draw_and_pruning(self):
        a=minimax('.........','X'); b=alpha_beta('.........','X')
        self.assertEqual(a[1],0); self.assertEqual(a[1],b[1]); self.assertLess(b[2],a[2])
    def test_terminal(self):
        for fn in [minimax,alpha_beta,heuristic_alpha_beta,mcts]: self.assertIsNone(fn('XXXOO....','O')[0])
    def test_heuristic_full_depth(self):
        self.assertEqual(heuristic_alpha_beta('XX.OO....','X',5)[1],minimax('XX.OO....','X')[1])
if __name__=='__main__': unittest.main()
