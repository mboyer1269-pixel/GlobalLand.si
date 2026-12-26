from pathlib import Path
import json,sys,hashlib,subprocess,tempfile,datetime as dt
files=list(map(Path,["products/research/radio-dec26/cci.json","products/research/radio-dec26/cnsa-folder.json","products/services/parser-parity/demo.py","products/services/parser-parity/demo.js"]))
scope={'__file__':str(files[2])}
exec(files[2].read_text().split('cf=pathlib.Path(')[0],scope)
rows=[]
for src in files[:2]:
 for r in json.loads(src.read_bytes())['results']:
  if r['idweb']=='26-122209':
   assert r['datelimitereponse'] is None
   continue
  lots=json.loads(r['donnees'])['EFORMS']['ContractNotice']['cac:ProcurementProjectLot']
  for lot in lots if isinstance(lots,list) else [lots]:
   p=lot['cac:TenderingProcess']['cac:TenderSubmissionDeadlinePeriod']
   d,t=p['cbc:EndDate'],p['cbc:EndTime']
   assert d[10:]==t[-6:]=='+01:00' and t=='12:00:00.000+01:00'
   a,b=r['datelimitereponse'],d[:10]+'T'+t
   c=d[:10]+'T11:00:00Z'
   cases=[a,b,c,b.replace('.000',''),d[:10]+'T12:00:00Z']
   with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'cases.json'
    path.write_text(json.dumps(cases))
    data=json.loads(subprocess.check_output(['node',str(files[3]),str(path)]))
   for i,j in enumerate(data['results']):
    s=j['input']
    assert s==cases[i]
    j.update(py_raw=scope['py_raw'](s),py_strict=scope['py_strict'](s))
    expected=cases[4] if i in (0,4) else c
    assert j['py_raw']==j['js_raw_new_Date']==expected
    assert j['py_strict']==j['js_strict_app']==(None if i==1 else expected)
   delta=(dt.datetime.fromisoformat(a)-dt.datetime.fromisoformat(b)).total_seconds()
   assert delta==3600
   rows.append(dict(notice=r['idweb'],day=d,clock=t,summary_minus_lot_seconds=delta,results=data['results']))
assert sorted(x['notice'] for x in rows)==['26-115569','26-117418','26-118709']
out=dict(python=sys.version.split()[0],node=data['node'],sha256={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},observations=rows)
base=Path(__file__).parent
(base/'results.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['python'],out['node'],[x['notice'] for x in rows],rows[0])
