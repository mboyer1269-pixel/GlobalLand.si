from collections import defaultdict, Counter
import csv,json,hashlib
from pathlib import Path
d=Path(__file__).parent
source=Path('products/research/woo-price-dec27/csv.html').read_bytes()
a=json.JSONDecoder().raw_decode(source.decode().split('"4520769":{"id":"4520769","type":"projects","attributes":',1)[1])[0]
assert a['open']==False and a['budget']==100 and '10-product test' in a['proj_desc']
print({k:a[k] for k in ('open','budget','expiry_dt','proposalCount','isPreFundedJob')},hashlib.sha256(source).hexdigest())
keys=['0007','7','0008','0009','0010','0011','0012','0013','0014','0015']
shop=[dict(supplier='ABC'[i%3],sku=k,watts='40' if i!=3 else '',seo='Protected '+k,handle='lamp-'+k,image=k+'.jpg',description='Demo',collection='Lights',meta='Original') for i,k in enumerate(keys)]
feed=[(r['supplier'],r['sku'],w) for r,w in zip(shop,['60','40','50','30','40','','40','40','25','40'])]
feed.pop(4)
feed.extend([('C','0008','55'),('B','0007','90')])
idx=defaultdict(list)
for s,k,v in feed:idx[s,k].append(v)
rows=[]
for r in shop:
 s,k,old=r['supplier'],r['sku'],r['watts']
 vals=idx[s,k]
 state='missing SKU' if not vals else 'ambiguous SKU' if len(vals)>1 else 'blank supplier value' if not vals[0] else 'unchanged' if vals[0]==old else 'propose'
 new=vals[0] if state=='propose' else old
 preview=dict(r,watts=new)
 assert {f for f in r if r[f]!=preview[f]} <= {'watts'}
 rows.append([s,k,old,' | '.join(vals),new,state])
assert Counter(x[-1] for x in rows)=={'missing SKU':1,'blank supplier value':1,'ambiguous SKU':1,'propose':3,'unchanged':4}
assert rows[0][4]=='60' and rows[1][4]=='40'
with (d/'preview.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['supplier','SKU_text','current_max_W','supplier_max_W','preview_max_W','decision']);w.writerows(sorted(rows))
with (d/'preview.csv').open(newline='') as f:assert list(csv.reader(f))[1:]==sorted(rows)
print((d/'preview.csv').read_text())