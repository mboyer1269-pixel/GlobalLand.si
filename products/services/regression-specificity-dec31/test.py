import json,subprocess,sys,tempfile,hashlib
from pathlib import Path
base=Path('products/services/regression-value-dec31')
data={}
for label,path in [('served','products/distribution/bin-time-dec31/served.txt'),('staged','products/sites/sqlite-statement-diagnostic/local/diagnose.py')]:
 assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==json.loads((base/'results.json').read_text())[label]['sha256']
 def run(kind,mutate=False):
  obj=json.loads((base/('case-'+kind+'.json')).read_text())
  if mutate: obj['query_sql']=obj['query_sql'].replace('ORDER BY bin','ORDER BY bin DESC')
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'case.json'
   p.write_text(json.dumps(obj))
   r=json.loads(subprocess.check_output([sys.executable,'-I',path,str(p)],timeout=6))
  assert r['status']=='OK'
  return dict(match=r['expected_match'],rows=[s['rows'] for s in r['runs']['all_statements']['statements'] if s['executed']][-1])
 good=run('signed')
 assert good==dict(match=True,rows=[['A','-1'],['B','0']])
 for name,bad in [('intended',run('clamped')),('wrong_reason',run('signed',True))]:
  old=bad['match'] is False and good['match'] is True
  precise=old and bad['rows']==[['A','0'],['B','0']]
  assert old and precise==(name=='intended')
  data[label+'_'+name]=dict(bad=bad,good=good,original_pair_check=old,exact_rows_check=precise)
out=Path('products/services/regression-specificity-dec31/results.json')
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(data,indent=2))
print(out.read_text())
