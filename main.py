"""Synthetic single-destination travel planning prototype."""
import argparse
from pathlib import Path
from rdflib import Graph, Namespace, RDF, RDFS
BASE=Path(__file__).parent
N=Namespace('https://example.org/travel#')
ALIASES={'heritage':'CulturalAttraction','history':'CulturalAttraction','old architecture':'CulturalAttraction','nature':'Park','food':'Restaurant','museum':'Museum'}
def triangle(x,a,b,c):
    if x==b:return 1.0
    if x<=a or x>=c:return 0.0
    return (x-a)/(b-a) if x<b else (c-x)/(c-b)
def fuzzy(cost,distance,budget,pace):
    # Normalized low/medium/high memberships, shoulder sets at endpoints.
    def sets(x):
        x=max(0,min(1,x));return [triangle(x,0,0,.5),triangle(x,0,.5,1),triangle(x,.5,1,1)]
    cm=sets(cost/max(1,budget/3));dm=sets(distance/10)
    rules=[]
    for i,a in enumerate(cm):
        for j,b in enumerate(dm):
            strength=min(a,b)
            center=max(.2,.9-.25*i-(.18 if pace=='relaxed' else .08)*j)
            if strength:rules.append((f'C{i}-D{j}',strength,center))
    xs=[i/100 for i in range(101)]
    ys=[max(min(s,triangle(x,k-.25,k,k+.25)) for _,s,k in rules) for x in xs]
    centroid=sum(x*y for x,y in zip(xs,ys))/sum(ys)
    return .4+.6*centroid,rules

def candidates(interests):
    g=Graph().parse(BASE/'tourism.owl'); result=[]
    for term in interests:
        target=N[ALIASES.get(term,term)]
        for obj,cls in g.subject_objects(RDF.type):
            if cls==target or target in g.transitive_objects(cls,RDFS.subClassOf):
                if not (obj,N.locatedIn,N.DemoCity) in g:continue
                row={'id':str(obj).split('#')[-1],'match':f'{term} -> {str(cls).split("#")[-1]} -> {str(target).split("#")[-1]}'}
                for key in ['estimatedCost','visitDuration','openingTime','closingTime','distance','accessibilityStatus']:
                    v=g.value(obj,N[key]);row[key]=v.toPython() if v is not None else None
                if not any(r['id']==row['id'] for r in result):result.append(row)
    return result

def schedule(order,budget):
    now=540;spent=0;prev=0;visits=[];travel=0
    for r in order:
        transfer=10+int(abs(r['distance']-prev)*6);arrival=max(now+transfer,r['openingTime']);end=arrival+r['visitDuration']
        if arrival<840 and end>780:arrival=max(arrival,840);end=arrival+r['visitDuration']
        cost=r['estimatedCost']+transfer*2
        if spent+cost>budget:return None,'budget'
        if end>min(1080,r['closingTime']):return None,'time/opening hours'
        visits.append((r,arrival,end,cost));spent+=cost;travel+=transfer;now=end+10;prev=r['distance']
    return (visits,spent,travel),None

def plan(interests,budget=1500,days=1,accessible=False,pace='relaxed',closed=(),retain=()):
    if budget<0 or days<1:raise ValueError('Invalid budget or days')
    ranked=[];excluded={}
    for r in candidates(interests):
        if r['id'] in closed:excluded[r['id']]='closed';continue
        if any(r[k] is None for k in ['estimatedCost','visitDuration','openingTime','closingTime','distance']):excluded[r['id']]='missing essential information';continue
        if accessible and r['accessibilityStatus']!='supported':excluded[r['id']]='accessibility not confirmed';continue
        r['score'],r['rules']=fuzzy(r['estimatedCost'],r['distance'],budget,pace);ranked.append(r)
    ranked.sort(key=lambda r:(r['id'] in retain,r['score']),reverse=True)
    output=[];remaining=budget
    for day in range(1,days+1):
        order=[]
        for r in ranked[:]:
            trial,reason=schedule(order+[r],remaining)
            if trial:order.append(r);ranked.remove(r);excluded.pop(r['id'],None)
            else:excluded[r['id']]=reason
        best,_=schedule(order,remaining)
        for i in range(len(order)-1):
            alt=order[:];alt[i],alt[i+1]=alt[i+1],alt[i];trial,_=schedule(alt,remaining)
            if trial and trial[2]<best[2]:order,best=alt,trial
        visits,spent,_=best;remaining-=spent;output.append((day,visits))
    return output,budget-remaining,excluded

def show(result):
    days,total,excluded=result
    print('DEMO CITY: synthetic estimates, not live travel advice')
    for day,visits in days:
        print(f'Day {day}')
        for r,a,b,c in visits:
            print(f"  {a//60:02}:{a%60:02}-{b//60:02}:{b%60:02} {r['id']} INR {c} score={r['score']:.3f}; {r['match']}; access={r['accessibilityStatus']}; rules={r['rules']}")
    print('Total INR',total,'\nExcluded:',excluded)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--interests',nargs='+',default=['heritage','nature']);p.add_argument('--budget',type=int,default=1500);p.add_argument('--days',type=int,default=1);p.add_argument('--accessible',action='store_true');p.add_argument('--pace',choices=['relaxed','fast'],default='relaxed');p.add_argument('--close',nargs='*',default=[]);a=p.parse_args();initial=plan(a.interests,a.budget,a.days,a.accessible,a.pace);show(initial)
    if a.close:
        print('\nREPLAN: closures',a.close);show(plan(a.interests,a.budget,a.days,a.accessible,a.pace,a.close,[r['id'] for _,vs in initial[0] for r,*_ in vs]))
