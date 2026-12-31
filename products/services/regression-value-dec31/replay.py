from pathlib import Path
import json,hashlib,subprocess,sys
out=Path('products/services/regression-value-dec31')
out.mkdir(parents=True,exist_ok=True)
d=Path('products/distribution/bin-time-dec31')
report={}
for label,exe,want in [('served',d/'served.txt','d141db09848dcea48449991a1c54b1bfdf9acee6069dc979e9bf4dabd95a56e7'),('staged',Path('products/sites/sqlite-statement-diagnostic/local/diagnose.py'),'b5c311e9d53479deacda61170d4f7d37234ca8da0252567d2dd385a7a2d602b5')]:
 assert hashlib.sha256(exe.read_bytes()).hexdigest()==want
 data=report[label]={'sha256':want}
 for sample in ['control','case']:
  for kind in ['clamped','signed']:
   c=json.loads((d/(sample+'.json')).read_text())
   term='qty+CASE WHEN minute<570 THEN delta ELSE 0 END-book'
   assert c['query_sql'].count(term)==1
   if kind=='clamped': c['query_sql']=c['query_sql'].replace(term,'max(0,'+term+')')
   name=sample+'-'+kind
   c['case_id']=name
   f=out/(name+'.json')
   f.write_text(json.dumps(c,ensure_ascii=False)+'\n')
   proc=subprocess.run([sys.executable,'-I',str(exe),str(f)],capture_output=True,timeout=6)
   r=json.loads(proc.stdout)
   assert r['status']=='OK' and r['sqlite_version']=='3.40.1'
   runs=r['runs']
   for run in runs.values(): assert not any(run.get(k) for k in ['error','seed_error','open_statements_after_run','close_rc'])
   def rows(k):return [s['rows'] for s in runs[k]['statements'] if s['executed']]
   first=rows('as_written_first_statement_only')
   full=rows('all_statements')
   assert first==[[['2' if sample=='control' else '1']]] and full[:-1]==first
   assert full[-1]==[['A','-1' if sample=='case' and kind=='signed' else '0'],['B','0']]
   assert r['expected_match']==(name!='case-clamped')
   data[name]=dict(first=first,last=full[-1],match=r['expected_match'],status=r['status'],exit=proc.returncode,sqlite=r['sqlite_version'])
(out/'results.json').write_text(json.dumps(report,indent=2))
print(report)