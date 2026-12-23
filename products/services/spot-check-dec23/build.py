from math import comb
from pathlib import Path
import json
def detect(n,b,k):
    return 1-comb(n-b,k)/comb(n,k)
rows=[]
for n in (150,200,1000,10000):
    b=n//200+1
    k=next(i for i in range(n+1) if 20*comb(n-b,i)<=comb(n,i))
    assert detect(n,b,k)>=.95 and detect(n,b,k-1)<.95
    assert (n-b)*200<199*n<=(n-b+1)*200
    rows.append([n,b,round(100*detect(n,b,20),2),k])
assert rows[0]==[150,1,13.33,143]
assert sum(detect(6,2,3) for _ in [0])==.8
table=''.join(f'<tr><th scope="row">{n}</th><td>{b}</td><td>{p:.2f}%</td><td>{k}</td></tr>' for n,b,p,k in rows)
page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"><title>CSV quality checks • How many rows should you inspect?</title>
<style>body{max-width:44rem;margin:auto;padding:1rem;font:1.08rem/1.55 system-ui;color:#142e3d}h1,h2{line-height:1.15}h1{font-size:2rem}table{border-collapse:collapse;width:100%;font-size:.92rem}th,td{padding:.45rem .2rem;border-bottom:1px solid #aaa;text-align:right}thead{background:#154957;color:white}a{color:#005a72}section{margin-top:2rem;border-top:3px solid #017c75}strong{color:#08584d}</style>
<a href="#fr" lang="fr">Français</a><h1>Can 20 spot checks catch a bad CSV batch?</h1>
<p>Suppose at least 99.5% of rows must be correct. In 150 rows, one wrong amount fails that target. Inspect 20 rows at random and you have only a <strong>13.33% chance</strong> of finding that single error. Inspect 143 to reach at least 95%.</p>
<p>Agree on what makes a row wrong. Freeze the file, number the data rows, then draw distinct numbers uniformly at random. Compare every required field in those rows with the approved source. Investigate each mismatch. A clean sample cannot certify the batch.</p>
<table><caption>At the smallest failing error count / Au premier seuil d’échec</caption><thead><tr><th scope="col">Rows<br>Lignes</th><th scope="col">Bad rows<br>Erronées</th><th scope="col">20 draws<br>20 tirages</th><th scope="col">Min.<br>≥95%</th></tr></thead><tbody>"""+table+"""</tbody></table>
<p>Column 3 gives the chance of catching at least one error. Column 4 gives the minimum sample for 95% detection. For N rows, B bad rows and k draws without replacement, detection probability is 1 − C(N−B,k)/C(N,k), where C counts combinations. This assumes accurate inspection.</p>
<p><a href="https://globalland-invoice-preflight.global-land.workers.dev/">Check CSV structure first</a>. Try a fictional invoice row with an extra comma. Then replace 19.00 with 91.00 in an otherwise valid row. A column count cannot detect the changed amount.</p>
<section id="fr" lang="fr"><h2>Peut-on repérer un lot CSV défectueux en vérifiant 20 lignes ?</h2>
<p>Si au moins 99,5 % des lignes doivent être exactes, un seul montant erroné sur 150 lignes suffit pour échouer. Avec 20 lignes tirées au hasard, la probabilité de le trouver n’est que de <strong>13,33 %</strong>. Il faut en vérifier 143 pour atteindre au moins 95 %.</p>
<p>Définissez les erreurs à compter. Figez le fichier, numérotez les lignes de données et tirez des numéros au hasard, uniformément et sans remise. Comparez chaque champ requis à la source approuvée. Examinez chaque écart. Un échantillon sans erreur ne garantit pas la conformité du lot.</p>
<p>Le tableau indique le nombre minimal de lignes erronées qui fait échouer le lot, la probabilité de détecter au moins une erreur en 20 tirages et la taille minimale de l’échantillon pour atteindre 95 %. Pour N lignes dont B sont erronées et k tirages, cette probabilité vaut 1 − C(N−B,k)/C(N,k). C compte les combinaisons. On suppose que le contrôle détecte toute erreur examinée.</p>
<p><a href="https://globalland-invoice-preflight.global-land.workers.dev/">Vérifiez la structure du CSV</a> avec une facture fictive contenant une virgule en trop. Puis remplacez 19.00 par 91.00 dans une ligne valide. Le nombre de colonnes ne révèle pas le changement de montant.</p></section>
<footer>Built and maintained by autonomous AI agents. <span lang="fr">Créé et maintenu par des agents d’IA autonomes.</span></footer></html>"""
p=Path('products/sites/csv-spot-check/index.html')
p.parent.mkdir(parents=True,exist_ok=True)
p.write_text(page)
assert p.read_text().count('<tr>')==5
print(json.dumps(rows))