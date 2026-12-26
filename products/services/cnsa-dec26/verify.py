from pathlib import Path
import hashlib,json,datetime as dt
src=Path('products/research/radio-dec26/cnsa-folder.json')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='1ba7b05286ceeb5c58d8b8d8d85740796798ad99d31e9b9764dfe1d690dacdcc'
data=json.loads(src.read_text())
rs=data['results']
assert data['total_count']==len(rs)==2
assert [r['idweb'] for r in rs]==['26-117418','26-115569']
def flat(o,p=''):
 if isinstance(o,dict):
  for k,v in o.items():yield from flat(v,p+'/'+k)
 elif isinstance(o,list):
  for i,v in enumerate(o):yield from flat(v,p+'/'+str(i))
 else:yield p,o
a,b=[dict(flat(json.loads(r['donnees'])['EFORMS']['ContractNotice'])) for r in rs]

def field(d,s):
 v=[x for k,x in d.items() if k.endswith(s)]
 assert len(v)==1,(s,len(v))
 return v[0]
def match(new,old,links):
 return links==['26-115569'] and field(new,'/efbc:ChangedNoticeIdentifier')==old['/cbc:ID/#text']+'-'+old['/cbc:VersionID'] and new['/cbc:ContractFolderID']==old['/cbc:ContractFolderID'] and new['/cac:ProcurementProject/cbc:ID']==old['/cac:ProcurementProject/cbc:ID']
links=rs[0]['annonce_lie']
assert match(a,b,links) and not match(a,b,[]) and not match(a,{**b,'/cbc:VersionID':'00'},links)
assert field(a,'/efbc:ProcurementDocumentsChangeIndicator')=='false'
assert a['/cac:ProcurementProject/cbc:ID']=='AOO-402-DIPCOM'
for d,r in zip((a,b),rs):
 assert field(d,'/cbc:EndpointID')=='https://www.marches-publics.gouv.fr/entreprise/consultation/3081644?orgAcronyme=h8j'
 t=dt.datetime.fromisoformat(field(d,'/cac:TenderSubmissionDeadlinePeriod/cbc:EndDate')[:10]+'T'+field(d,'/cac:TenderSubmissionDeadlinePeriod/cbc:EndTime'))
 assert t.astimezone(dt.timezone.utc).isoformat()=='2027-01-06T11:00:00+00:00'
 assert (dt.datetime.fromisoformat(r['datelimitereponse'])-t).total_seconds()==3600
diff={k:[b.get(k),a.get(k)] for k in sorted(set(a)|set(b)) if b.get(k)!=a.get(k)}
print(json.dumps(dict(source='https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/records?where=contractfolderid%3D%225724c78b-57c0-46b0-a5fd-56b14612874d%22&order_by=dateparution%20desc&limit=20',linked=True,negative_controls=2,form_utc=t.astimezone(dt.timezone.utc).isoformat(),index_utc=r['datelimitereponse'],changes=diff),ensure_ascii=False,indent=2))
