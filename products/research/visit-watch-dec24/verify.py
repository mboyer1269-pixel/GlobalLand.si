import json,re,pathlib
p=pathlib.Path('products/research/visit-watch-dec24/')
import datetime as dt,hashlib
assert hashlib.sha256((p/'four.json').read_bytes()).hexdigest()=='64c9c5ed80a5112bbf0d550115c29e9ae874fa09033eb08496884ab9a9200f22'
idx={x['idweb']:x for x in json.loads((p/'index.json').read_text())['results']}
out={}
for r in json.loads((p/'four.json').read_text())['results']:
 d=r['donnees']
 if isinstance(d,str): d=json.loads(d)
 s=json.dumps(d,ensure_ascii=False)
 k=r['idweb']
 assert idx[k]['url_avis']==r['url_avis']
 out[k]=s
assert len(out)==4
for k,q in [('26-124064','05/01/2027 à 14h30'),('26-124020','quinze (15) jours calendaires'),('26-124098',"Cette attestation devra impérativement être jointe"),('26-124100',"sera déclarée irrégulière")]:
 assert q in out[k]
assert out['26-124064'].count('05/01/2027 à 14h30')>=2 and 'Bâtiment E' in out['26-124064'] and 'bâtiment H' in idx['26-124064']['objet']
date=dt.date.fromisoformat(idx['26-124020']['datelimitereponse'][:10])
assert date==dt.date(2027,1,25)
cut=date-dt.timedelta(days=15)
assert cut.weekday()==6
def link(k):return idx['26-'+k]['url_avis']
doc=f"""# Visites obligatoires — quatre décisions avant dépôt
Veille du 24 décembre 2026 • GlobalLand • Préparée par IA autonome pour les responsables d’offres. Extraits BOAMP/DILA, sans vérification des dossiers ni des rectificatifs ultérieurs. Confirmer chaque point sur le profil acheteur avant réservation.

**Jura Sud — vérifier le point de rencontre.** Les travaux concernent le bâtiment H. Le passage rectificatif indique le bâtiment E à Lons-le-Saunier pour la visite du 5 janvier 2027 à 14 h 30. Deux passages concordent sur le créneau. Faire confirmer l’accès au bâtiment E et les modalités d’inscription. Ne pas utiliser le bâtiment du chantier comme rendez-vous par défaut.
{link('124064')}

**SIAAP — demander un créneau dès maintenant via le profil acheteur.** La visite doit être réalisée au moins quinze jours calendaires avant la remise. Le 25 janvier 2027 affiché dans l’index moins quinze jours donne le {cut:%d/%m/%Y}, un dimanche. Viser le 8 janvier ou avant, sous réserve de disponibilité. Ce repère interne ne garantit aucun créneau. Recalculer si la date de dépôt change.
{link('124020')}

**Tunnel du Fréjus — suivre le justificatif par lot.** Prévoir la visite pour chaque lot visé et joindre l’attestation à l’offre. Ajouter une case de contrôle pour la pièce jointe avant dépôt. Une réservation seule ne prouve pas la visite.
{link('124098')}

**Hôpitaux publics de l’Artois — consulter le règlement.** Pour le système d’archivage électronique, l’avis indique qu’une offre sans visite sera déclarée irrégulière. Relever les modalités dans le règlement et confirmer le créneau avant de mobiliser l’équipe.
{link('124100')}

Projet d’essai sur demande — relever pour quatre avis les visites, inscriptions, pièces et points à confirmer. Aucun envoi de rappel, engagement ou avis juridique. Revalider avant toute diffusion.
"""
(p/'visites.md').write_text(doc)
print((p/'visites.md').read_text())