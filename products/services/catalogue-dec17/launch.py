import csv,json,hashlib,sys
from pathlib import Path
from collections import Counter
p=Path(sys.argv[1])
with p.open(encoding='utf-8-sig',newline='') as f:
 reader=csv.DictReader(f,strict=True)
 assert len(set(reader.fieldnames))==len(reader.fieldnames)
 rows=list(reader)
assert all(None not in r and None not in r.values() for r in rows)
H,S,P='URL handle','Status','Published on online store'
image={H,'Product image URL','Image position','Image alt text',S,P}
def check(data):
 out={}
 ids=Counter(r['SKU'] for r in data if r['SKU'].strip())
 for i,r in enumerate(data,2):
  h=r[H]
  d=out.setdefault(h,dict(skus=[],images=[],hold=[],settings=[]))
  if not h.strip() or h!=h.strip(): d['hold'].append(f'{i} handle?')
  if r['SKU'].strip():
   d['skus'].append(r['SKU'])
   if ids[r['SKU']]!=1: d['hold'].append(f'{i} duplicate SKU')
  elif r['Product image URL'].strip() and not any(v for k,v in r.items() if k not in image):
   d['images'].append(i)
  else: d['hold'].append(f'{i} ambiguous row')
  pair=[r.get(S),r.get(P)]
  if pair not in d['settings']: d['settings'].append(pair)
 for d in out.values():
  if not d['skus']: d['hold'].append('no variants')
  if len(d['settings'])>1: d['hold'].append('mixed settings')
  if d['settings']!=[['draft','false']]: d['hold'].append('draft/false unconfirmed')
  d['decision']='HOLD' if d['hold'] else 'TEST STORE ONLY'
 return out
shoe,belt='oxford-leather-shoe-sh-100','leather-belt-bl-7'
base=check(rows)
assert len(rows)==12 and set(base)=={shoe,belt}
assert set(base[shoe]['skus'])=={f'SH100-{c}-{n}' for c in ['BLA','BRO'] for n in [40,41,42]}
assert set(base[belt]['skus'])=={'BL7-TAN-90','BL7-TAN-100'}
assert base[shoe]['images']==[8,9,10,11] and not base[belt]['images']
assert all(d['settings']==[[None,None]] and d['decision']=='HOLD' for d in base.values())
safe=[{**r,S:'draft',P:'false'} for r in rows]
def change(i,k,v):
 a=[r.copy() for r in safe]
 a[i][k]=v
 return check(a)
tests={'explicit':check(safe),'mixed':change(1,S,'active'),'ambiguous':change(2,'SKU',''),'blank':change(1,P,''),'duplicate':change(1,'SKU',rows[0]['SKU'])}
for name,res in tests.items():
 assert res[belt]['decision']=='TEST STORE ONLY'
 assert res[shoe]['decision']==('TEST STORE ONLY' if name=='explicit' else 'HOLD')
assert 'mixed settings' in tests['mixed'][shoe]['hold']
assert '4 ambiguous row' in tests['ambiguous'][shoe]['hold']
print(json.dumps(dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest(),records=len(rows),original=base,fictional_controls={k:{h:[d['decision'],d['hold']] for h,d in v.items()} for k,v in tests.items()}),indent=2))
