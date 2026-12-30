import json,subprocess,hashlib
from pathlib import Path
from datetime import datetime,timezone
def walk(x):
 if isinstance(x,list):
  for i in x: yield from walk(i)
 if isinstance(x,dict):
  for k,v in x.items():
   if k=='cac:TenderSubmissionDeadlinePeriod':
    date,time=v['cbc:EndDate'],v['cbc:EndTime']
    assert date[10:]==time[-6:]
    yield date[:10]+'T'+time
   elif k=='dateReceptionOffres': yield v
   else: yield from walk(v)
def utc(t):
 x=datetime.fromisoformat(t)
 assert x.utcoffset() is not None
 return x.astimezone(timezone.utc)
def check(pairs):
 js=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(JSON.parse(process.argv[1]).map(([a,b])=>(Date.parse(a)-Date.parse(b))/60000)))',json.dumps(pairs)]))
 py=[(utc(a)-utc(b)).total_seconds()/60 for a,b in pairs]
 assert js==py
 return js
sources=["products/research/agri-open-dec29/briefs.json","products/services/beef-dec29/notice.json"]
rows=[]
for f in sources:
 raw=Path(f).read_bytes()
 for a in json.loads(raw)['results']:
  times=list(walk(json.loads(a['donnees'])))
  assert times
  for t in times: rows.append([a['idweb'],a['datelimitereponse'],t,utc(t).isoformat(),hashlib.sha256(raw).hexdigest()])
diff=check([r[1:3] for r in rows])
assert sorted(zip([r[0] for r in rows],diff))==sorted([('26-117953',60),('26-117675',0),('26-115751',0),('26-62899',120),('26-62899',120)])
pairs=[['2030-01-10T11:00:00Z','2030-01-10T12:00:00+01:00'],['2030-01-10T12:00:00Z','2030-01-10T12:00:00+01:00'],['2030-07-10T12:00:00Z','2030-07-10T12:00:00+02:00'],['2030-01-09T23:30:00Z','2030-01-10T00:30:00+01:00']]
assert check(pairs)==[0,60,120,0]
assert check([(a,b[:-6]+'Z') for a,b in pairs])==[-60,0,0,-60]
out=Path('products/services/offset-dec30/')
out.mkdir(parents=True,exist_ok=True)
out.joinpath('results.json').write_text(json.dumps(dict(inputs=sources,fields=['idweb','summary','detail','detail_utc','source_sha256','summary_minus_detail_minutes'],records=[r+[v] for r,v in zip(rows,diff)],fictional=pairs,correct=check(pairs),discard_offset=[-60,0,0,-60]),indent=2))
print([(r[0],r[3],v) for r,v in zip(rows,diff)],check(pairs))