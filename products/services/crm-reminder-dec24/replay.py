import json,csv,hashlib
from pathlib import Path
from datetime import datetime
p=Path('products/services/crm-reminder-dec24')
def read(path,digest=None):
 b=Path(path).read_bytes()
 if digest: assert hashlib.sha256(b).hexdigest()==digest
 return json.loads(b)
src={x['idweb']:json.loads(x['donnees']) for x in read('products/research/collections-dec24/briefs.json','9ef080079cb18ffa9510c24ae08f0e99af71ab3d440c7fb3868cc6937a537937')['results']}
rows=read('products/research/boamp-time-dec24/report.json')['rows']
crm={n:s for n,l,s,*_ in rows}
out=[]
for n,l,s,t,u,expected in rows:
 v=src[n].get('EFORMS',{}).get('ContractNotice',{}).get('cbc:VersionID','inconnue')
 a,b=map(datetime.fromisoformat,[crm[n],t])
 delta=int((a-b).total_seconds()) if a.utcoffset()!=None and b.utcoffset()!=None else None
 assert delta==expected
 out.append([n,v,l or 'non indiqué',s,t,delta if delta!=None else '', 'suspendre (fuseau absent)' if delta==None else 'suspendre (écart)' if delta else 'instants concordants','non démontrée' if l else 'indéterminée'])
assert len(crm)==3 and len(out)==4 and [r[5] for r in out].count(3600)==2
assert {r[2] for r in out if r[0]=='26-118597'}=={'LOT-0001','LOT-0002'}
for name,head,data in [('crm-fictif','avis;horodatage',crm.items()),('recette','avis;version source;lot source;résumé repris dans le CRM fictif;détail;écart en secondes;contrôle;couverture du lot',out)]:
 with (p/(name+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split(';'));w.writerows(data)
print((p/'recette.csv').read_text())