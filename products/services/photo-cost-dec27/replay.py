from pathlib import Path
import json,hashlib,subprocess,sys
base=Path('products/services/photo-cost-dec27')
def pin(p,h):
 assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
cli='products/services/rug-manifest-dec27/check_manifest.py'
pin(cli,'eae534a46e3bf077540c04fd47c6a311bbd3360d83aaa7460eb43542e715797d')
pin('products/research/photo-cost-dec27/pixelz.html','f0036030ff1ab50789fcafd06bbb7ade0e34635a3b3785b5d3d96ab3f9e45c39')
def check(s,p):
 r=subprocess.run([sys.executable,cli],input=json.dumps(dict(skus=s,photos=p)),text=True,capture_output=True,check=False)
 assert r.returncode in (0,2)
 return dict(listed=len(p),above_200=max(0,len(p)-200),illustrative_image_cents=len(p)*95,exit=r.returncode,exceptions=json.loads(r.stdout))
s=[f'{i:04d}' for i in range(1,201)]
p=['stock/'+k+'.jpg' for k in s]
a=check(s,p+['archive/0007.JPG'])
b=check(s,p)
c=check(s,p[1:]+['archive/0007.JPG'])
assert a['exceptions']==[dict(sku='0007',rows=1,photos=['archive/0007.JPG','stock/0007.jpg'],reason='multiple JPGs')] and a['exit']==2
assert b['exit']==0 and not b['exceptions']
assert [(x['sku'],x['reason']) for x in c['exceptions']]==[('0001','missing JPG'),('0007','multiple JPGs')]
assert a['illustrative_image_cents']-b['illustrative_image_cents']==95
out=base/'trial.json'
out.write_text(json.dumps(dict(fictional=True,extra=a,owner_selected_stock=b,equal_count_failure=c),indent=2)+'\n')
print(out.read_text())