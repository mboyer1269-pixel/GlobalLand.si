import json,hashlib,tempfile,subprocess
from pathlib import Path
base=Path('products/services/regression-value-dec31/')
out=Path('products/services/regression-specificity-dec31/')
doc=(base/'handoff.md').read_text()
cmd=doc.split('```sh\n')[1].split('\n```')[0]

cases=[json.loads(x) for x in doc.split('```json\n')[1].split('\n```')[0].splitlines()]
assert cases==[json.loads((base/f'case-{k}.json').read_text()) for k in ('clamped','signed')]
record={'handoff_sha256':hashlib.sha256(doc.encode()).hexdigest()}
for label,path in [('served','products/distribution/bin-time-dec31/served.txt'),('staged','products/sites/sqlite-statement-diagnostic/local/diagnose.py')]:
 script=Path(path).read_bytes()
 digest=hashlib.sha256(script).hexdigest()
 assert digest==json.loads((base/'results.json').read_text())[label]['sha256']
 record[label]={'sha256':digest}
 rev=dict(cases[1],query_sql=cases[1]['query_sql'].replace('ORDER BY bin;', 'ORDER BY bin DESC;'))
 for name,first,expected in [('intended',cases[0],0),('reversed',rev,1),('both_pass',cases[1],1)]:
  with tempfile.TemporaryDirectory() as tmp:
   d=Path(tmp)
   (d/'diagnose.py').write_bytes(script)
   for k,c in zip(('clamped','signed'),(first,cases[1])): (d/f'case-{k}.json').write_text(json.dumps(c))
   r=subprocess.run(['/bin/sh','-c',cmd],cwd=d,timeout=15,capture_output=True)
   assert not r.stderr and r.returncode==expected,r
   pair=[]
   for f in ['bad','good']:
    x=json.loads((d/(f+'.json')).read_text())
    assert x['status']=='OK'
    pair.append([x['expected_match'],[s['rows'] for s in x['runs']['all_statements']['statements'] if s['executed']][-1]])
   assert pair[0]=={'intended':[False,[['A','0'],['B','0']]],'reversed':[False,[['B','0'],['A','-1']]],'both_pass':[True,[['A','-1'],['B','0']]]}[name]
   assert pair[1]==[True,[['A','-1'],['B','0']]]
   record[label][name]=[r.returncode,pair]
(out/'literal.json').write_text(json.dumps(record))
print(record)