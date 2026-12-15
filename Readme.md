# Ontology-Driven Criminal Investigation Support
Python 3.10+ classroom prototype based on the included report. All records are fictional. No guilt prediction, person ranking or enforcement recommendations.

## Run
```bash
python -m pip install -r requirements.txt
python main.py
python main.py --location LocationY --reliability 0.4 --visibility 0.6
python -m unittest -v
```
Open `investigation.owl` for the schema or `case_graph.owl` for populated records in Protégé. `case.json` contains original fictional records. The program builds RDF relationships and source-linked assertion nodes, retrieves observations using SPARQL, flags missing sources/times and differing reported times, and performs exact enumeration of the binary Bayesian network R,V -> A; H,A -> Y. H means vehicle presence only. The prior and conditional probabilities in main.py are invented teaching values, not calibrated statistics. Sensitivity analysis varies source reliability. No inference is made that records sharing a location describe the same event.

## Scope
CLI rather than Streamlit; no authentication, persistent audit service, full chain-of-custody validation, automated entity resolution or external reasoner testing. Input identifiers are predefined; original records are retained as graph literals, not a tamper-proof store. The generated graph uses an assertion object field for both literals and resources (RDF representation, not a strict OWL DL assertion model). The report is unchanged and describes a broader proposed framework. Tests T1–T5 demonstrate basic functionality only.

References: [OWL 2](https://www.w3.org/TR/owl2-primer/), [SPARQL](https://www.w3.org/TR/sparql11-query/), [RDFLib](https://rdflib.readthedocs.io/), [Protégé](https://protege.stanford.edu/).
