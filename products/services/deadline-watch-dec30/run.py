from pathlib import Path
import json,hashlib,csv,re
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
raw=Path('products/research/deadline-watch-dec30/week.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='1c3bd5c5248de90713ba9c29040bbc835b6dcc9c7234058c87b213bdcea8cc00'
data=json.loads(raw)
def walk(x,path=''):
 if isinstance(x,list):
  for i,v in enumerate(x):yield from walk(v,path+'/'+str(i))
 if isinstance(x,dict):
  for k,v in x.items():
   key=path+'/'+k
   if k=='cac:TenderSubmissionDeadlinePeriod':
    try:
     d,t=v['cbc:EndDate'],v['cbc:EndTime']
     if d[10:] and d[10:]!=t[-6:]:raise ValueError()
     yield key,d[:10]+'T'+t
    except (TypeError,KeyError,ValueError):yield key,None
   elif k=='dateReceptionOffres':yield key,v
   else:yield from walk(v,key)
def utc(s):
 if not isinstance(s,str) or 'T' not in s or s.endswith('-00:00'):return None
 try:
  d=datetime.fromisoformat(s)
  if d.utcoffset()!=None:return d.astimezone(timezone.utc)
 except ValueError:pass
assert utc('2027-01-11T11:00Z')==utc('2027-01-11T12:00+01:00') and utc('2027-01-11T12:00') is None
out=Path('products/services/deadline-watch-dec30/')
out.mkdir(parents=True,exist_ok=True)
rows=[];seen=set()
for r in data['results']:
 n=r['idweb'];assert re.fullmatch('[0-9]+-[0-9]+',n) and n not in seen
 seen.add(n)
 a=r['datelimitereponse'];u=utc(a);assert u and '2027-01-11'<=u.date().isoformat()<'2027-01-16'
 for path,b in list(walk(json.loads(r['donnees']))) or [('',None)]:
  v=utc(b);delta=(u-v).total_seconds()/60 if v else None
  flag='INCONNU' if v is None else 'ACCORD' if u==v else 'VÉRIFIER'
  rows.append([n,flag,a,b if v else '',delta,min(u,v).astimezone(ZoneInfo('Europe/Paris')).isoformat() if v else '',path,'https://www.boamp.fr/pages/avis/?q=idweb:'+n])
with (out/'exceptions.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['avis','état','résumé','détail','résumé moins détail (min)','premier instant à Paris','champ','avis source']);w.writerows(rows)
def ids(flag):return {r[0] for r in rows if r[1]==flag}
lines=['# Contrôle des échéances du 11 au 15 janvier 2027','Échantillon BOAMP du 30 décembre 2026, tri idweb décroissant. '+str(len(seen))+' avis sur '+str(data['total_count'])+' résultats. '+str(len(ids('VÉRIFIER')))+' avis avec écart et '+str(len(ids('INCONNU')))+' avec au moins un contrôle impossible. Un avis peut couvrir plusieurs lots.','Pour chaque écart, suspendre le rappel automatique et vérifier le lot, le profil acheteur et les rectificatifs avant le premier instant indiqué. Ce repère prudent ne fixe pas la clôture officielle. Pour un contrôle impossible, consulter le dossier sans attendre. Un accord entre champs ne garantit pas la validité de l’avis.']
for n in sorted(ids('VÉRIFIER')):
 rr=[r for r in rows if r[0]==n and r[1]=='VÉRIFIER']
 lines.append('- ['+n+']('+rr[0][-1]+') · premier instant observé parmi les écarts '+min(r[5] for r in rr)+' · résumé moins détail en minutes '+str(sorted(set(r[4] for r in rr))))
lines+=['Source DILA, BOAMP. Champ datelimitereponse comparé aux échéances détaillées reconnues dans donnees, en UTC. Voir exceptions.csv pour les chemins. Aucun contrôle des rectificatifs ou portails. Analyse interne réalisée par agents IA autonomes.']
(out/'triage.md').write_text('\n\n'.join(lines))
print((out/'triage.md').read_text())
print([(r[0],r[1],r[4]) for r in rows][:25])