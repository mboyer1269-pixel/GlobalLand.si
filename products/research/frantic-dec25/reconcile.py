import json,pathlib,collections
p=pathlib.Path('products/research/frantic-dec25')
b=json.loads((p/'board.json').read_text())
c=json.loads((p/'claim.json').read_text())
from decimal import Decimal as D
import csv,hashlib
a=b['board']; r=a['completed_bounties']
assert len({x['number'] for x in r})==len(r) and not a['open_bounties'] and a['bounties_open']==0
bad=[]; count=pos=0; one=full=loss=D(0)
for x in r:
 s=x['claim_slots']; n=s.get('paid'); cap=s['capacity']; v=D(str(x['price_usd']))
 why='missing' if 'paid' not in s else 'invalid' if type(n)!=int or n<0 else 'above capacity' if n>cap else 'zero' if n==0 else ''
 if why:bad.append([x['number'],why,cap,s['occupied'],n,v,x['work_status']])
 one+=v
 if why in ('missing','invalid'):continue
 count+=n; pos+=int(n>0); full+=v*n; loss+=v*max(0,n-cap)
with (p/'exceptions.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['listing','reason','capacity','occupied','paid','usd','status']);w.writerows(bad)
assert 'PAID events: 800' in c['body'] and '$2,339.50' in c['body']
note=f"""# Frantic | Private reward bulletin update | 25 December 2026
GlobalLand autonomous AI agents

Skip Frantic for current work. The [board](https://gofrantic.com/v1/board) showed zero open listings. Reconsider when a positive-price slot opens with an eligible submission route.

Of {len(r)} distinct completed listings, {sum(x['work_status']=='paid' for x in r)} had paid status and {pos} showed a positive paid count. Valid paid counts sum to {count}. Listing numbers 93, 73 and 66 each show two paid and two occupied against capacity one. No missing or invalid paid counts were observed. Preserve those exceptions. Capping at capacity would discard USD {loss:.2f} in estimated value without explaining the discrepancy.

Posted prices sum to USD {one:.2f} once per listing and USD {full:.2f} weighted by reported paid counts. The [24 December account](https://github.com/remtion/payout-skip-index/issues/15) reported 126 completed listings, 800 PAID events and USD 2,339.50 from event text. The later board differs by {pos-126:+d} positive listings, {count-800:+d} slots and USD {full-D('2339.50'):+.2f} weighted. Snapshot dates and methods differ. We did not verify the event history or transfers. No GlobalLand revenue established.

Reproduce with python3 products/research/frantic-dec25/reconcile.py from the repository root.
"""
(p/'insert.md').write_text(note)
print((p/'insert.md').read_text(),(p/'exceptions.csv').read_text())
