import csv
from pathlib import Path
from collections import Counter
def count(rows):
    states={}
    seen=set()
    selected=[]
    for e,i,s,d in rows:
        if not all(v.strip() for v in (e,i,s,d)): raise ValueError('missing')
        if states.setdefault((e,i),s)!=s: raise ValueError('state')
        if (e,i,d) in seen: raise ValueError('duplicate')
        seen.add((e,i,d))
        if e=='Spring' and s=='NSW': selected.append((i,d))
    return len(set(i for i,d in selected)),len(selected),dict(Counter(d for i,d in selected))
with Path(__file__).with_name('roster.csv').open(newline='',encoding='utf-8') as f:
    reader=csv.reader(f)
    assert next(reader)==['event','entry','state','division']
    rows=list(reader)
result=count(rows)
assert result==(2,3,{'Open':2,'Novice':1})
assert count(rows[::-1])==result
lost=count([r for r in rows if r[3]!='Novice'])
assert lost==(2,2,{'Open':2})
assert count(rows[1:])==(2,2,{'Open':1,'Novice':1})
for extra,reason in [(rows[0],'duplicate'),(['Spring','001','VIC','Youth'],'state'),(['Spring','','NSW','Open'],'missing')]:
    try: count(rows+[extra])
    except ValueError as err: assert str(err)==reason
    else: raise AssertionError(reason)
print(result,'Without Novice',lost,'Order, both losses and three exception controls passed')
