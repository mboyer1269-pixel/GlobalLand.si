from pathlib import Path
import csv,json,sys,subprocess,tempfile,hashlib
p=Path(__file__).resolve().parent
data=json.loads((p/'check.json').read_text())
cli=Path('products/sites/shopify-catalogue-example/transform.py').resolve()
assert hashlib.sha256(cli.read_bytes()).hexdigest()==data['sha256']=='ab5a7018ece8b84c442492289fb252cedb2189085042d4d9084afb21947c539e'
results=[]
for n,c in enumerate(data['cases']):
 with tempfile.TemporaryDirectory() as td:
  t=Path(td)
  for name in ['inputs','images']:
   with (t/name).open('w',newline='',encoding='utf8') as f:
    w=csv.DictWriter(f,fieldnames=list(c[name][0]))
    w.writeheader()
    w.writerows(c[name])
  r=subprocess.run([sys.executable,str(cli),'--variants','inputs','--images','images','--out','out.csv','--report','report.json'],cwd=t,capture_output=True,timeout=5)
  report=json.loads((t/'report.json').read_text())
  ids=[row['style_id'] for row in c['inputs']]
  failed=n in (2,3)
  assert r.returncode==(2 if failed else 0) and (t/'out.csv').exists()!=failed
  rows=[]
  if failed:
   assert report['errors']==['styles %s and %s produce the same URL handle x-x'%tuple(ids)]
  else:
   with (t/'out.csv').open(encoding='utf8',newline='') as f: rows=[[x['SKU'],x['URL handle']] for x in csv.DictReader(f)]
   assert len(rows)==len(ids)==len(set(x[1] for x in rows)) and rows[0][1]=='x-x'
  results.append(dict(styles=ids,exit=r.returncode,errors=report['errors'],sku_handle=rows))
assert len(results)==5
print(json.dumps(results,ensure_ascii=False,indent=2))