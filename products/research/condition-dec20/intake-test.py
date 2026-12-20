from pathlib import Path
import subprocess as sp,sys,json,hashlib,tempfile,csv,runpy
from collections import Counter
D=Path('products/research/condition-dec20')
P=Path('products/sites/shopify-catalogue-example')
R=Path('products/services/catalogue-qa/runtime')
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(D/'served-intake.html')=='8bb6898a489669b02cd4db20f10abbe524a2d87b4c4590d233b49d337eb83bcc'
scripts=['transform.py','verify.py','verify_example.py']
assert all(sha(P/f)==sha(R/f) for f in scripts)
c=runpy.run_path(str(D/'compare.py'))
base=c['expected']
swap={**base,('A','001'):'used',('A','009'):'new'}
assert Counter(base.values())==Counter(swap.values())
issues=list(c['compare']([(*k,v) for k,v in swap.items()]))
assert [i[1] for i in issues]==['001','009']
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 def run(script,*args,rc=0):
  proc=sp.run([sys.executable,str((R/script).resolve()),*args],cwd=t,capture_output=True,text=True)
  assert proc.returncode==rc,(proc.stderr,proc.stdout)
  return proc.stdout
 (t/'i.csv').write_text('style_id,color,position,url\nS,Blue,1,https://example.org/blue.jpg\n')
 out={}
 for name,m in [('original',base),('swapped',swap)]:
  v=name+'.csv';o=name+'-out.csv'
  (t/v).write_text('style_id,title,color,size,sku,barcode,price,condition\n'+''.join(f'S,Shoe,Blue,{40+j},{s},000{s},12.00,{m["A",s]}\n' for j,s in enumerate(['001','009'])))
  run('transform.py','--variants',v,'--images','i.csv','--out',o)
  out[name]=dict(input=(t/v).read_text(),output_hash=sha(t/o),report=json.loads(run('verify_example.py',v,'i.csv',o)))
 assert out['original']['output_hash']==out['swapped']['output_hash']
 data=(t/o).read_text()
 assert 'condition' not in data.lower()
 assert [x['SKU'] for x in csv.DictReader(data.splitlines())]==['001','009']
 (t/'bad.csv').write_text(data.replace('000001','000007'))
 fail=json.loads(run('verify_example.py',v,'i.csv','bad.csv',rc=1))['failed']
 assert 'identifiers_preserved_sku_barcode_color_size_price' in fail
 out.update(export=data,control_failure=fail,channel_comparison=issues,hashes={f:sha(R/f) for f in scripts})
 print(json.dumps(out,indent=2))
