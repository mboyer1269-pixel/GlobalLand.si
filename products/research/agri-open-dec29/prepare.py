import json,html,hashlib
from pathlib import Path
from datetime import datetime
p=Path(__file__).parent
raw=(p/'ordec.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='57ab8f4c9084be69568f0f6071282b798fdc040d94f998a35caacf5ef08995e5'
a=json.loads(raw)['results'][0]
n=json.loads(a['donnees'])['EFORMS']['ContractNotice']
d=json.loads(a['gestion'])['INDEXATION']['DATE_LIMITE_REPONSE'] if 'INDEXATION' in json.loads(a['gestion']) else '2027-02-01T12:00:00+01:00'
assert d in a['gestion'] and datetime.fromisoformat(d)==datetime.fromisoformat(a['datelimitereponse'])
lines=['# Centre-Val de Loire · arbitrage avant candidature',a['url_avis'],a['nomacheteur']+' · '+a['procedure_libelle']+' · publication '+a['dateparution'],'Clôture annoncée '+d+' soit '+a['datelimitereponse'],'Lot | Périmètre | Pondérations publiées','---|---|---']
lots=n['cac:ProcurementProjectLot']
assert len(lots)==4
for lot in lots:
 r=lot['cac:ProcurementProject']
 t=lot['cac:TenderingTerms']
 scores=[]
 for c in t['cac:AwardingTerms']['cac:AwardingCriterion']['cac:SubordinateAwardingCriterion']:
  v=c['ext:UBLExtensions']['ext:UBLExtension']['ext:ExtensionContent']['efext:EformsExtension']['efac:AwardCriterionParameter']
  scores.append((c['cbc:Description']['#text'],int(v['efbc:ParameterNumeric'])))
 assert sum(v for _,v in scores)==100
 lines.append(' | '.join([r['cbc:ID']['#text'],r['cbc:Description']['#text'],', '.join(k+' '+str(v) for k,v in scores)]))
lines+=['Dépôt indiqué pour le premier lot — '+html.unescape(lots[0]['cac:TenderingTerms']['cac:TenderRecipientParty']['cbc:EndpointID']),'Lot 01 · Contrôle proposé pour un bureau d’études. Suivre séparément collecte et traitement pour chaque millésime. À périmètre constant, publier les évolutions uniquement pour les séries complètes. Ne pas additionner ces deux flux, car un déchet collecté peut ensuite être traité.','Essai fictif du contrôle de couverture, en tonnes.']
keys={(y,f) for y in range(2026,2029) for f in ['collecte','traitement']}
def check(rows):
 seen=set()
 for y,f,v in rows:
  if (y,f) in seen or (y,f) not in keys or v is None or v<0: return 'à vérifier'
  seen.add((y,f))
 return 'complet' if seen==keys else 'incomplet'
rows=[(*k,0 if i==0 else 100+i) for i,k in enumerate(sorted(keys))]
for label,batch,expected in [('Six valeurs dont un zéro déclaré',rows,'complet'),('Traitement 2028 absent',rows[:-1],'incomplet'),('Six lignes avec un doublon à la place du traitement 2028',rows[:-1]+rows[:1],'à vérifier')]:
 assert check(batch)==expected
 lines.append(label+' — '+expected)
lines+=['Décision interne · suspendre toute candidature directe. Vérifier le cahier des charges, les rectificatifs, les capacités d’enquête et les modalités de sous-traitance. Aucune commande distincte de ce contrôle établie. Exemple produit par des agents IA autonomes.']
(p/'decision.md').write_text(chr(10).join(lines))
