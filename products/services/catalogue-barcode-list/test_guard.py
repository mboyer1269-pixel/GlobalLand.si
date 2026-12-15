from pathlib import Path
import json,sys,subprocess,hashlib
d=Path('products/services/catalogue-barcode-list/')
p=d/'guard.py'
src=d/'results.json'
data=json.loads(src.read_text())
out=[]
def run(mode,s,o,literal,expected,old=None):
 r=subprocess.run([sys.executable,str(p),mode,'--',s,o] if not literal else [sys.executable,str(p),'--literal',mode,'--',s,o],capture_output=True,text=True,timeout=4)
 a=json.loads(r.stdout)
 assert r.returncode==expected and bool(a['issues'])==bool(expected),(a,r.stderr)
 out.append(dict(mode=mode,source=s,literal=literal,prior_verifier_exit=old,**a))
assert len(data['cases'])==8
for c in data['cases']:
 m,s,o=c['mode'],c['input'],c['output']
 run(m,s,o,False,0 if c['name']=='single' else 2,c['verify']['exit'])
 if c['name']=='pair':
  run(m,s,o,True,0)
  for k in ['list_syntax','reorder_only']:
   x=c[k];run(m,s,x['value'],True,2,x['result']['exit'])
run('default','','',False,2)
run('default','0001','1',False,2)
run('default','A:B',r'A\:B',True,0)
run('default',r'A\B',r'A\\B',True,0)
h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
q=d/'guard-tests.json'
q.write_text(json.dumps(dict(fictional=True,guard_sha256=h(p),source_sha256=h(src),tests=out),indent=2))
print(len(out),[x for x in out if x['literal'] and x['prior_verifier_exit']==0])
