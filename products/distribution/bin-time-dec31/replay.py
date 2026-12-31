import json,hashlib,subprocess,sys
from pathlib import Path
d=Path(__file__).parent
exe=d/'served.txt'
assert hashlib.sha256(exe.read_bytes()).hexdigest()=='d141db09848dcea48449991a1c54b1bfdf9acee6069dc979e9bf4dabd95a56e7'
proof={}
for name,n in [('case',9),('control',10)]:
 seed=f"CREATE TABLE counts(bin TEXT PRIMARY KEY,minute INTEGER,qty INTEGER,book INTEGER); INSERT INTO counts VALUES('A',550,{n},8),('B',580,7,7);"
 sql="SELECT sum(qty-book) AS raw_gap FROM counts; WITH transfer(bin,delta) AS (VALUES('A',-2),('B',2)) SELECT bin,qty+CASE WHEN minute<570 THEN delta ELSE 0 END-book AS variance FROM counts JOIN transfer USING(bin) ORDER BY bin;"
 rows=[['A',str(n-10)],['B','0']]
 obj=dict(case_id='bin-time-'+name,seed_sql=seed,query_sql=sql,reproduce_first_statement_only=True,expected_last_rows=rows)
 file=d/(name+'.json')
 file.write_text(json.dumps(obj,indent=2))
 r=json.loads(subprocess.check_output([sys.executable,str(exe),str(file)]))
 assert r['expected_match']
 for mode,run in r['runs'].items():
  assert not run.get('error') and not run['open_statements_after_run'] and run['close_rc']==0
  got=[s['rows'] for s in run['statements'] if s['executed']]
  assert got==[[[str(n-8)]]]+([rows] if mode=='all_statements' else []),got
  proof[name+' '+mode]=got
 proof['sqlite']=r['sqlite_version']
(d/'proof.json').write_text(json.dumps(proof,indent=2))
print(proof)
