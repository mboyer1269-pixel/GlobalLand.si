import csv, json, hashlib
from pathlib import Path
from collections import defaultdict
from io import StringIO
base=Path(__file__).parent
source=Path('products/research/reconcile-work-dec26/active.json').read_bytes()
assert hashlib.sha256(source).hexdigest()=='7b8eb61a77c9d75418baee085d0e3e2a8ba6a40a7a4ccca73486ea1da5eaadfd'
p=next(x for x in json.loads(source)['result']['projects'] if x['id']==40876926)
assert 'Amendments' in p['description']
# Fictional full replacement amounts in integer INR, with supplied origin FY.
rows="""source,kind,ref,origin,recorded,revision,amount
books,invoice,001,25-26,2026-03-15,0,1000
return,invoice,001,25-26,2026-03-15,0,1000
books,invoice,001,25-26,2026-04-05,1,1100
books,advance,001,25-26,2026-03-18,0,500
return,advance,001,25-26,2026-03-18,0,500
return,advance,001,25-26,2026-04-07,1,600
books,credit,003,25-26,2026-03-20,0,-70
return,credit,003,25-26,2026-03-20,0,-70
books,credit,003,25-26,2026-05-01,1,-90
return,credit,003,25-26,2026-05-01,1,-90
books,debit,004,25-26,2026-03-27,0,40
return,debit,004,25-26,2026-03-27,0,40
books,debit,004,25-26,2026-06-02,1,45
return,debit,004,25-26,2026-06-02,1,45
books,invoice,001,26-27,2026-04-20,0,900
"""
data=list(csv.DictReader(StringIO(rows)))
def compare(records,cut):
 g=defaultdict(lambda:defaultdict(list))
 for r in records:
  if r['origin']=='25-26' and r['recorded']<=cut:
   g[r['kind'],r['ref']][r['source']].append((int(r['revision']),int(r['amount'])))
 out=[]
 for key,sides in sorted(g.items()):
  pair=[]
  for side in ('books','return'):
   seq=sorted(sides[side])
   if not seq or [v for v,a in seq]!=list(range(len(seq))):raise ValueError('hold missing, duplicate or skipped revision')
   pair.append(seq[-1])
  (b,x),(r,y)=pair
  reason='books revision absent from return' if b>r else 'return revision absent from books' if r>b else 'amount differs at same revision' if x!=y else 'matched'
  out.append([*key,b,r,x,y,x-y,reason])
 return out
early=compare(data,'2026-03-31')
final=compare(data,'2026-12-26')
assert all(row[-2]==0 for row in early)
assert [r[-2] for r in final]==[-100,0,0,100] and sum(r[-2] for r in final)==0
assert final==compare(reversed(data),'2026-12-26')
for bad in (data+[data[2]],data[1:],data+[dict(data[2],revision='3')]):
 try:compare(bad,'2026-12-26')
 except ValueError:continue
 raise AssertionError
(base/'fictional.csv').write_text(rows)
with (base/'review.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['kind','ref','books_rev','return_rev','books_INR','return_INR','books_less_return_INR','observed_reason'])
 w.writerows(final)
print(p['frontend_project_status'],p['budget'],p['currency']['code'],p['bid_stats']['bid_count'],final)
