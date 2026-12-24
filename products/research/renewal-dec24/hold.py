import json, hashlib
from pathlib import Path
p=Path(__file__).parent
b=(p/'feed.json').read_bytes()
assert hashlib.sha256(b).hexdigest()=='515c338b3169e30332d56af648f5b5b3fc10ae4e72d93fae0d9a2faf2a1cbb94'
rs=json.loads(b)['releases']
rows=[]
for r in rs:
 t=r.get('tender',{})
 for a in r.get('awards',[]):
  if a.get('status')!='active':continue
  ls=[l for l in t.get('lots',[]) if l['id'] in a.get('relatedLots',[])]
  cs=[c for c in r.get('contracts',[]) if c.get('awardID')==a['id'] and c.get('status')=='active']
  if not cs:continue
  flag=bool(ls) and len(ls)==len(set(a.get('relatedLots',[]))) and all(l.get('status')=='cancelled' for l in ls)
  rows.append(dict(notice=r['id'],award=a['id'],contracts=[c['id'] for c in cs],lots=[l['id'] for l in ls],hold=flag,subcontract=a.get('hasSubcontracting')))
assert len(set((x['notice'],x['award']) for x in rows))==len(rows)
held=[x for x in rows if x['hold']]
assert {'121903-2026','121877-2026','121913-2026'}<={x['notice'] for x in held}
print(json.dumps(dict(releases=len(rs),active_pairs_by_award=len(rows),held=len(held),held_notices=len(set(x['notice'] for x in held)),flagged_subcontract=sum(x['subcontract'] is True for x in held),rows=held),indent=2))
