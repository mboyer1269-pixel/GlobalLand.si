from pathlib import Path
import json,hashlib,re
p=Path('products/research/utility-bill-dec24')
raw=(p/'scope.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='70c173af43bc2cee51c682ef53812f7f867c282ecf8e1986329a876bd9faac6b'
rows={r['idweb']:r for r in json.loads(raw)['results']}
for k,r in rows.items():
 print(k,re.findall(r'.{0,28}factur.{0,40}',r['donnees'],re.I))
def notice(k):return json.loads(rows[k]['donnees'])['EFORMS']['ContractNotice']
a,b=map(notice,['26-117165','26-120173'])
c=b['ext:UBLExtensions']['ext:UBLExtension']['ext:ExtensionContent']['efext:EformsExtension']['efac:Changes']
assert c['efbc:ChangedNoticeIdentifier']==a['cbc:ID']['#text']+'-'+a['cbc:VersionID']
def lot(n):return next(l for l in n['cac:ProcurementProjectLot'] if l['cbc:ID']['#text']=='LOT-0002')
def visit(n):return lot(n)['cac:ProcurementProject']['cac:RealizedLocation']['cbc:Description']['#text'].split('Les visites des installations')[1].split('dans les conditions')[0]
def dates(s):return re.findall(r'\d{2}/\d{2}/2026',s)
change=c['efac:Change']['efbc:ChangeDescription']['#text']
assert 'lot 2' in change and dates(change)==['21/12/2026','14/12/2026']
assert dates(visit(a))==dates(visit(b))==['17/12/2026','10/12/2026']
def end(n):return lot(n)['cac:TenderingProcess']['cac:TenderSubmissionDeadlinePeriod']
assert end(a)==end(b)
out={'source_task':'TASK-179814064310','sources':[rows[k]['url_avis'] for k in ('26-117165','26-120173')],'previous':c['efbc:ChangedNoticeIdentifier'],'version':b['cbc:VersionID'],'lot':'LOT-0002','change':change,'lot_excerpt':'Les visites des installations'+visit(b),'end_raw':end(b),'decision':'Conflit interne. Suspendre le rappel de visite et conserver les deux sources.'}
(p/'lot2.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print((p/'lot2.json').read_text())