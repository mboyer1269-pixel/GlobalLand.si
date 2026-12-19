from pathlib import Path
import json,re,hashlib
p=Path('products/distribution/size-price/')
t=json.loads((p/'test.json').read_text())
b=(p/'served.html').read_bytes()
assert hashlib.sha256(b).hexdigest()==t['destination']
assert b'up to 20 variant rows' in b and b'need the Shopify CSV rows you produced' in b
pairs=re.findall(r'(SH100-BLA-\d+) · B (\d+)\.00 → A (\d+)\.00',t['results']['example'])
assert len(pairs)==2
reference={k:int(a) for k,b,a in pairs}
observed={k:int(b) for k,b,a in pairs}
assert sum(reference.values())==sum(observed.values())==245
x,y=sorted(reference)
def compare(requested,selected,amount):
    if selected!=requested: return 'confirm selected SKU'
    return 'match' if reference[requested]==amount else 'price differs'
runs=[(x,None,120),(x,y,120),(x,x,120),(x,x,125),(y,y,125),(y,y,120)]
results=[compare(*r) for r in runs]
assert results==['confirm selected SKU']*2+['price differs','match']*2
for row,result in zip(runs,results): print(*row,'=>',result)
assert observed=={x:reference[y],y:reference[x]}
print('Two-row totals',sum(reference.values()),sum(observed.values()))
