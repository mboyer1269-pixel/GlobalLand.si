from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,runpy
p=Path('products/services/sqlite-complete-results-dec20/')
d=Path('products/distribution/sqlite-discovery-dec20/')
sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
src=d/'live-diagnostic.txt'
assert sha(src)=='d141db09848dcea48449991a1c54b1bfdf9acee6069dc979e9bf4dabd95a56e7'
assert sha(p/'complete.py')=='882a58d2ce717ae3a44c2fa800c66aae8c46e1c24a1af732bc64f03fdec59223'
assess=runpy.run_path(str(p/'complete.py'))['assess']
controls=json.loads((d/'row-count.json').read_text())['controls']
out={}
def test(name,c,want):
 with tempfile.TemporaryDirectory() as td:
  f=Path(td)/'case.json'
  f.write_text(json.dumps(c))
  r=json.loads(subprocess.check_output([sys.executable,'-I',str(src),str(f)],timeout=6))
 v=assess(r,c['expected_last_rows'])
 assert v==want,(name,v,r)
 out[name]=dict(query=c['query_sql'],verdict=v,match=r['expected_match'],report=r)
 st=r['runs']['all_statements']['statements']
 return st[-1]['rows'] if st else []
M='COMPLETE_MATCH'
X='COMPLETE_MISMATCH'
for t in controls:
 c=t['case']
 n=t['n']
 count='count(*)' in c['query_sql']
 name=('total' if count else 'list')+str(n)
 test(name,c,M if n==50 else X if count or n==49 else 'TRUNCATED_RESULT')
 assert out[name]['match']==t['report']['expected_match']
assert out['list51']['match'] is True
a=controls[4]['case']
def check(name,q,e,v=M):return test(name,dict(a,query_sql=q,expected_last_rows=e),v)
check('empty','SELECT id FROM shipment WHERE 0',[])
check('failure','SELECT abs(-9223372036854775808)',[],'EXECUTION_UNCONFIRMED')
check('wrong','SELECT id FROM shipment WHERE id=1',[['2']],X)
q=a['query_sql'].split(' ORDER BY')[0]
check('confirmed_total',controls[5]['case']['query_sql'],[['51']])
expected=[[str(i)] for i in range(1,52)]
rows=check('first',q+' ORDER BY s.id LIMIT 50',expected[:50])
cursor=int(rows[-1][0])
rows+=check('next',q+f' AND s.id > {cursor} ORDER BY s.id LIMIT 50',expected[50:])
check('end',q+' AND s.id > 51 ORDER BY s.id LIMIT 50',[])
assert rows==expected and len(set(x[0] for x in rows))==51
evidence=dict(fictional=True,source=sha(src),guard=sha(p/'complete.py'),fixture=sha(d/'row-count.json'),results=out,combined=rows)
(p/'replay.json').write_text(json.dumps(evidence,indent=1))
print([(k,v['verdict'],v['match']) for k,v in out.items()],len(rows),rows[-1])