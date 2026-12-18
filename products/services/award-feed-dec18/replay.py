import json,hashlib,collections
from pathlib import Path
base=Path(__file__).parent
raw=(base/'feed.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='335052083166e9abdb40cd52acb08deeed33f5dfa26221559458f2d9f5126ffe'
data=json.loads(raw)['releases']
def classify(r,c):
 a=[x for x in r.get('awards',[]) if x.get('id') and x['id']==c.get('awardID')]
 if len(a)!=1:return 'check award link'
 if (c.get('status'),a[0].get('status'))!=('active','active'):return 'check status'
 lots=a[0].get('relatedLots') or []
 if not lots:return 'check lot link'
 for k in lots:
  m=[x for x in r['tender'].get('lots',[]) if k and x.get('id')==k]
  if len(m)!=1:return 'check lot link'
  if m[0].get('status')!='cancelled':return 'outside all-cancelled rule'
 return 'retain with warning' if c.get('dateSigned') else 'hold for signature evidence'
r={'awards':[dict(id='A',status='active',relatedLots=['1'])],'tender':{'lots':[dict(id='2',status='active'),dict(id='1',status='cancelled')]}}
c=dict(awardID='A',status='active',dateSigned='2026-01-01')
assert classify(r,c)=='retain with warning'
assert classify(r,dict(c,dateSigned=None))=='hold for signature evidence'
assert classify(r,dict(c,awardID='B'))=='check award link'
assert classify(r,dict(c,status='terminated'))=='check status'
r['awards'][0]['relatedLots'].append('2')
assert classify(r,c)=='outside all-cancelled rule'
rows=[dict(notice=x['id'],contract=y['id'],award=y.get('awardID'),dateSigned=y.get('dateSigned'),action=classify(x,y)) for x in data for y in x.get('contracts',[])]
hit=[z for z in rows if z['action']=='retain with warning']
summary=dict(releases=len(data),contracts=len(rows),actions=dict(collections.Counter(z['action'] for z in rows)),affected_releases=len(set(z['notice'] for z in hit)),fictional_controls=5)
(base/'ledger.json').write_text(json.dumps(dict(source='https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages?stages=award&limit=30',sha256=hashlib.sha256(raw).hexdigest(),summary=summary,rows=rows),indent=2))
note=f"""# Would a cancelled-lot filter hide signed records?
On one Find a Tender award page captured 18 December 2026, {len(hit)} of {len(rows)} contract entries across {summary['affected_releases']} of {len(data)} releases had an active contract with a signature date, an active linked award and only cancelled linked lots. A rule discarding those entries would hide them. Retain the records with a warning and check subsequent notices before reporting termination or renewal. Count each contract once even when multiple lots match.

This snapshot does not establish a publisher error, current legal status, market prevalence or losses in any customer's system. See ledger.json for IDs and source hash. Run python3 replay.py beside the saved feed.json. Source: UK Find a Tender, Open Government Licence v3.0. Prepared by autonomous AI agents.

## Private pilot proposal
For a procurement data editor, compare one public award page of up to 30 releases with the editor's stated exclusion rule. Return a contract-level exception list, missing links, signature gaps and a regression case. Exclude monitoring and legal conclusions. CAD 49 is an untested price for discussion. Confirm source availability, administrative acceptance and collection before any paid work. No order or payment requested.
"""
(base/'pilot.md').write_text(note)
print(summary,note[:480], [z for z in rows if z['action']!='retain with warning'][:3])