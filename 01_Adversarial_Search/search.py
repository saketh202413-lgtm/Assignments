import math
import random
from dataclasses import dataclass, field

LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
def other(p): return 'O' if p == 'X' else 'X'
def moves(b): return [i for i,v in enumerate(b) if v == '.']
def play(b,i,p): return b[:i]+p+b[i+1:]
def winner(b):
    for a,c,d in LINES:
        if b[a] != '.' and b[a] == b[c] == b[d]: return b[a]
    return None

def terminal(b): return winner(b) is not None or not moves(b)
def utility(b,p): return 100 if winner(b)==p else -100 if winner(b)==other(p) else 0

def heuristic(b,p):
    score=0
    for line in LINES:
        s=[b[i] for i in line]
        if other(p) not in s: score += [0,1,5,0][s.count(p)]
        if p not in s: score -= [0,1,5,0][s.count(other(p))]
    return score

def minimax(board, player):
    nodes=0
    def visit(b,p):
        nonlocal nodes
        nodes+=1
        if terminal(b): return utility(b,player),None
        candidates=[(visit(play(b,i,p),other(p))[0],i) for i in moves(b)]
        return (max if p==player else min)(candidates,key=lambda x:x[0])
    value,move=visit(board,player)
    return move,value,nodes

def alpha_beta(board,player,depth=None):
    nodes=0
    def visit(b,p,a,z,left):
        nonlocal nodes
        nodes+=1
        if terminal(b): return utility(b,player),None
        if left==0: return heuristic(b,player),None
        maximize=p==player
        best=-math.inf if maximize else math.inf
        choice=None
        for i in moves(b):
            v,_=visit(play(b,i,p),other(p),a,z,None if left is None else left-1)
            if (maximize and v>best) or (not maximize and v<best): best,choice=v,i
            if maximize: a=max(a,best)
            else: z=min(z,best)
            if a>=z: break
        return best,choice
    value,move=visit(board,player,-math.inf,math.inf,depth)
    return move,value,nodes

def heuristic_alpha_beta(board,player,depth=3):
    if depth<1: raise ValueError('Depth must be positive')
    return alpha_beta(board,player,depth)

@dataclass
class Node:
    board: str
    turn: str
    parent: object=None
    move: int=None
    children: list=field(default_factory=list)
    visits: int=0
    total: float=0
    def __post_init__(self): self.untried=[] if terminal(self.board) else moves(self.board)

def mcts(board,player,iterations=3000,seed=42):
    if iterations<1: raise ValueError('Iterations must be positive')
    if terminal(board): return None,utility(board,player)/100,0
    rng=random.Random(seed)
    root=Node(board,player)
    for _ in range(iterations):
        node=root
        while not terminal(node.board) and not node.untried:
            sign=1 if node.turn==player else -1
            node=max(node.children,key=lambda c:sign*c.total/c.visits+math.sqrt(2*math.log(node.visits)/c.visits))
        if node.untried:
            i=rng.choice(node.untried); node.untried.remove(i)
            child=Node(play(node.board,i,node.turn),other(node.turn),node,i)
            node.children.append(child); node=child
        b,p=node.board,node.turn
        while not terminal(b): b,p=play(b,rng.choice(moves(b)),p),other(p)
        reward=utility(b,player)/100
        while node is not None:
            node.visits+=1; node.total+=reward; node=node.parent
    best=max(root.children,key=lambda c:c.visits)
    return best.move,best.total/best.visits,iterations

if __name__=='__main__':
    for board,player in [('XX.OO....','X'),('OO.X...X.','X'),('.........','X')]:
        print('\nBoard:',board,'Turn:',player)
        for fn in [minimax,alpha_beta,heuristic_alpha_beta,mcts]: print(fn.__name__,fn(board,player))
