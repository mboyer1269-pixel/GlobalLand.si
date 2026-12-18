from pathlib import Path
import json,hashlib
p=Path(__file__).parent
feed=(p/'feed.json').read_bytes()
ledger=json.loads((p/'ledger.json').read_text())
assert hashlib.sha256(feed).hexdigest()==ledger['sha256']=='335052083166e9abdb40cd52acb08deeed33f5dfa26221559458f2d9f5126ffe'
def key(row):return row['notice'],row['contract']
contracts=[((r['id'],c['id']),c) for r in json.loads(feed)['releases'] for c in r.get('contracts',[])]
index=dict(contracts)
rows=ledger['rows']
assert len(index)==len(contracts)==len(rows)==len(set(map(key,rows)))==33 and set(index)==set(map(key,rows))
def flag(c):return 'date supplied' if str(c.get('dateSigned') or '').strip() else 'seek signature evidence'
assert [flag(c) for c in [{},{'dateSigned':None},{'dateSigned':' '},{'dateSigned':'2026-10-01'}]]==['seek signature evidence']*3+['date supplied']
for row in rows:
 c=index[key(row)]
 assert row['dateSigned']==c.get('dateSigned') and row['award']==c.get('awardID')
 row['signature_check']=flag(c)
outside=[r for r in rows if r['action']=='outside all-cancelled rule']
missing=[r for r in rows if r['signature_check']=='seek signature evidence']
assert len(outside)==3 and len(missing)==1 and missing[0] in outside and missing[0]['notice']=='120241-2026'
assert sum(r['action']=='retain with warning' for r in rows)==30
result=dict(source=ledger['source'],sha256=ledger['sha256'],instruction='Check signature evidence independently of lot status. Hold 120241-2026 from signed-only reporting until confirmed. A missing date does not establish an unsigned contract. Date presence alone does not validate execution.',rows=rows)
(p/'signature-review.json').write_text(json.dumps(result,indent=2))
print(result['instruction'],len(rows),outside)
