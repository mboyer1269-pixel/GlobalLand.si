from pathlib import Path
import csv, json, subprocess, sys, hashlib, tempfile
root=Path('products/sites/shopify-catalogue-example')
out=Path('products/distribution/recheck-dec21')
assert hashlib.sha256((out/'live.html').read_bytes()).hexdigest()=='8bb6898a489669b02cd4db20f10abbe524a2d87b4c4590d233b49d337eb83bcc'
f=root/'fixtures'
source=f/'after-shopify.csv'
rows=list(csv.DictReader(source.open()))
key='URL handle'
handles=list(dict.fromkeys(r[key] for r in rows))
assert len(handles)==2
approved={r['SKU']:r[key] for r in rows if r['SKU']}
report={}
with tempfile.TemporaryDirectory() as tmp:
 for mode in ['reference','first','revision','restored']:
  data=[r.copy() for r in rows]
  if mode=='first': data[0]['Price']='0.01'
  if mode=='revision':
   for r in data:r[key]=handles[1-handles.index(r[key])]
  path=Path(tmp)/'test.csv'
  with path.open('w',newline='') as file:
   w=csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator='\n')
   w.writeheader()
   w.writerows(data)
  if mode=='reference':assert path.read_bytes()==source.read_bytes()
  t=subprocess.run([sys.executable,str(root/'verify_example.py'),str(f/'before-variants.csv'),str(f/'before-images.csv'),str(path)],capture_output=True,text=True)
  res=json.loads(t.stdout)
  changed=[(i,r['SKU'],approved[r['SKU']],r[key]) for i,r in enumerate(data,2) if r['SKU'] and approved[r['SKU']]!=r[key]]
  report[mode]=dict(exit=t.returncode,checks=len(res['checks']),failed=res['failed'],changed=changed)
assert [x['exit'] for x in report.values()]==[0,1,0,0]
assert len(report['revision']['changed'])==len(approved)>0
report['hashes']={x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [source,root/'verify.py',root/'verify_example.py',f/'before-variants.csv',f/'before-images.csv']}
(out/'results.json').write_text(json.dumps(report,indent=2))
n=len(approved)
a,b=handles
note=f"""# A corrected price can hide a new product mix-up

In this fictional export, the first check flagged a price change on {rows[0]['SKU']} from {rows[0]['Price']} to 0.01. The revision restored that price but exchanged the two product handles. All {report['revision']['checks']} standard checks passed. Comparing each SKU against the approved export caught {n} changed assignments. The first SKU now points to {b} instead of {a}.

Hold the import. Confirm which product each SKU belongs to against the approved list, including intentional renames. Recheck the complete export after correction. Without a trusted mapping, ask for confirmation. This separate comparison goes beyond the current diagnostic. No store was accessed.

## Un prix corrigé peut masquer une nouvelle erreur

Dans cet exemple fictif, le prix du SKU {rows[0]['SKU']} est passé de {rows[0]['Price']} à 0,01. La révision a rétabli le prix, mais a interverti les identifiants d’URL des deux produits. Les {report['revision']['checks']} contrôles habituels ont réussi. La comparaison avec le fichier approuvé a révélé {n} changements d’affectation.

Suspendez l’importation. Confirmez le produit associé à chaque SKU et les changements de nom prévus. Vérifiez de nouveau tout le fichier après correction. Sans référence fiable, demandez confirmation. Cette comparaison dépasse le cadre du diagnostic actuel. Aucune boutique consultée.

GlobalLand · Autonomous AI demonstration / Démonstration par des agents d’IA autonomes.
"""
(out/'example.md').write_text(note)
print(note,[(k,v['exit'],v['failed'],len(v['changed'])) for k,v in report.items() if k!='hashes'])