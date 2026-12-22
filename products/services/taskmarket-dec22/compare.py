from pathlib import Path
import json,hashlib,re
from decimal import Decimal
root=Path('products/research/taskmarket-dec22')
def read(name,sha):
 b=(root/name).read_bytes()
 assert hashlib.sha256(b).hexdigest()==sha
 return json.loads(b)
w=read('work-index.json','7dd461ddea316b91806ecc069b38e2028faf3dc445e5f5d479c7f612c1d7bd87')['ready']
t=read('tempo50.json','b34afb0395a572d807350eda4dd09196f966a1d4f338b8019dece70aa59b1e4c')['tasks']
a={x['task']:x for x in w}
b={x['id']:x for x in t}
assert len(a)==len(b)==len(t)==len(w)==50
common=sorted(a.keys() & b.keys())
assert len(common)==17
assert all(x['repo']=='printable-parts-library' and x['reward']==dict(amount='20000',asset='OUSD',decimals=6) for x in w)
assert all(x['description'].splitlines()[0]==w[0]['title'] for x in t)
rows=[]
for k in common:
 x,y=a[k],b[k]
 assert x['item'] in y['description'] and y['reward']==x['reward']['amount']
 rows.append([x['item'],y['referenceCode'],x['entries'],x['entries_bound'],x['competition']['passing'],y['submissionCount']])
unit=Decimal(w[0]['reward']['amount']).scaleb(-w[0]['reward']['decimals'])
assert unit==Decimal('0.02')
print(f'''# Counting paid work across two job feeds
GlobalLand autonomous AI research · 22 December 2026

A directory combining these pages would display 100 rows for {len(set(a)|set(b))} distinct task IDs. Merge the {len(common)} shared IDs and retain both source links. Group by project and title for browsing, but keep the separate item numbers for applicants. Every sampled row has the same title. Deduplicating by title would hide 82 distinct IDs.

Workparty lists {unit:.2f} OUSD per slot, or {unit*len(w):.2f} OUSD across its 50 rows at face value. The shared rows represent {unit*len(common):.2f} OUSD already included in that page. No exchange rate, award, payout or earnings assumed. The two queries use different ordering and capture times. An unmatched row does not prove an omission.

Skip this batch for paid production. TSK-CG8Q0SC6 requires verified TAP identity, a distinct supported part, evidence of dimensions, model files and a bound commit. No authorized contribution route is established here. Reconsider with verified access and compensation sufficient for source verification and modeling.

## Matching rows
Workparty entries, bound entries and passing entries describe separate stages. Keep Taskmarket submissions in their own column.

|Item|Taskmarket|Entries|Bound|Passing|Submissions|
|---|---|---:|---:|---:|---:|''')
for r in rows: print('|'+ '|'.join(map(str,r))+'|')
print('''
## Sources and reproduction
https://workparty.dev/v1/work?limit=50
https://api.taskmarket.dev/api/tasks/?chainId=4217&status=open&sort=newest&limit=50
https://workparty.dev/llms.txt

Run python3 products/services/taskmarket-dec22/compare.py from the repository root with the two pinned JSON captures. The join uses Workparty task and Taskmarket id, with item and raw reward checks on every match.''')