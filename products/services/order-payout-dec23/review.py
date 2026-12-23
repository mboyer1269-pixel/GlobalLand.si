from collections import Counter,defaultdict
from datetime import date
import json
# Fictional single marketplace and currency, amounts in INR paise.
orders=[('001',10000,'open'),('002',20000,'open'),('003',9000,'cancelled'),('004',5000,'open'),('005',4000,'open'),('006',6000,'open'),('007',3500,'open')]
events=[('p1','002',12000),('p2','002',8000),('r1','002',-3000),('p3','003',9000),('p4','004',5000),('p5','005',4000),('p6','006',6000),('p7','099',10000),('p8','007',3000)]
# Supplier settlement schedule: expected net after fees, due date. Receipts keyed by order for this illustration.
schedule={'002':(16000,'2026-12-20'),'004':(4500,'2026-12-21'),'005':(3600,'2026-12-24'),'006':(5600,'2026-12-20')}
receipts={'002':16000,'006':5500}
def review(orders,events,schedule,receipts,cutoff):
 for rows in (orders,events):
  if any(n!=1 for n in Counter(r[0] for r in rows).values()): raise ValueError('duplicate identifier')
 known={x for x,_,_ in orders}
 if set(schedule)-known or set(receipts)-set(schedule): raise ValueError('check settlement mapping')
 paid=defaultdict(int); refunds=defaultdict(int); out=[]
 for event,key,amount in events:
  if key not in known: out.append([key,'unmatched event',event,amount]);continue
  if amount<0: refunds[key]-=amount
  else: paid[key]+=amount
 for key,total,state in orders:
  if state=='cancelled': out.append([key,'cancelled, check retained balance',paid[key]-refunds[key]])
  elif not paid[key]: out.append([key,'no payment in extract'])
  elif paid[key]!=total: out.append([key,'payment variance',paid[key]-total])
  if refunds[key]: out.append([key,'refund',refunds[key]])
  if key in schedule:
   expected,due=schedule[key]
   if key in receipts:
    if receipts[key]!=expected: out.append([key,'payout variance',receipts[key]-expected])
   elif date.fromisoformat(due)<date.fromisoformat(cutoff): out.append([key,'due payout absent',expected])
   else: out.append([key,'pending',due])
  elif paid[key] and state!='cancelled': out.append([key,'schedule unknown'])
 return out
if __name__=='__main__':
 rows=review(orders,events,schedule,receipts,'2026-12-23')
 assert rows==[['099','unmatched event','p7',10000],['001','no payment in extract'],['002','refund',3000],['003','cancelled, check retained balance',9000],['004','due payout absent',4500],['005','pending','2026-12-24'],['006','payout variance',-100],['007','payment variance',-500],['007','schedule unknown']]
 assert review(orders,events[::-1],schedule,receipts,'2026-12-23')==rows
 assert ['005','pending','2026-12-24'] in review(orders,events,schedule,receipts,'2026-12-24')
 assert ['005','due payout absent',3600] in review(orders,events,schedule,receipts,'2026-12-25')
 for o,e in [(orders*2,events),(orders,events*2)]:
  try: review(o,e,schedule,receipts,'2026-12-23')
  except ValueError: continue
  raise AssertionError('duplicate accepted')
 print(json.dumps(rows,indent=2))
