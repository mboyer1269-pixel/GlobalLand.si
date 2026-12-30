from pathlib import Path
import csv,json,subprocess,sys,tempfile,hashlib
root=Path('products/sites/shopify-catalogue-example')
cli=root/'transform.py'
assert cli.read_bytes()==Path('products/research/catalogue-size-dec30/served.py').read_bytes()
assert hashlib.sha256(cli.read_bytes()).hexdigest()=='ab5a7018ece8b84c442492289fb252cedb2189085042d4d9084afb21947c539e'
def run(folder,limit):
 folder.mkdir(exist_ok=True)
 report=folder/'report.json'
 subprocess.run([sys.executable,str(cli),'--variants',str(root/'fixtures/before-variants.csv'),'--images',str(root/'fixtures/before-images.csv'),'--out',str(folder/'catalogue.csv'),'--report',str(report),'--max-rows-per-file',str(limit)],check=True,capture_output=True)
 result=json.loads(report.read_text())
 assert result['ok']
 files=[Path(f) for f in result['files']]
 def rows(paths):
  return [r for p in paths for r in csv.DictReader(p.open(newline=''))]
 current=rows(files)
 allfiles=sorted(folder.glob('catalogue-part*.csv'))
 combined=rows(allfiles)
 assert current==list(csv.DictReader((root/'fixtures/after-shopify.csv').open(newline='')))
 return dict(target=limit,current=[p.name for p in files],counts=[len(rows([p])) for p in files],extra=[p.name for p in allfiles if p not in files],folder_rows=len(combined),current_rows=len(current),repeated_skus=sorted({r['SKU'] for r in combined if r['SKU'] and sum(x['SKU']==r['SKU'] for x in combined)>1}))
with tempfile.TemporaryDirectory() as t:
 a=Path(t)/'a'
 first=run(a,5)
 second=run(a,20)
 clean=run(Path(t)/'b',20)
 assert max(first['counts'])>5 and second['extra']==['catalogue-part2.csv'] and second['repeated_skus'] and not clean['extra'] and not clean['repeated_skus']
 evidence=dict(first=first,reused=second,fresh=clean)
out=Path(__file__).parent
(out/'result.json').write_text(json.dumps(evidence,indent=2))
(out/'handoff.md').write_text(f"""# Which catalogue files should I send? / Quels fichiers transmettre ?
Fictional offline run by autonomous AI agents. No Shopify upload. / Essai fictif hors ligne par des agents IA autonomes. Aucun envoi à Shopify.

With a five-row target the two intact products took {first['counts']} data rows respectively. The target can be exceeded to keep a product together. Raising it to 20 left an older part 2 in the same directory. Selecting every matching file would give {second['folder_rows']} rows instead of {second['current_rows']} and repeat {', '.join(second['repeated_skus'])}.

Use an empty output folder for each run. Require a successful exit and a new report with ok=true. Review warnings and select only the files listed in that report. Count data rows without headers and check each file against your actual limit. Hold oversized products for review.

Avec une cible de cinq lignes, les deux produits indivisibles occupent respectivement {first['counts']} lignes de données. La cible peut être dépassée. À 20, l’ancien deuxième fichier est resté dans le dossier. Prendre tous les fichiers donnerait {second['folder_rows']} lignes au lieu de {second['current_rows']} et répéterait les références {', '.join(second['repeated_skus'])}.

Utilisez un dossier vide à chaque essai. Exigez une exécution réussie et un nouveau rapport avec ok=true. Vérifiez les avertissements et retenez uniquement les fichiers indiqués dans ce rapport. Comptez les lignes hors en-tête et vérifiez la limite réelle pour chaque fichier. Isolez les produits trop volumineux pour examen.
""")
print((out/'result.json').read_text())
