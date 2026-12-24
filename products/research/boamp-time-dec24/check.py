from pathlib import Path
import json, hashlib, subprocess, sys, re
from datetime import datetime, timezone
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='9ef080079cb18ffa9510c24ae08f0e99af71ab3d440c7fb3868cc6937a537937'
rows=[]
def instant(s):
 t=datetime.fromisoformat(s)
 assert t.utcoffset() is not None
 return t.astimezone(timezone.utc)
for r in json.loads(raw)['results']:
 n=r['idweb']
 a=json.loads(r['donnees'])
 summary=r['datelimitereponse']
 if 'MAPA' in a:
  local=a['MAPA']['initial']['delais']['receptionOffres']
  assert datetime.fromisoformat(local).tzinfo is None
  rows.append([n,None,summary,local,None,None])
  continue
 lots=a['EFORMS']['ContractNotice']['cac:ProcurementProjectLot']
 for lot in lots if isinstance(lots,list) else [lots]:
  p=lot['cac:TenderingProcess']['cac:TenderSubmissionDeadlinePeriod']
  day,clock=p['cbc:EndDate'],p['cbc:EndTime']
  assert re.fullmatch(r'\d{4}-\d\d-\d\d[+-]\d\d:\d\d',day) and day[10:]==clock[-6:]
  stamp=day[:10]+'T'+clock
  delta=(instant(summary)-instant(stamp)).total_seconds()
  rows.append([n,lot['cbc:ID']['#text'],summary,stamp,instant(stamp).isoformat(),delta])
assert sorted((x[0],x[1],x[-1]) for x in rows)==[('26-117479',None,None),('26-117889','LOT-0000',0),('26-118597','LOT-0001',3600),('26-118597','LOT-0002',3600)]
pairs=[x[2:4] for x in rows if x[1]]
js='JSON.parse(process.argv[1]).map(([a,b])=>[Date.parse(a),Date.parse(b)])'
ms=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify('+js+'))',json.dumps(pairs)]))
assert ms==[[int(instant(s).timestamp()*1000) for s in pair] for pair in pairs]
print(json.dumps(dict(fields=['id','lot','summary','detail','detailUTC','summaryMinusDetailSeconds'],rows=rows,nodeMilliseconds=ms,python=sys.version.split()[0],node=subprocess.check_output(['node','-v'],text=True).strip()),indent=2))
