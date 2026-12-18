import csv,json,hashlib
from collections import Counter
from pathlib import Path
root=Path('products/sites/shopify-catalogue-example/fixtures/')
a,b=[list(csv.DictReader((root/name).read_text().splitlines())) for name in ['before-variants.csv','after-shopify.csv']]
s=Path('products/research/openrefine-dec18/survey.json')
assert hashlib.sha256(s.read_bytes()).hexdigest()=='827c523a88521f1217c33a118bc15e9d5d596e763b575c990431bcdd2d5cca14'
assert len(a)==8 and len(b)==12
def compare(rows):
 left=Counter(r['sku'] for r in a)
 right=Counter(r['SKU'] for r in rows if r['SKU'])
 return dict(joined_pairs=sum(left[k]*right[k] for k in left),missing=sorted(left.keys()-right.keys()),extra=sorted(right.keys()-left.keys()),repeated=sorted(k for k in right if right[k]>1),blank=sum(not r['SKU'] for r in rows))
variants=[r for r in b if r['SKU']]
assert len(variants)==8
bad=[dict(r) for r in b]
v=[r for r in bad if r['SKU']]
v[1]['SKU']=v[0]['SKU']
result={'fictional_original':compare(b),'one_key_replaced':compare(bad)}
assert result['fictional_original']==dict(joined_pairs=8,missing=[],extra=[],repeated=[],blank=4)
assert compare(bad)==dict(joined_pairs=8,missing=[variants[1]['SKU']],extra=[],repeated=[variants[0]['SKU']],blank=4)
print(json.dumps(result,indent=2))
