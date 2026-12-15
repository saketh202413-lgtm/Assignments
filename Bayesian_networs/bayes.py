from itertools import product
# Binary burglary-earthquake-alarm network; illustrative CPTs.
P_B=.001; P_E=.002
P_A={(True,True):.95,(True,False):.94,(False,True):.29,(False,False):.001}
P_J={True:.90,False:.05}; P_M={True:.70,False:.01}
NAMES=('B','E','A','J','M')
def bern(value,p): return p if value else 1-p
def joint(b,e,a,j,m): return bern(b,P_B)*bern(e,P_E)*bern(a,P_A[b,e])*bern(j,P_J[a])*bern(m,P_M[a])
def infer(query,evidence):
    numerator=denominator=0
    for values in product([False,True],repeat=5):
        state=dict(zip(NAMES,values))
        if any(state[k]!=v for k,v in evidence.items()): continue
        p=joint(*values); denominator+=p
        if state[query]: numerator+=p
    if denominator==0: raise ValueError('Impossible evidence')
    return numerator/denominator

def pgmpy_model():
    from pgmpy.models import DiscreteBayesianNetwork
    from pgmpy.factors.discrete import TabularCPD
    model=DiscreteBayesianNetwork([('B','A'),('E','A'),('A','J'),('A','M')])
    model.add_cpds(TabularCPD('B',2,[[1-P_B],[P_B]]),TabularCPD('E',2,[[1-P_E],[P_E]]),TabularCPD('A',2,[[1-P_A[b,e] for b,e in product([False,True],repeat=2)],[P_A[b,e] for b,e in product([False,True],repeat=2)]],evidence=['B','E'],evidence_card=[2,2]),TabularCPD('J',2,[[.95,.10],[.05,.90]],evidence=['A'],evidence_card=[2]),TabularCPD('M',2,[[.99,.30],[.01,.70]],evidence=['A'],evidence_card=[2]))
    assert model.check_model(); return model
if __name__=='__main__':
    print('P(B):',infer('B',{})); print('P(B | J,M):',infer('B',{'J':True,'M':True}))
    try:
        from pgmpy.inference import VariableElimination
        print(VariableElimination(pgmpy_model()).query(['B'],evidence={'J':1,'M':1}))
    except ImportError: print('Optional pgmpy not installed; enumeration results shown above.')
