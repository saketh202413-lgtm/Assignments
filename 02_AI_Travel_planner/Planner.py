import argparse
import requests

def fetch_places(city):
    # Resolve a city entity through Wikidata's search API.
    headers={'User-Agent':'EducationalTravelPlanner/1.0 (student assignment)'}
    response=requests.get('https://www.wikidata.org/w/api.php',params={'action':'wbsearchentities','search':city,'language':'en','format':'json','limit':1},headers=headers,timeout=30)
    response.raise_for_status(); matches=response.json()['search']
    if not matches: return []
    qid=matches[0]['id']
    query='''SELECT DISTINCT ?place ?placeLabel ?kind WHERE {
      ?place wdt:P131+ wd:QID; wdt:P31/wdt:P279* ?type.
      VALUES (?type ?kind) {(wd:Q33506 "museum") (wd:Q22698 "park") (wd:Q570116 "tourist attraction")}
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
    } LIMIT 60'''.replace('QID',qid)
    response=requests.get('https://query.wikidata.org/sparql',params={'query':query,'format':'json'},headers=headers,timeout=60)
    response.raise_for_status()
    places={}
    for row in response.json()['results']['bindings']:
        url=row['place']['value']; places[url]={'name':row['placeLabel']['value'],'kind':row['kind']['value'],'source':url}
    return list(places.values())

# Explicit planning assumptions, not prices from Wikidata (INR).
COST={'museum':300,'park':100,'tourist attraction':250}
DAILY_BASE=1800 # lodging, meals, local transport estimate

def plan(places,days,budget,interests):
    if days<1 or budget<0: raise ValueError('Invalid days or budget')
    remaining=budget-days*DAILY_BASE
    if remaining<0: return {'status':'budget too low for assumed base costs','days':[],'estimated_total':None}
    ranked=sorted(places,key=lambda p:(p['kind'] not in interests,COST[p['kind']],p['name']))
    itinerary=[[] for _ in range(days)]
    for p in ranked:
        cost=COST[p['kind']]
        available=[i for i in range(days) if len(itinerary[i])<2]
        if not available: break
        if cost<=remaining:
            i=min(available,key=lambda i:len(itinerary[i])); itinerary[i].append(dict(p,estimated_cost=cost)); remaining-=cost
    return {'status':'ok' if any(itinerary) else 'no affordable attractions found','days':itinerary,'estimated_total':budget-remaining}

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('city'); parser.add_argument('--days',type=int,default=2); parser.add_argument('--budget',type=int,default=5000); parser.add_argument('--interests',nargs='*',default=['museum','park']); a=parser.parse_args()
    import json
    try: print(json.dumps(plan(fetch_places(a.city),a.days,a.budget,a.interests),indent=2))
    except requests.RequestException as e: raise SystemExit('Knowledge base unavailable: '+str(e))
