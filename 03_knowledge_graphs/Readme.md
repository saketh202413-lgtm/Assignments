# Knowledge graphs
A knowledge graph represents entities as nodes and semantic relationships as edges. RDF represents facts as subject–predicate–object triples, using URIs to identify resources. RDFS describes classes and subclass relationships; OWL supports richer ontology axioms. SPARQL queries RDF graphs. Knowledge graphs support semantic search, recommendations, integration and inference.

## Tools explored (documentation-based comparison)
| Tool | Purpose | Link |
|---|---|---|
| RDFLib | Python RDF construction, serialization and queries | https://rdflib.readthedocs.io/ |
| Protégé | GUI ontology editor for OWL | https://protege.stanford.edu/ |
| Neo4j | Property graph database with Cypher queries | https://neo4j.com/docs/ |
| Apache Jena | Java RDF framework and SPARQL services | https://jena.apache.org/ |

## Implementation
RDFLib builds a small travel graph with Hyderabad, Charminar and Salar Jung Museum. The explicit subclass rule infers that museums and monuments are attractions. This is a one-pass demonstration, not a full RDFS reasoner. The graph facts are manually modeled, not retrieved from a live source. Run `pip install rdflib`, `python graph.py`, and `python -m unittest -v`. Output includes Turtle serialization and inferred attraction count.

Example SPARQL query for a compatible RDF store:
```sparql
PREFIX ex: <https://example.org/travel/>
SELECT ?place WHERE { ?place ex:locatedIn ex:Hyderabad . }
```
Standards: https://www.w3.org/RDF/ and https://www.w3.org/TR/sparql11-query/
