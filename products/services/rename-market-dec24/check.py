from pathlib import Path
import json,hashlib,re,html
base=Path('products/research/rename-market-dec24/')
def source(name,sha):
 b=(base/name).read_bytes()
 assert hashlib.sha256(b).hexdigest()==sha
 return ' '.join(html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<script\b[^>]*>.*?</script>','',b.decode(),flags=re.I|re.S))).split())
doc=source('import.html','04a8f44f01bc2099c5f1737787fb11507583641690001445651f799c80ec83b0')
for phrase in ['Overwrite products with matching handles','the values in the CSV file overwrite','ignored during CSV import']: assert phrase in doc
app=source('bulk-product-editor.html','f72c59aad85330d7342f237c9dd31ecef96dfcf5a086285298d81a95e687cad6')
for phrase in ['10 Product Limit','preview old and new values','Basic','$30']: assert phrase in app
runs=json.loads(Path('products/distribution/rename-dec24/check.json').read_text())['runs']
old,new=runs[0]['handle'],runs[2]['handle']
assert (old,new)==('rain-coat-007','rain-jacket-007')
def check(rows,sku,target):
 if not target.strip() or not sku.strip() or any(not all(v.strip() for v in r) for r in rows): return 'incomplete'
 refs=[(product,h) for s,product,h in rows if s==sku]
 if len(refs)!=1:return 'unresolved SKU'
 product,h=refs[0]
 owners={p for s,p,t in rows if t==target}
 if owners-{product}:return 'hold: other product'
 if h!=target:return 'hold: changed'
 return 'unchanged in snapshot'
rows=[('0007','A',old),('0008','A',old)]
cases=[(rows,old,'unchanged in snapshot'),(rows,new,'hold: changed'),(rows+[('0009','B',new)],new,'hold: other product'),(rows+rows,new,'unresolved SKU'),(rows,'','incomplete')]
out=[check(r,'0007',t) for r,t,_ in cases]
assert out==[e for _,_,e in cases]
print(json.dumps(out,ensure_ascii=False))