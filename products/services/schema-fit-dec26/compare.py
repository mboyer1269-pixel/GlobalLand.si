from pathlib import Path
import csv,io,json
root=Path('products/services/marketplace-formats-dec26/')
ref=json.loads((root/'productos.json').read_text())
assert [r['sku'] for r in ref]==['0007','0012']
def compare(raw):
 rows=list(csv.reader(io.StringIO(raw,newline=''),strict=True))
 assert rows[0]==['sku','nombre','precio'] and all(len(r)==3 for r in rows)
 assert len(rows)==len(ref)+1
 return [{'record':i,'field':f,'expected':r[f],'actual':v} for i,(r,row) in enumerate(zip(ref,rows[1:]),2) for f,v in zip(rows[0],row) if r[f]!=v]
raw=(root/'productos.csv').read_bytes().decode()
bad=raw.replace('0007','7').replace('12.50','12.5')
a,b=compare(raw),compare(bad)
assert a==[] and [(x['record'],x['field']) for x in b]==[(2,'sku'),(2,'precio')]
out=Path('products/services/schema-fit-dec26/')
out.mkdir(exist_ok=True,parents=True)
(out/'changed.csv').write_bytes(bad.encode())
(out/'comparison.json').write_text(json.dumps(dict(original=a,changed=b),ensure_ascii=False,indent=2))
print((out/'comparison.json').read_text(),(out/'changed.csv').read_text())