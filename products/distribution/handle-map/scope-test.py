from pathlib import Path
import csv,sys,subprocess,json,tempfile,hashlib
root=Path('products/sites')
cat=root/'shopify-catalogue-example'
cli=root/'sku-handle-check/handles.py'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(cli)=='d8786975f39298ac1f52e41d08d254c7be6f35320e015abd9fdb734a5a81e67a'
assert sha(cat/'verify.py')=='54d4d53e8656fdb7e7e7416477247039a584469520f2078b095bcdb915ae4d39'
sys.path.insert(0,str(cat))
from verify import verify,EXP
def read(name):return list(csv.reader((cat/'fixtures'/name).read_text().splitlines()))[1:]
v=read('before-variants.csv')
im=read('before-images.csv')
base=read('after-shopify.csv')
ref=cli.parent/'approved.csv'
assert sha(ref)=='14b4afc728fd0d1e42eb4797869f33bdfb11b0ccd5806105b00842ae7d8a466c'
a,b=sorted(set(r[1] for r in base))
evidence=[]
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'out.csv'
 m=Path(t)/'map.csv'
 for url,code in [(0,0),(1,0),(0,1),(1,1)]:
  rows=[r[:] for r in base]
  if url:
   for r in rows:r[1]=b if r[1]==a else a
  variants=[r for r in rows if r[5]]
  x,y=variants[0],variants[-1]
  if code:x[6],y[6]=y[6],x[6]
  assert sorted(r[6] for r in rows)==sorted(r[6] for r in base)
  def write(path,head,data):
   with path.open('w',newline='') as h:csv.writer(h,lineterminator='\n').writerows([head,*data])
  write(f,EXP,rows)
  write(m,['SKU','URL handle'],[[r[5],r[1]] for r in variants])
  proc=subprocess.run([sys.executable,str(cli),str(ref),str(m)],capture_output=True,text=True,timeout=5)
  changes=json.loads(proc.stdout)['changes']
  checks,n,g=verify([f],v,im)
  failed=[k for k,value in checks.items() if not value]
  assert len(checks)==12 and proc.returncode==url and len(changes)==8*url
  assert failed==(['identifiers_preserved_sku_barcode_color_size_price'] if code else [])
  evidence.append(dict(handles_swapped=bool(url),barcodes_swapped=bool(code),changed_handles=len(changes),failed=failed))
print(json.dumps(evidence,indent=2))
