from pathlib import Path
import csv, json, tempfile, sys, hashlib
from collections import Counter
base=Path('products/sites/shopify-catalogue-example')
sys.path.insert(0,str(base.resolve()))
import verify
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def compare(reference,actual):
 def indexed(rows):
  pairs=[(r['SKU'],r['URL handle']) for r in rows if r['SKU']]
  if not pairs or any(not k.strip() or not v.strip() for k,v in pairs) or len(dict(pairs))!=len(pairs):raise ValueError('Review missing handles or ambiguous SKU keys')
  return dict(pairs)
 a,b=map(indexed,(reference,actual))
 return [{'sku':k,'approved':a.get(k),'observed':b.get(k)} for k in sorted(a.keys()|b.keys()) if a.get(k)!=b.get(k)]
def run():
 f=base/'fixtures'
 source=read(f/'after-shopify.csv')
 v=[list(r.values()) for r in read(f/'before-variants.csv')]
 im=[list(r.values()) for r in read(f/'before-images.csv')]
 h=list(dict.fromkeys(r['URL handle'] for r in source))
 assert len(h)==2
 swapped=[dict(r,**{'URL handle':h[1-h.index(r['URL handle'])]}) for r in source]
 assert Counter(r['SKU'] for r in source)==Counter(r['SKU'] for r in swapped)
 out={}
 with tempfile.TemporaryDirectory() as tmp:
  for name,rows in [('baseline',source),('swapped',swapped)]:
   p=Path(tmp)/'check.csv'
   with p.open('w',newline='',encoding='utf-8') as t:
    w=csv.DictWriter(t,fieldnames=list(source[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
   checks,n,g=verify.verify([p],v,im)
   changes=compare(source,read(p))
   assert len(changes)==(8 if name=='swapped' else 0)
   out[name]=dict(rows=n,products=g,checks=len(checks),failed=[k for k,b in checks.items() if not b],changes=changes)
 for bad in [source+source[:1],[dict(source[0],**{'URL handle':''})]+source[1:]]:
  try:compare(source,bad)
  except ValueError:continue
  raise AssertionError('ambiguous key accepted')
 assert not compare(source,source[::-1])
 out['inputs']={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [base/'verify.py',*sorted(f.glob('*.csv'))]}
 out['limits']='Fictional approved reference. Requires a separately trusted SKU-to-handle map. Ignores rows without SKU. No live store, overwrite, order or payment tested.'
 return out
if __name__=='__main__':print(json.dumps(run(),indent=2))