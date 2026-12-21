import json
from pathlib import Path
def report(rows,terms):
    groups={}
    assert len({r[0] for r in rows})==len(rows)
    for key,q,pence,leads in rows:
        assert type(pence)==type(leads)==int and min(pence,leads)>=0
        words=' '+ ' '.join(q.casefold().split())+' '
        matches=tuple(t for t in terms if ' '+t+' ' in words)
        if matches: groups.setdefault(matches,[]).append((key,pence,leads))
    def total(records):
        return dict(ids=sorted(x[0] for x in records),pence=sum(x[1] for x in records),reported_conversions=sum(x[2] for x in records))
    return {'exclusive_groups':{' + '.join(k):total(v) for k,v in groups.items()},'unique':total([r for v in groups.values() for r in v])}
rows=[('A','loft conversion plans',1800,1),('B','free loft conversion plans',900,0),('C','free loft survey quote',1200,1),('D','extension planner',4100,0)]
terms=['free','plans']
r=report(rows,terms)
assert r['unique']==dict(ids=['A','B','C'],pence=3900,reported_conversions=2)
assert r['exclusive_groups']['free + plans']['ids']==['B']
assert report(rows[::-1],terms)==r
assert sum(report(rows,[t])['unique']['pence'] for t in terms)==4800
try: report(rows+rows[:1],terms)
except AssertionError: pass
else: raise RuntimeError('duplicate accepted')
print(json.dumps(r,indent=2))
