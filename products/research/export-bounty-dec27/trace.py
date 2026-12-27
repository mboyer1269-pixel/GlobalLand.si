from pathlib import Path
import json,re
p=Path(__file__).resolve().parent
def get(f,n):
 d=json.loads((p/(f+'.json')).read_text())
 return next(i for i in d['items'] if i['number']==n) if 'items' in d else d
def classify(body):
 return 'review existing claim' if re.search(r'^\s*claiming\b',body,re.I) else 'unverified'
assert classify('Please implement a CSV importer')=='unverified'
rows=[]
for a,b,c,d,f in [(4602,157,3050,3052,'bench'),(4597,162,3065,3066,'gallery')]:
 mirror,broker,claim,pr=get('usd-open',a),get(str(b),b),get(f,c),get(f,d)
 assert broker['html_url'] in mirror['body'] and claim['html_url'] in broker['body']
 assert all(i['state']=='open' for i in (mirror,broker,claim,pr))
 assert 'pull_request' in pr and claim['title'].split('] ')[-1] in pr['title']
 assert classify(claim['body'])=='review existing claim'
 rows.append(dict(listing=mirror['html_url'],intermediary=broker['html_url'],target=claim['html_url'],opening=claim['body'].splitlines()[0],related_submission=pr['html_url'],decision=classify(claim['body'])))
(p/'holds.json').write_text(json.dumps(rows,indent=2)+'\n')
print((p/'holds.json').read_text())