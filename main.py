"""Fictional evidence organization; no person-level predictions."""
import argparse,json,itertools
from pathlib import Path
from rdflib import Graph,Namespace,RDF,Literal
BASE=Path(__file__).parent; N=Namespace('https://example.org/case#')
# Illustrative CPT: P(A=true | R,V); P(Y=true | H,A).
CPT_A={(True,True):.95,(True,False):.75,(False,True):.65,(False,False):.40}
CPT_Y={(True,True):.95,(True,False):.55,(False,True):.05,(False,False):.45}
def posterior(reliability=.8,visibility=.7,prior=.5):
    if not all(0<=x<=1 for x in (reliability,visibility,prior)):raise ValueError('Probabilities must be in [0,1]')
    totals={True:0.,False:0.}
    def prob(v,p):return p if v else 1-p
    for h,r,v,a in itertools.product([True,False],repeat=4):
        totals[h]+=prob(h,prior)*prob(r,reliability)*prob(v,visibility)*prob(a,CPT_A[r,v])*CPT_Y[h,a]
    return totals[True]/sum(totals.values())
def build(records):
    g=Graph().parse(BASE/'investigation.owl');g.add((N.Case01,RDF.type,N.Case));g.add((N.Incident01,RDF.type,N.Incident));g.add((N.Case01,N.contains,N.Incident01))
    for r in records:
        obs=N[r['id']];source=N[r['source']] if r.get('source') else None;record=N['Record_'+r['id']]
        g.add((obs,RDF.type,N.Observation));g.add((record,RDF.type,N[r['kind']]));g.add((record,N.reportsObservation,obs));g.add((record,N.rawContent,Literal(json.dumps(r,sort_keys=True))));g.add((obs,N.associatedWith,N.Incident01));g.add((N[r['location']],RDF.type,N.Location));g.add((N[r['object']],RDF.type,N.Vehicle))
        if source:g.add((source,RDF.type,N.Source));g.add((record,N.derivedFrom,source))
        if r.get('witness'):g.add((N[r['witness']],RDF.type,N.Witness));g.add((record,N.providedBy,N[r['witness']]))
        for i,(pred,obj) in enumerate([(N.observedAt,N[r['location']]),(N.refersTo,N[r['object']])]+([(N.reportedTime,Literal(r['time']))] if r.get('time') else [])):
            g.add((obs,pred,obj));assertion=N[f"Assertion_{r['id']}_{i}"];g.add((assertion,RDF.type,N.Assertion));g.add((assertion,N.assertionSubject,obs));g.add((assertion,N.assertionPredicate,pred));g.add((assertion,N.assertionObject,obj));g.add((assertion,N.verificationStatus,Literal(r['status'])));g.add((assertion,N.recordedBy,Literal('demo-import')));g.add((assertion,N.entryTime,Literal('2026-01-01T00:00:00Z')))
            if source:g.add((assertion,N.derivedFrom,source))
    return g
QUERY='''PREFIX c: <https://example.org/case#>
SELECT ?obs ?record ?source ?time WHERE { ?obs c:observedAt ?location . ?record c:reportsObservation ?obs . OPTIONAL { ?record c:derivedFrom ?source } OPTIONAL { ?obs c:reportedTime ?time } } ORDER BY ?obs'''
def retrieve(g,location):return list(g.query(QUERY,initBindings={'location':N[location]}))
def flags(records):
    out=[]
    for r in records:
        for field in ['source','time']:
            if not r.get(field):out.append(f"{r['id']}: missing {field}")
    for a,b in itertools.combinations(records,2):
        if a['location']==b['location'] and a['object']==b['object'] and a.get('time') and b.get('time') and a['time']!=b['time']:
            out.append(f"{a['id']} / {b['id']}: differing reported times; verify whether observations concern the same event")
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--location',default='LocationX');p.add_argument('--reliability',type=float,default=.8);p.add_argument('--visibility',type=float,default=.7);a=p.parse_args();records=json.loads((BASE/'case.json').read_text());g=build(records);g.serialize(BASE/'case_graph.owl',format='xml');print('FICTIONAL CASE — reported claims, not established facts');print('Triples:',len(g));print('Query:',QUERY)
    for row in retrieve(g,a.location):print(' | '.join(str(x).split('#')[-1] if x is not None else 'UNKNOWN' for x in row))
    print('Review flags:',*flags(records),sep='\n');print('Illustrative CPT A:',CPT_A,'\nIllustrative CPT Y:',CPT_Y);print('P(vehicle present | positive report), illustrative only:',round(posterior(a.reliability,a.visibility),4));print('Sensitivity:',[(r,round(posterior(r,a.visibility),4)) for r in [.2,.5,.8]]);print('No guilt, identity, or enforcement inference. Human review required.')
