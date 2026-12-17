"""Fictional export acceptance checks. Run with python3 acceptance.py."""
from collections import Counter
import json
def compare(source, target):
    keys = [row[0] for row in source]
    if len(set(keys)) != len(keys) or not all(keys):
        return {'hold':'source key ambiguous'}
    counts = Counter(row[0] for row in target)
    expected = dict((r[0],r[1:]) for r in source)
    return dict(missing=sorted(set(keys)-counts.keys()), extra=sorted(counts.keys()-set(keys)), repeated=sorted(k for k,n in counts.items() if n>1), changed={r[0]:[f for f,a,b in zip(('date','cents','product'),expected[r[0]],r[1:],strict=True) if a!=b] for r in target if r[0] in expected and counts[r[0]]==1 and expected[r[0]]!=r[1:]})
a=('001','2026-12-01',1900,'P1')
b=('002','2026-12-01',1900,'P2')
c=('003','2026-12-01',1900,'P1')
source=[a,b,c]
tests={'reordered':[c,b,a],'lost_and_replayed':[a,a,c],'products_swapped':[(a[0],*b[1:]),(b[0],*a[1:]),c],'second_purchase_lost':[a,b],'extra':[a,b,c,('004',*a[1:])]}
result={k:compare(source,t) for k,t in tests.items()}
assert not any(result['reordered'].values())
assert result['lost_and_replayed']==dict(missing=['002'],extra=[],repeated=['001'],changed={})
assert result['products_swapped']['changed']=={'001':['product'],'002':['product']}
assert result['second_purchase_lost']['missing']==['003']
assert result['extra']['extra']==['004']
assert compare([a,a],source)=={'hold':'source key ambiguous'}
assert sum(r[2] for r in tests['lost_and_replayed'])==sum(r[2] for r in source)
print(json.dumps(result,indent=2))
