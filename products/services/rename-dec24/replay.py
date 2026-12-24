from pathlib import Path
import hashlib,csv,json,tempfile,subprocess,sys
base=Path('products/services/catalogue-cross-batch-dec24/served-dec24.py').resolve()
compare=Path('products/sites/sku-handle-check/handles.py').resolve()
assert [hashlib.sha256(f.read_bytes()).hexdigest() for f in (base,compare)]==['ab5a7018ece8b84c442492289fb252cedb2189085042d4d9084afb21947c539e','d8786975f39298ac1f52e41d08d254c7be6f35320e015abd9fdb734a5a81e67a']
def write(f,rows):
 with f.open('w',newline='') as h: csv.writer(h).writerows(rows)
out=[]
with tempfile.TemporaryDirectory() as tmp:
 for i,title in enumerate(['Rain Coat','RAIN-COAT','Rain Jacket']):
  t=Path(tmp)/str(i);t.mkdir()
  write(t/'v.csv',[['style_id','title','color','size','sku','barcode','price'],['007',title,'Blue','M','0007','0012','45.00']])
  write(t/'i.csv',[['style_id','color','position','url'],['007','Blue',1,'https://example.org/a.png']])
  subprocess.run([sys.executable,base,'--variants','v.csv','--images','i.csv','--out','o.csv','--report','r.json'],cwd=t,timeout=5,check=True,capture_output=True)
  with (t/'o.csv').open() as h: row,=csv.DictReader(h)
  assert (row['SKU'],row['Barcodes'])==('0007','0012')
  write(t/'map.csv',[['SKU','URL handle'],[row['SKU'],row['URL handle']]])
  r=subprocess.run([sys.executable,compare,Path(tmp)/'0/map.csv',t/'map.csv'],capture_output=True,timeout=5)
  assert r.returncode==int(i==2)
  out.append(dict(title=title,handle=row['URL handle'],converter_exit=0,map_exit=r.returncode,**json.loads(r.stdout)))
assert out[2]['changes']==[dict(sku='0007',approved='rain-coat-007',observed='rain-jacket-007')]
print(json.dumps(out,indent=2))