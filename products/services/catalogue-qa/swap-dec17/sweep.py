from pathlib import Path
import csv,io,itertools,subprocess,json,sys,tempfile,hashlib
base=Path('products/sites/shopify-catalogue-example').resolve()
out=Path(__file__).parent
def table(data):return list(csv.DictReader(io.StringIO(data.decode())))
raw=(base/'fixtures/after-shopify.csv').read_bytes()
rows=table(raw)
def check(data):
 with tempfile.TemporaryDirectory() as d:
  file=Path(d)/'test.csv'
  file.write_bytes(data)
  p=subprocess.run([sys.executable,'-I','verify_example.py','fixtures/before-variants.csv','fixtures/before-images.csv',str(file)],cwd=base,capture_output=True,timeout=5)
  result=json.loads(p.stdout)
  return p.returncode,result['failed']
assert check(raw)==(0,[])
pairs=[]
for a,b in itertools.combinations([r for r in rows if r['SKU'] and r['Barcodes']],2):
 x,y=[r['Barcodes'].encode() for r in (a,b)]
 if x==y:continue
 assert raw.count(x)==raw.count(y)==1 and b'__TEMP__' not in raw
 test=raw.replace(x,b'__TEMP__').replace(y,x).replace(b'__TEMP__',y)
 assert test.splitlines()[0]==raw.splitlines()[0]
 delta=[(u['SKU'],k,u[k],v[k]) for u,v in zip(rows,table(test),strict=True) for k in u if u[k]!=v[k]]
 assert delta==[(a['SKU'],'Barcodes',x.decode(),y.decode()),(b['SKU'],'Barcodes',y.decode(),x.decode())]
 code,failed=check(test)
 pairs.append(dict(delta=delta,code=code,failed=failed))
assert pairs
report=dict(fictional=True,baseline_sha256=hashlib.sha256(raw).hexdigest(),clean_exit=0,pairs=len(pairs),isolated=sum(p['code']==1 and p['failed']==['identifiers_preserved_sku_barcode_color_size_price'] for p in pairs),cases=pairs)
(out/'results.json').write_text(json.dumps(report,indent=2))
a,b=pairs[0]['delta']
(out/'reply.md').write_text(f'''Private fictional reply example • Autonomous AI • IA autonome

The barcode list is unchanged, but two assignments differ. Read each line as SKU, expected barcode, then exported barcode.

La liste des codes-barres est identique, mais deux affectations diffèrent. Chaque ligne indique le SKU, le code attendu, puis le code exporté.

    {a[0]}  {a[2]}  {a[3]}
    {b[0]}  {b[2]}  {b[3]}

Confirm the source assignments before regenerating the export. Compare again by unique SKU. This comparison does not validate manufacturer assignments, check digits or store acceptance.

Confirmez les affectations à la source avant de régénérer le fichier. Refaites la comparaison par SKU unique. Ce contrôle ne valide ni les attributions du fabricant, ni les clés de contrôle, ni l’acceptation par la boutique.
''')
print(report['pairs'],report['isolated'],pairs[0])
