from pathlib import Path
import hashlib,json,csv
p=Path('products/research/payout-index-dec25/live-briefs.json')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='6cdaf67737492df8f3047ebda0cdb98f31bb05bbc710c0803d5fa6ae9e4a0aa7'
x=json.loads(p.read_bytes())
oo=x['opportunities']
assert len(oo)==8 and all(o.get('goals','').startswith('PROVEN TRAFFIC ONLY') for o in oo[:3])
assert all(o['upfront_cash_cents']==0 for o in oo[3:])
rows=[]
for o in oo[4:]:
 assert o['stakeholder_pool_pct']==85 and 'from $15' in o['brand_notes']
 for k in ['unlock_price_cents','retainer_monthly_cents']:
  for share in [1,5,10,25]:
   r=o[k]*85*share
   n=(15000000+r-1)//r
   assert (n-1)*r<15000000<=n*r
   rows.append([o['slug'],k,o[k],share,n])
assert len(rows)==32
with Path(__file__).with_name('events.csv').open('w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['asset','event','listed_US_cents','assumed_share_of_pool_pct','events_to_15_USD_equivalent'])
 w.writerows(rows)
print([r for r in rows if r[3]==5])
