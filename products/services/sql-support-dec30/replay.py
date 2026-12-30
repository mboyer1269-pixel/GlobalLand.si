import json,subprocess,sys,hashlib,tempfile
from pathlib import Path
tool=Path(sys.argv[1]).resolve()
assert hashlib.sha256(tool.read_bytes()).hexdigest()=='d141db09848dcea48449991a1c54b1bfdf9acee6069dc979e9bf4dabd95a56e7'
out=[]
with tempfile.TemporaryDirectory() as d:
 for n in (49,50,51):
  f=Path(d)/'case.json'
  f.write_text(json.dumps(dict(query_sql='WITH RECURSIVE x(i) AS (VALUES(1) UNION ALL SELECT i+1 FROM x WHERE i<%d) SELECT i FROM x ORDER BY i'%n,expected_last_rows=[[str(i)] for i in range(1,51)])))
  r=json.loads(subprocess.check_output([sys.executable,'-I',str(tool),str(f)],cwd=d))
  a=r['runs']['all_statements']
  assert not a['error'] and not a['unexecuted_tail']
  t=a['statements'][-1]
  assert t['row_count']==n
  out.append(dict(total=n,retained=len(t['rows']),reported=r['expected_match'],complete_match=r['expected_match'] and t['row_count']==50))
print(json.dumps(out,indent=2))
