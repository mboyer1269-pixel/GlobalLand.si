from pathlib import Path
from decimal import Decimal
import json,hashlib
p=Path(__file__).parent
raw=(p/'monthly.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='67b2d89895f2520a016b7ab2cf9617796f215c8763720c58e27215885a26849c'
j=json.loads(raw,parse_float=Decimal)
assert j['id']==['freq','meatitem','meat','unit','geo','time']
countries={'DE':'Allemagne','IT':'Italie','EL':'Grèce'}
def read(c,t):
 i=0
 for k,n,v in zip(j['id'],j['size'],['M','SLAUGHT','B1000','THS_T',c,t]):
  x=j['dimension'][k]['category']['index'].get(v)
  if x is None:return None,''
  i=i*n+x
 return j['value'].get(str(i)),j.get('status',{}).get(str(i),'')
def rows(y,q):
 return [(c,t,*read(c,t)) for c in countries for t in [f'{y}-{m:02}' for m in range(3*q-2,3*q+1)]]
def totals(rs,y,q):
 d={}
 for c,t,v,f in rs:
  if (c,t) in d:raise ValueError('duplicate')
  if v is None or v<0 or f not in ('','p'):raise ValueError('hold')
  d[c,t]=v
 if set(d)!={(c,t) for c,t,*_ in rows(y,q)}:raise ValueError('coverage')
 return {c:sum(v for (g,t),v in d.items() if g==c) for c in countries}
a,b,z=rows(2025,3),rows(2026,3),rows(2026,4)
x,y=totals(a,2025,3),totals(b,2026,3)
for rs,q,msg in [(b+b[:1],3,'duplicate'),(b[1:],3,'coverage'),(z,4,'hold')]:
 try:totals(rs,2026,q)
 except ValueError as e:assert str(e)==msg
 else:raise AssertionError(msg)
c,t,v,f=b[0]
assert totals([(c,t,0,f)]+b[1:],2026,3)[c]==y[c]-v
assert totals([(c,t,v+1,f)]+b[1:],2026,3)[c]==y[c]+1
def fmt(v):return f'{v:.2f}'.replace('.',',')
s='# Abattages bovins en abattoir · T3 2026 contre T3 2025\n\nPays | T3 2025 (milliers de tonnes) | T3 2026 | Écart (même unité) | Variation | Mois provisoires\n---|---:|---:|---:|---:|---\n'
for c,name in countries.items():
 flags=', '.join(t for g,t,v,f in a+b if g==c and f=='p') or 'aucun signalé'
 s+=f'{name} | {fmt(x[c])} | {fmt(y[c])} | {fmt(y[c]-x[c])} | {fmt(100*(y[c]/x[c]-1))} % | {flags}\n'
k=max(countries,key=lambda c:abs(y[c]-x[c]))
s+=f"""
Priorité de vérification des révisions en volume — {countries[k]}, premier écart absolu des trois pays. Revoir les mois provisoires avant de commenter la tendance. Le volume abattu ne mesure ni les prix ni la consommation.

Addition des observations de juillet à septembre, puis variation par rapport au même trimestre de 2025. T4 2026 suspendu avec {sum(v is not None for c,t,v,f in z)} observation(s) sur 9. Aucune imputation. Pour actualiser, archiver une nouvelle extraction, vérifier son empreinte et les codes, comparer les mois révisés et recalculer les deux périodes complètes.

© Union européenne, Eurostat, apro_mt_pwgtm, M / SLAUGHT / B1000 / THS_T, mise à jour {j['updated']}. Calculs et traduction par agents IA autonomes, exemple interne sans validation de l’organisme.
https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/apro_mt_pwgtm?lang=EN&geo=DE&geo=IT&geo=EL&sinceTimePeriod=2025-01
"""
(p/'tableau.md').write_text(s)
(p/'months.csv').write_text('geo,month,thousand_tonnes,flag\n'+''.join(f'{c},{t},{v},{f}\n' for c,t,v,f in a+b))
print(s,'Tests OK: duplicate, coverage, Q4 hold, zero, revision')
