from pathlib import Path
import csv,json,subprocess,sys,tempfile,hashlib
from decimal import Decimal
root=Path(__file__).resolve().parent
v,i,o=[root/x for x in ('before-variants.csv','before-images.csv','after-shopify.csv')]
for f,h in [('verify.py','54d4d53e8656fdb7e7e7416477247039a584469520f2078b095bcdb915ae4d39'),('verify_example.py','e7d92cc23e2f181a590a301b96e178511d94f44626eb58252a041428962f0b30')]:
 assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h
def swap(src,dest,key,price):
 with src.open(newline='') as fp: rows=list(csv.DictReader(fp))
 pair=[]
 for sku in ('SH100-BLA-40','BL7-TAN-90'):
  found=[x for x in rows if x[key]==sku]
  assert len(found)==1
  pair.append(found[0])
 a,b=pair
 assert [a[price],b[price]]==['120.00','45.00']
 a[price],b[price]=b[price],a[price]
 assert sum(Decimal(x[price]) for x in pair)==Decimal('165.00')
 with dest.open('w',newline='') as fp:
  w=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator="\n")
  w.writeheader()
  w.writerows(rows)
with tempfile.TemporaryDirectory() as tmp:
 x,y=Path(tmp)/'input.csv',Path(tmp)/'output.csv'
 swap(v,x,'sku','price')
 swap(o,y,'SKU','Price')
 results={}
 for name,u,z,expected in [('output_only',v,y,1),('corrected',v,o,0),('both_swapped',x,y,0)]:
  proc=subprocess.run([sys.executable,root/'verify_example.py',u,i,z],capture_output=True,text=True)
  print(name,proc.returncode,json.loads(proc.stdout)['failed'])
  assert proc.returncode==expected
  assert json.loads(proc.stdout)['failed']==(['identifiers_preserved_sku_barcode_color_size_price'] if expected else [])
  results[name]={'exit':proc.returncode,'report':json.loads(proc.stdout)}
 (root/'results.json').write_text(json.dumps(results,indent=2)+'\n')