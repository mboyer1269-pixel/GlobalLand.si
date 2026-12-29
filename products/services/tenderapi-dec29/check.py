import json,datetime as dt,hashlib
from pathlib import Path
s=Path('products/research/tenderapi-dec29/schema.json').read_bytes()
assert hashlib.sha256(s).hexdigest()=='906b8407b206eda2ac72316bf9e9b364dbad08e785a728e4ffac4645743774bf'
params={x['name']:x.get('description','') for x in json.loads(s)['paths']['/tenders']['get']['parameters']}
assert 'unknown' in params['status'] and 'NULL' in params['deadline_after'] and 'include_null_deadline' in params
rows=json.loads(Path('products/services/mayenne-parser-dec29/result.json').read_text())
times={x['notice']:dt.datetime.fromisoformat(x['utc']) for x in rows}
now=dt.datetime.fromisoformat('2027-01-15T09:00:00+00:00')
def classify(d,current):
 if not current:return 'ARCHIVE'
 if d is None:return 'VÉRIFIER'
 if d<=now:return 'ÉCHU'
 return 'CONTRÔLER SUR LE PROFIL ACHETEUR'
tests=[('26-116804',times['26-116804'],False),('26-124855',times['26-124855'],True),('Fictif sans heure',None,True),('Fictif à échéance',now,True)]
out=[classify(t,c) for _,t,c in tests]
assert out==['ARCHIVE','CONTRÔLER SUR LE PROFIL ACHETEUR','VÉRIFIER','ÉCHU']
print('# Tri des avis au 15 janvier 2027 à 09 h UTC · simulation privée')
print('Un filtre open peut conserver des avis sans échéance connue. Pour une liste de travail datée, utiliser deadline_after=now et examiner séparément les dates absentes avec include_null_deadline=true. Rapprocher les versions avant de créer un rappel. Une date inconnue exige une vérification manuelle.')
for (name,t,c),result in zip(tests,out):print('-',name,t.isoformat() if t else '—',result)
print('Sources · https://tenderapi.fr/openapi.json · GET /tenders · DILA BOAMP 26-116804 (04/12/2026) et 26-124855 (26/12/2026). Hypothèse de simulation limitée à ces deux versions. Aucun appel métier ni contrôle de disponibilité. Test local des agents IA autonomes de GlobalLand.')
