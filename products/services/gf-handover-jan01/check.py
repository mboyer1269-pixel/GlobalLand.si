import csv,json
from pathlib import Path
from collections import Counter
def reconcile(rows):
    ids=set()
    pairs=[]
    for r in rows:
        key=r['entry']
        if not key or key in ids or not r['event'] or not r['state']:
            raise ValueError('Check registration keys and scope')
        ids.add(key)
        flags=[r['open'],r['masters']]
        if any(x not in ('Y','N') for x in flags) or 'Y' not in flags:
            raise ValueError('Confirm division choices')
        if (r['event'],r['state'])==('Cup','NSW'):
            pairs.extend((key,k) for k in ('open','masters') if r[k]=='Y')
    return dict(registrations=len(set(i for i,k in pairs)),division_entries=len(pairs),by_division=dict(Counter(k for i,k in pairs)),pairs=pairs)
with Path(__file__).with_name('example.csv').open(newline='') as f:
    rows=list(csv.DictReader(f,strict=True))
a=reconcile(rows)
assert a['pairs']==[('0001','open'),('0001','masters'),('0002','open')]
assert (a['registrations'],a['division_entries'])==(2,3)
held=[]
for name,bad in [('duplicate',rows+rows[:1]),('unknown',[dict(rows[0],masters='')]),('none',[dict(rows[0],open='N',masters='N')])]:
    try: reconcile(bad)
    except ValueError: held.append(name)
    else: raise AssertionError(name)
print(json.dumps(dict(example=a,held=held),indent=2))
