from rdflib import Graph, Namespace, RDF, RDFS, Literal
EX=Namespace('https://example.org/travel/')
def build():
    g=Graph(); g.bind('ex',EX)
    for place,kind in [(EX.Charminar,EX.Monument),(EX.SalarJungMuseum,EX.Museum)]:
        g.add((place,RDF.type,kind)); g.add((place,EX.locatedIn,EX.Hyderabad))
    g.add((EX.Hyderabad,RDF.type,EX.City)); g.add((EX.Museum,RDFS.subClassOf,EX.Attraction)); g.add((EX.Monument,RDFS.subClassOf,EX.Attraction))
    g.add((EX.Charminar,RDFS.label,Literal('Charminar'))); g.add((EX.SalarJungMuseum,RDFS.label,Literal('Salar Jung Museum')))
    return g

def infer(g):
    for child,_,parent in list(g.triples((None,RDFS.subClassOf,None))):
        for entity in list(g.subjects(RDF.type,child)): g.add((entity,RDF.type,parent))
    return g
if __name__=='__main__':
    g=infer(build()); g.serialize('travel.ttl',format='turtle')
    for p in sorted(g.subjects(EX.locatedIn,EX.Hyderabad)): print(g.value(p,RDFS.label))
    print('Inferred attractions:',len(set(g.subjects(RDF.type,EX.Attraction))))
