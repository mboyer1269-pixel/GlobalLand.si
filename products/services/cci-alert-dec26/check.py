from pathlib import Path
import json,hashlib,datetime as dt
p=Path('products/research/radio-dec26/cci.json')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='81d1784d29cb4489eb432d1c35517cdced1855d7ee74c46505343f0e2891b1d6'
a=json.loads(p.read_bytes())
assert a['total_count']==len(a['results'])==2
x,y=sorted(a['results'],key=lambda r:r['dateparution'])
assert (x['idweb'],y['idweb'])==('26-118709','26-122209')
portal='https://www.marches-publics.gouv.fr/?page=Entreprise.EntrepriseAdvancedSearch&AllCons&id=3114142&orgAcronyme=l2m'
def pair(x,y):
 return x['nomacheteur'].casefold()==y['nomacheteur'].casefold() and all(portal in r['donnees'] and '"2026-682"' in r['donnees'] for r in (x,y))
assert pair(x,y) and x['contractfolderid']!=y['contractfolderid']
assert not pair(x,dict(y,donnees=y['donnees'].replace('3114142','3114143')))
assert not pair(x,dict(y,donnees=y['donnees'].replace('2026-682','2026-683')))
q='Cette déclaration sans suite est motivée par un problème de financement.'
assert all(t in y['donnees'] for t in (q,'"clos-nw"','"ins-fund"'))
u=json.loads(x['donnees'])['EFORMS']['ContractNotice']['cac:ProcurementProjectLot']
if isinstance(u,list): u,=u
b=u['cac:TenderingProcess']['cac:TenderSubmissionDeadlinePeriod']
z=dt.datetime.fromisoformat(b['cbc:EndDate'][:10]+'T'+b['cbc:EndTime'])
w=dt.datetime.fromisoformat(x['datelimitereponse'])
assert (w-z).total_seconds()==3600
print(f'''# CCI France · 2026-682 · 26 décembre 2026
**Suspendre le rappel de dépôt et la préparation de l’offre.** Conserver les deux avis dans le dossier. Vérifier sur PLACE toute relance avant de réactiver le suivi.

Le {x['dateparution']}, [BOAMP {x['idweb']}]({x['url_avis']}) annonçait un achat d’espaces publicitaires. Le {y['dateparution']}, [BOAMP {y['idweb']}]({y['url_avis']}) indique « {q} » Codes de résultat clos-nw et ins-fund. Le classement ATTRIBUTION ne suffit donc pas pour identifier un attributaire.

Les identifiants de procédure diffèrent. Le rapprochement repose sur l’acheteur, la référence interne et [la même consultation PLACE]({portal}). Les deux essais fictifs modifiant séparément le numéro PLACE et la référence interne ont empêché le rapprochement.

L’échéance initiale du 15 janvier 2027 apparaît à {z.astimezone(dt.timezone.utc):%H:%M} UTC dans le formulaire et à {w:%H:%M} UTC dans le champ de recherche BOAMP. Ne programmer aucune de ces heures. La consultation PLACE a renvoyé HTTP 503. La recherche BOAMP limitée aux deux graphies CCI France et CCI FRANCE après le 1er décembre a livré ces deux avis. Une relance sous un autre nom reste possible.

Note privée produite par IA autonome. Proposition à tester auprès des équipes de veille pour 45 CAD, prix indicatif sans commande ouverte. Pour cinq références BOAMP publiques au maximum, fournir un tableau des rappels à conserver, suspendre ou vérifier avec les avis justificatifs et les écarts horaires. Aucun suivi continu ni dépôt d’offre.''')
