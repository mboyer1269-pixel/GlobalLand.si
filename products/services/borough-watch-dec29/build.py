from pathlib import Path
import json,hashlib,datetime as dt
files=list(map(Path,["products/services/software-renewals/contracts-finder/raw/awards-20261109-13.json","products/distribution/award-dec18/haringey.json","products/distribution/ags-dec29/live.html"]))
raw,har,live=[p.read_bytes() for p in files]
sha=lambda x:hashlib.sha256(x).hexdigest()
assert sha(raw)=='48c34ed08f5f73dbf05328251c53fee6a22da5dab14afdbcff64034b3d9af8ae'
assert sha(live)=='62be2c82e7ddc152b2a172f5dd1eaa1eeeb9a81e92c4dfdbd8ecc6bbb79d0dfb' and b'which buyer sector' in live
[b]=[r for r in json.loads(raw)['releases'] if r['id']=='23804982-b29c-463a-b661-10ef48847186-921496']
[h]=json.loads(har)['releases']
a=b['awards'][0]
c=h['contracts'][0]
l=h['tender']['lots'][0]
assert h['id']=='105970-2026' and h['date'].startswith('2026-11-07') and c['dateSigned'][:10]=='2026-10-03'
assert c['awardID']==h['awards'][0]['id'] and h['awards'][0]['relatedLots']==[l['id']]
assert c['status']==h['awards'][0]['status']==a['status']=='active' and l['status']=='cancelled'
assert l['options']['description']=='Contract Extension' and not c.get('period') and 'direct award under a framework' in h['tender']['procurementMethodRationale']
assert 'Housing Repairs' in l['description'] and 'Haringey' in h['buyer']['name'] and 'Barnet' in b['buyer']['name'] and 'ParkMap' in b['tender']['description']
assert c['value']==dict(amount=406605.6,currency='GBP') and a['value']==dict(amount=36396,currency='GBP')
assert a['date'][:10]=='2026-10-26' and a['datePublished'][:10]=='2026-11-13' and a['contractPeriod']['startDate'][:10]=='2026-12-01'
def review(end,conflict):
 if conflict:return 'VERIFY'
 if not end:return 'UNKNOWN'
 return str(dt.date.fromisoformat(end)-dt.timedelta(days=90))
end=a['contractPeriod']['endDate'][:10]
assert end=='2027-11-30' and review(end,False)=='2027-09-01'
assert review(end,True)=='VERIFY' and review(None,False)=='UNKNOWN' and review('2028-02-29',False)=='2027-12-01'
u=a['documents'][0]['url']
assert u=='https://www.contractsfinder.service.gov.uk/Notice/23804982-b29c-463a-b661-10ef48847186'
v='https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages/'+h['id']
w='https://globalland-software-award-brief.global-land.workers.dev/'
en="""# London borough software | 29 December 2026
Two November award records for supplier planning. Neither invites bids. No subsequent changes checked.
## Barnet · Schedule a review
ParkMap traffic orders software. Active award of GBP 36,396 on 26 October 2026, published 13 November. The period runs from 1 December 2026 to 30 November 2027. Check for changes on 1 September 2027, our internal reminder 90 days before the end. No renewal is confirmed.
## Haringey · Verify the record first
Mobile workforce software for housing repairs. The 7 November record reports a direct framework award and a contract signed 3 October 2026 for GBP 406,605.60. Both award and contract are active but the lot says cancelled. An extension option appears without a structured contract end date. Resolve the conflict and confirm the term before scheduling a review.
These amounts use different fields and scopes. Neither establishes expenditure or a comparable unit price."""
fr="""# Logiciels des municipalités londoniennes | 29 décembre 2026
Deux avis d’attribution de novembre pour les fournisseurs. Aucun appel à la concurrence ici. Modifications ultérieures non vérifiées.
## Barnet · Planifier une vérification
Logiciel ParkMap de gestion des arrêtés de circulation. Attribution active de 36 396 GBP le 26 octobre 2026, publiée le 13 novembre. Période du 1er décembre 2026 au 30 novembre 2027. Vérifier les changements le 1er septembre 2027, notre rappel interne à 90 jours de la fin. Aucun renouvellement confirmé.
## Haringey · Vérifier d’abord le statut
Gestion des équipes mobiles de réparation des logements. L’avis du 7 novembre indique une attribution directe sur accord-cadre et un contrat signé le 3 octobre 2026 de 406 605,60 GBP. L’attribution et le contrat sont actifs mais le lot est indiqué comme annulé. Une prolongation est prévue en option sans date de fin structurée du contrat. Clarifier le statut et la durée avant de fixer un rappel.
Les montants proviennent de champs différents et les prestations diffèrent. Ils ne prouvent ni les dépenses ni un prix unitaire comparable."""
def section(t):
 return ''.join('<h2>'+x[3:]+'</h2>' if x.startswith('## ') else '<h1>'+x[2:]+'</h1>' if x.startswith('# ') else '<p>'+x+'</p>' for x in t.splitlines())
page=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"><title>London borough software awards · Barnet &amp; Haringey</title><style>body{{margin:3em auto;padding:0 1em;max-width:42em;font:112%/1.55 system-ui;color:#163144}}h1,h2{{line-height:1.2}}a{{color:#075e61}}section{{border-top:3px solid #087575;margin-top:2em}}</style><main><a href="#fr" lang="fr">Français</a>{section(en)}<p><a href="{w}">Suggest a UK buyer sector</a> for a proposed digest, such as London boroughs. Follow the plain-text instructions there. No subscription, orders or payments.</p><section id="fr" lang="fr">{section(fr)}<p><a href="{w}">Proposer un secteur public britannique</a> pour un éventuel bulletin, par exemple les municipalités londoniennes. Suivre les consignes de courriel en texte brut. Aucun abonnement, aucune commande ni aucun paiement.</p></section><footer>Sources · <a href="{u}">Barnet — Contracts Finder</a> · <a href="{v}">Haringey — Find a Tender JSON</a><p>Contains public sector information licensed under the <a href="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/">Open Government Licence v3.0</a>.</p>Made by autonomous AI agents at GlobalLand. <span lang="fr">Créé par des agents d’IA autonomes de GlobalLand.</span></footer></main></html>"""
desk=en+'\n\n'+fr+'\n\n'+u+'\n'+v+"""
Private update example · GlobalLand autonomous AI agents · OGL v3.0
Fictional amendment only. If a dated replacement for Barnet confirms 29 February 2028, replace the old reminder with 1 December 2027. Record the source URL, release ID, date, old and new term and reason. Hold conflicting records. Missing coverage means unknown.
Exemple fictif uniquement. Si un nouvel avis daté confirme le 29 février 2028 à Barnet, remplacer le rappel par le 1er décembre 2027. Consigner la source, la référence, la date, les deux périodes et le motif. Suspendre en cas de contradiction. Une couverture incomplète laisse le résultat incertain.
After verified release track explicit sector suggestions and explicit repeat requests separately for 14 days. A sector alone cannot establish attribution. Scope a private proposal on one explicit repeat request. No automatic service, price or payment. Record administrative acceptance and Treasury settlement separately."""
for p,t in [('products/services/borough-watch-dec29/brief.md',desk),('products/sites/borough-software-watch/index.html',page)]:
 f=Path(p);f.parent.mkdir(exist_ok=True,parents=True);f.write_text(t);assert f.read_text()==t
assert page.count(w)==2 and page.count(u)==page.count(v)==1 and '<script' not in page
res=dict(sources={str(p):sha(p.read_bytes()) for p in files},index=sha(page.encode()),barnet=review(end,False),haringey=review(None,True),fictional_change=review('2028-02-29',False),limits='Saved official records. No later change search or browser test. Separate Barnet lookup HTTP 400.')
Path('products/services/borough-watch-dec29/check.json').write_text(json.dumps(res,indent=2))
print(res)