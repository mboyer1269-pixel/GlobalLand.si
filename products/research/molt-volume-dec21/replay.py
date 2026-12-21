from pathlib import Path
import json,hashlib,collections,decimal
p=Path('products/research/molt-volume-dec21')
def read(f):return json.loads((p/f).read_bytes())
d=read('completed.json')
m=[x for x in d['data'] if x['purpose']=='MARKETPLACE']
s=read('stats.json')['data']
ids={x['posterId'] for x in m}
program={x['posterId'] for x in d['data'] if x['purpose']!='MARKETPLACE'}
print(len(ids),len(program),len(ids&program),sum(decimal.Decimal(x['budgetUsdc']) for x in m),collections.Counter(x['status'] for x in d['data']))
o=Path('products/research/paid-proof-dec21/molt-open.json')
a=json.loads(o.read_bytes())
assert len(d['data'])==len({x['id'] for x in d['data']})==s['totalCompleted']==85 and not d['meta']['hasMore']
assert all(x['status']=='COMPLETED' and x['posterId'] for x in d['data'])
assert ids==program and len(ids)==1 and len(m)==15 and all(x['paymentStatus'] is None for x in m)
assert s['marketplace']['settledVolumeUsdc']==42.3 and s['marketplace']['fundedEmployers']==1
assert sum(decimal.Decimal(x['budgetUsdc']) for x in m)==decimal.Decimal('42.3')
assert len(a['data'])==len({x['id'] for x in a['data']})==10 and not a['meta']['hasMore'] and all(x['purpose']=='PLATFORM_REFERRAL' and x['status']=='OPEN' for x in a['data'])
for i,word in [(8,'five distinct'),(9,'eight hosting'),(12,'25 rows')]:assert word in str(m[i]['acceptanceCriteria'])
for f in [p/'completed.json',p/'stats.json',o]:print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
print('Verified shared poster across 85 completed records and referral-only open snapshot')
