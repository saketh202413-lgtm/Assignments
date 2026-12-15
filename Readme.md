# Ontology-Driven Personalized Travel Planner
Python 3.10+ classroom prototype based on the included report.

## Run
```bash
python -m pip install -r requirements.txt
python main.py
python main.py --interests heritage nature --budget 1000 --days 2 --accessible --close MuseumA
python -m unittest -v
```
Open `tourism.owl` in Protégé; the ontology is the runtime data source. `attractions.json` is a readable snapshot. The program traverses subclass relationships, maps synonyms, applies triangular fuzzy memberships and min/max Mamdani inference with sampled centroid defuzzification, then greedily schedules visits and tries adjacent swaps. A fixed interest score of 1 for retrieved matches contributes 40% of the ranking; fuzzy cost/distance contributes 60%. Closure replanning prioritizes still-eligible previous visits. Costs include estimated transfers; the 13:00–14:00 lunch break and 10-minute visit buffers are reserved. Unknown essential data are excluded; unknown accessibility is excluded when mandatory.

## Scope
All attractions, prices, hours and distances are synthetic. Distance is a one-dimensional demo coordinate; transfer cost/time are illustrative, not road routes. Budget covers visits and inbound transfers only, not lodging, meals or return trips. CLI rather than Streamlit; no live data, group/crowd scoring, external reasoner validation or full research evaluation. The report is unchanged and describes a broader proposed framework. Tests demonstrate functionality, not real-world accuracy.

References: [OWL 2](https://www.w3.org/TR/owl2-primer/), [RDFLib](https://rdflib.readthedocs.io/), [Protégé](https://protege.stanford.edu/).
