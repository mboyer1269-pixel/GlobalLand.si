from pathlib import Path
import hashlib,json,subprocess
d=Path('products/services/weighted-attendance-dec31/')
s=Path('products/sites/sqlite-attendance/')
s.mkdir(parents=True,exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(d/'served.txt')=='d141db09848dcea48449991a1c54b1bfdf9acee6069dc979e9bf4dabd95a56e7'
assert sha(d/'live.html')=='1dbcaa64a3f399c03612ce1c999e342fc901727ed4889bfee83a0afc7bcd78db'
seed=json.loads((d/'reference.json').read_text())['seed']
assert seed.startswith('CREATE TABLE sessions') and len(seed)<500
bad="""WITH rates AS (
 SELECT cohort, avg(100.0*(status='Present')) AS pct
 FROM sessions WHERE status IN ('Present','Absent') GROUP BY cohort
)
SELECT round(avg(pct),2) AS cohort_mean_pct FROM rates;"""
good="""SELECT count(*) FILTER (WHERE status='Present') AS attended,
 count(*) AS eligible, round(avg(100.0*(status='Present')),2) AS pooled_pct,
 count(rating) FILTER (WHERE status='Present') AS rated,
 avg(rating) FILTER (WHERE status='Present') AS mean_rating
FROM sessions WHERE status IN ('Present','Absent');"""
cases={}
for name,change,first,last in [('attendance','','58.33',['3','5','60.0','2','2.0']),('missing','UPDATE sessions SET rating=NULL;','58.33',['3','5','60.0','0',None]),('cancelled',"UPDATE sessions SET status='Cancelled';",None,['0','0',None,'0',None])]:
 p=s/'attendance.json' if not change else Path('/tmp/'+name+'.json')
 p.write_text(json.dumps(dict(case_id=name,seed_sql=seed+change,query_sql=bad+'\n'+good,reproduce_first_statement_only=True,expected_last_rows=[last]),indent=2)+'\n')
 r=json.loads(subprocess.check_output(['python3','-I',str(d/'served.txt'),str(p)]))
 a,b=[r['runs'][k] for k in ['as_written_first_statement_only','all_statements']]
 rows=lambda x:[t['rows'] for t in x['statements'] if t.get('executed')]
 print(name,rows(a),rows(b),r['expected_match'])
 assert r['expected_match'] and rows(a)==[[[first]]] and rows(b)==[[[first]],[last]] and all(x['close_rc']==0 and not x['open_statements_after_run'] for x in (a,b))
 cases[name]=dict(first=rows(a),full=rows(b),sqlite=r['sqlite_version'])
(d/'replay.json').write_text(json.dumps(dict(cases=cases,script=sha(d/'served.txt'),download=sha(s/'attendance.json'),home=sha(d/'live.html')),indent=2))
