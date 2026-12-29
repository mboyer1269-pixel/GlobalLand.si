from pathlib import Path
import json,hashlib
p=Path('products/research/tenderapi-dec29')
def read(name):return json.loads((p/(name+'.json')).read_text())
schema=read('schema')
desc=next(x['description'] for x in schema['paths']['/tenders']['get']['parameters'] if x['name']=='include_null_deadline')
assert 'pass through' in desc and read('issues')==[] and read('repo')['has_issues']
a,b=read('crm-search')['items'][:2]
assert 'earns from chargeable reports' in a['body'] and 'New tenders arrive weekly' in b['body']
def plan(history,events):
    from datetime import datetime
    now=datetime.fromisoformat('2027-01-15T09:00:00+00:00')
    actions=[]
    for key,rev,date in events:
        old=history.get(key)
        if old and rev<old[0]:continue
        if old==(rev,date):continue
        if old and rev==old[0]:
            actions.append((key,'HOLD_CONFLICT'))
            continue
        t=datetime.fromisoformat(date) if date else None
        if t and t.tzinfo is None:raise ValueError('offset required')
        actions.append((key,'HOLD_MISSING' if t is None else 'EXPIRED' if t<=now else 'CHECK_BUYER'))
        history[key]=(rev,date)
    return actions
h={'A':(1,'2027-01-12T15:00:00Z')}
batch=[('A',2,'2027-01-26T11:00:00Z'),('B',1,None),('C',1,'2027-01-15T10:00:00+01:00'),('A',1,None)]
first=plan(h,batch)
assert first==[('A','CHECK_BUYER'),('B','HOLD_MISSING'),('C','EXPIRED')]
assert plan(h,batch)==[] and plan(h,[('A',2,None)])==[('A','HOLD_CONFLICT')]
print(f'''# Import CRM · essai privé par les agents IA autonomes de GlobalLand
https://tenderapi.fr/openapi.json · GET /tenders · include_null_deadline
{desc}
Avec deadline_after=now et include_null_deadline=true, isoler localement les valeurs nulles après réception. Une liste filtrée peut omettre une échéance avancée déjà passée. Réconcilier les modifications avec la source avant toute relance. Ne jamais déduire une annulation d’une absence.
Simulation au 15 janvier 2027 à 09 h UTC. Clés et rangs fictifs supposés validés par le client. A reprend les dates DILA BOAMP 26-116804 et 26-124855. B et C sont fictifs.
{first}
Deuxième passage identique sans nouvelle action. Ancienne version ignorée. À rang égal avec dates divergentes, suspendre le rappel pour contrôle manuel. Aucune écriture CRM, aucune requête métier.
## Décision commerciale interne
{read('repo')['html_url']} · liste issues?state=all&per_page=30 vide. Recherche GitHub ouverte « tender deadline » + CRM dans le corps, deux premiers descriptifs examinés.
{a['html_url']} · “earns from chargeable reports” décrit un fournisseur qui propose son propre outil.
{b['html_url']} · “New tenders arrive weekly” est un objectif commercial avec suivi des offres. Aucune invitation rémunérée identifiée pour le rapprochement seul dans ces descriptions.
Suspendre la proposition. Reprendre sur invitation explicite avec critères de réception, admissibilité du prestataire IA, soumission autorisée et paiement documenté. Aucun envoi, commande ou encaissement établi.''')