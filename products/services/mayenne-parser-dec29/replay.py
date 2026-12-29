import json,subprocess,hashlib,datetime as dt,pathlib,csv
P=pathlib.Path
raw=P('products/research/fr-open-dec29/pair.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='a285baf303e0a0f4c24f3e36b9fbb7d4cef70ac9980247c06e264fb31e07ef43'
u=next(csv.DictReader(open('products/services/mayenne-dec29/update.csv')))
def find(o,k):
 if isinstance(o,dict):
  if k in o: yield o[k]
  for v in o.values(): yield from find(v,k)
 if isinstance(o,list):
  for v in o: yield from find(v,k)
tests=[]
for x in json.loads(raw)['results']:
 assert x['contractfolderid']==u['folder']
 d,=find(json.loads(x['donnees']),'cac:TenderSubmissionDeadlinePeriod')
 date,time=d['cbc:EndDate'],d['cbc:EndTime']
 assert date[10:]==time[8:]=='+01:00'
 iso=date[:10]+'T'+time
 target=x['datelimitereponse']
 assert target==u[{'26-116804':'expected_old_utc','26-124855':'due_utc'}[x['idweb']]]
 tests.append([x['idweb'],date,iso,target])
js="""const cases=JSON.parse(process.argv[1]);console.log(JSON.stringify(cases.map(([id,d,s])=>[new Date(d).toJSON(),new Date(s).toJSON()])))"""
out=json.loads(subprocess.check_output(['node','-e',js,json.dumps(tests)]))
rows=[]
for (id,d,s,t),(a,b) in zip(tests,out):
 naive=dt.datetime.fromisoformat(d)
 assert naive.tzinfo is None and naive.hour==1 and a is None
 assert dt.datetime.fromisoformat(s)==dt.datetime.fromisoformat(t)==dt.datetime.fromisoformat(b)
 rows.append(dict(notice=id,date_field=d,python_naive=str(naive),node_invalid=a is None,joined=s,utc=b))
assert len(rows)==2
p=P('products/services/mayenne-parser-dec29');p.mkdir(parents=True,exist_ok=True)
(p/'result.json').write_text(json.dumps(rows,indent=2))
print((p/'result.json').read_text())