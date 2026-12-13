# Adversarial search
The board is a nine-character string in row-major order; `.` means empty. X starts. Inputs are assumed to be legal positions with the correct player to move. Each function returns (move index, score, work count). Exact scores are ±100 or 0; MCTS scores are average rewards in [-1,1] and its work count is simulations, not nodes.

- Minimax recursively maximizes or minimizes terminal utility. Time O(b^m), DFS auxiliary space O(bm).
- Alpha-beta maintains lower and upper bounds and cuts off when alpha >= beta. Worst time O(b^m), ideal ordering O(b^(m/2)).
- Heuristic alpha-beta stops at a depth limit (default 3), scoring unblocked winning lines (one mark: 1; two: 5). Terminal scores override heuristic scores. It is not guaranteed optimal at limited depth.
- MCTS performs selection using UCT, expansion, random rollout and backpropagation. Opponent selection minimizes root reward while retaining exploration. Final choice is the most visited child. Fixed seed makes tests reproducible; finite simulations do not guarantee optimality. With I simulations and maximum depth m, storage is O(I), and work is roughly O(I*m*b) with child scanning.

Run `python search.py` and `python -m unittest -v`. Tests cover immediate win, forced block, draw, pruning, terminal state and full-depth heuristic agreement. See recorded outputs.

Reference: Russell & Norvig, Artificial Intelligence: A Modern Approach, adversarial search; https://www.chessprogramming.org/Monte-Carlo_Tree_Search
