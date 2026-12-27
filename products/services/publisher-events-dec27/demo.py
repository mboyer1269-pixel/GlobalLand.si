from decimal import Decimal as D, ROUND_HALF_UP
from collections import defaultdict
import json
rates={'click':D('0.125'),'application':D('1.505')}
def cents(n,b):
 return int((n*rates[b]*100).quantize(D('1'),rounding=ROUND_HALF_UP))
days=['2026-12-30','2026-12-31','2027-01-01']
events=list(zip(days,['click','click','application'],[3,5,2]))
clean=[(d,b,n,cents(n,b)) for d,b,n in events]
def check(rows):
 groups=defaultdict(list)
 for r in rows: groups[r[0]].append(r)
 issues=[]
 for d,b,n in events:
  g=groups[d]
  if len(g)!=1:
   issues.append([d,'duplicate' if g else 'missing'])
   continue
  _,basis,count,amount=g[0]
  if basis!=b:
   issues.append([d,'wrong basis',b,basis])
   continue
  if count!=n: issues.append([d,'count difference',count-n])
  if amount!=cents(count,b): issues.append([d,'rate or rounding difference in cents',amount-cents(count,b)])
 for d in groups.keys()-set(days): issues.append([d,'unexpected'])
 return dict(statement=rows,raw_statement_cents=sum(r[3] for r in rows),issues=issues)
cases={'clean':clean,'offset':[(days[0],'click',1,13),(days[1],'click',7,88),clean[2]],'missing':clean[1:],'duplicate':clean+[clean[1]],'basis':clean[:2]+[(days[2],'click',2,25)],'rounding':[(days[0],'click',3,37)]+clean[1:]}
results={k:check(v) for k,v in cases.items()}
assert [len(r['issues']) for r in results.values()]==[0,2,1,1,1,1]
assert results['clean']['raw_statement_cents']==results['offset']['raw_statement_cents']==402
assert [r[2] for r in results['offset']['issues']]==[-2,2]
assert cents(8,'click')==100 and sum(r[3] for r in clean[:2])==101
print(json.dumps(dict(fictional_daily_events=events,expected_cents=402,cases=results),indent=2))
