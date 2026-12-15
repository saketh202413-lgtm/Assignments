# Bayesian networks
A Bayesian network is a directed acyclic graph whose nodes are random variables and edges encode direct probabilistic dependencies. Each node has a conditional probability distribution. The joint distribution factors into the product of local conditional probabilities.

## Example: burglary alarm
B (burglary) and E (earthquake) influence A (alarm), which influences J (John calls) and M (Mary calls).

P(B,E,A,J,M) = P(B) P(E) P(A|B,E) P(J|A) P(M|A).

P(B)=0.001, P(E)=0.002. P(A=true|B,E) for TT, TF, FT, FF is 0.95, 0.94, 0.29, 0.001. P(J=true|A=true/false)=0.90/0.05; P(M=true|A=true/false)=0.70/0.01. These are illustrative textbook-style probabilities, not measured crime statistics.

The implementation enumerates all 32 assignments and normalizes the probability of the query given evidence. It also defines the same network using pgmpy and uses variable elimination if installed. The posterior P(B|J=true,M=true) is approximately 0.28417.

Tools: pgmpy (Python modeling and inference, https://pgmpy.org/); GeNIe (GUI modeling, https://www.bayesfusion.com/genie/); Netica (GUI probabilistic modeling, https://www.norsys.com/). The latter two are documentation-based comparisons, not installed demonstrations.

Run `python bayes.py`, `python -m unittest -v`. Install `pgmpy>=1.0` to enable the optional library implementation and cross-check. Exact enumeration was tested; pgmpy execution is not verified in the supplied environment.
