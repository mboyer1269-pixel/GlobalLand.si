from pathlib import Path
import csv,json,hashlib,subprocess,tempfile,sys
root=Path('products/sites/shopify-catalogue-example')
for f,d in [('transform.py','ab5a7018ece8b84c442492289fb252cedb2189085042d4d9084afb21947c539e'),('verify.py','54d4d53e8656fdb7e7e7416477247039a584469520f2078b095bcdb915ae4d39'),('verify_example.py','e7d92cc23e2f181a590a301b96e178511d94f44626eb58252a041428962f0b30')]:
 assert hashlib.sha256((root/f).read_bytes()).hexdigest()==d,f
v=root/'fixtures/before-variants.csv'
i=root/'fixtures/before-images.csv'
def build(folder,src):
 folder.mkdir()
 report=folder/'r.json'
 subprocess.run([sys.executable,root/'transform.py','--variants',src,'--images',i,'--out',folder/'p.csv','--report',report,'--max-rows-per-file','5'],capture_output=True,check=True)
 r=json.loads(report.read_text())
 assert r['ok'] and len(r['files'])==2
 return list(map(Path,r['files']))
with tempfile.TemporaryDirectory() as temp:
 t=Path(temp)
 new=t/'latest.csv'
 new.write_text(v.read_text().replace('2000000001005,45.00','2000000001005,49.00'))
 a=build(t/'old',v)
 b=build(t/'new',new)
 results={}
 for name,files in [('current',b),('mixed',[b[0],a[1]]),('extra',b+[a[1]])]:
  p=subprocess.run([sys.executable,root/'verify_example.py',new,i,*files],capture_output=True,text=True)
  r=json.loads(p.stdout)
  rows=[(f.parent.name+'/'+f.name,n,x['Price']) for f in files for n,x in enumerate(csv.DictReader(f.open(newline='')),2) if x['SKU']=='BL7-TAN-90']
  results[name]=dict(exit=p.returncode,rows=r['rows'],failed=r['failed'],sku_BL7_TAN_90=rows)
 assert results['current']['exit']==0 and results['mixed']['rows']==results['current']['rows']==12
out=Path(__file__).with_name('result.json')
out.write_text(json.dumps(results,indent=2))
print(out.read_text())