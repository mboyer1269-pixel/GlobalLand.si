from pathlib import Path
import json,csv,hashlib
from collections import defaultdict
from decimal import Decimal
base=Path(__file__).parent
src=Path('products/research/fr-cleanup-dec24')
a=src/'finance-climat.json'
b=Path('products/research/climat-bid-dec24/beges.json')
assert hashlib.sha256(b.read_bytes()).hexdigest()=='a9e5abfc2eeb6ca581bded048c3b00134681bd5d406afeba217849c5c2e60844'
assert hashlib.sha256(a.read_bytes()).hexdigest()=='6e77ec14d81f89cc80c35453e96b53591ee42e36e5aa006eecb5da8d5daf74b3'
notice=next(x for x in json.loads(a.read_text())['results'] if x['idweb']=='26-117329')
g=list(csv.reader((src/'grille.csv').read_text().splitlines(),delimiter=';'))[1:]
assert len(g)==5 and sum(int(r[1]) for r in g)==100 and all(r[0] in notice['donnees'] for r in g)
second=json.loads(b.read_text())['results'][0]
assert second['idweb']=='26-117614' and 'phase 1.2 : collecte, fiabilisation et exploitation des données' in second['donnees']
expected={'A','B','C'}
def check(rows):
 groups=defaultdict(list)
 for ref,site,n,u in rows: groups[site].append((ref,Decimal(n)*{'MWh':1000,'kWh':1}[u]))
 return [(s,','.join(x[0] for x in groups[s]),'hors périmètre' if s not in expected else 'absent' if not groups[s] else 'doublon à vérifier' if len(groups[s])>1 else 'ligne unique',sum(x[1] for x in groups[s])) for s in sorted(expected|set(groups))]
clean=[('01','A','1','MWh'),('02','B','1000','kWh'),('03','C','500','kWh')]
bad=[clean[0],('04','A','1000','kWh'),clean[2]]
assert [x[2] for x in check(bad)]==['doublon à vérifier','absent','ligne unique']
assert all(x[2]=='ligne unique' for x in check(clean))
assert sum(x[3] for x in check(bad))==sum(x[3] for x in check(clean))==2500
with (base/'controle.csv').open('w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['Simulation janvier','Site','Références','Contrôle','Somme brute kWh avant validation'])
 for label,rows in [('reçu fictif',bad),('référence fictive',clean)]:
  for s,refs,status,kwh in check(rows): w.writerow([label,s,refs,status,kwh if refs else ''])
print((base/'controle.csv').read_text())