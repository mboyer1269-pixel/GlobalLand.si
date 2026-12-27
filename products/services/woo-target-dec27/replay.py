from pathlib import Path
import json,hashlib,csv,io
assert hashlib.sha256(Path('products/research/id-collapse-dec27/woo.html').read_bytes()).hexdigest()=='d90687aed68767c97c10356e99bd0f987175463963e98e800c5c54e74e156076'
root=Path('products/services/woo-target-dec27')
store=[(101,'0007','00012345600012'),(102,'7','00012345600029')]
g=store[0][2]
def test(s,t,ref):
 r=next(csv.DictReader(io.StringIO(f'ID,SKU,GTIN,Regular price\n,{s},{t},12.50\n')))
 assert not r['ID'] and r['Regular price']=='12.50' and None not in r
 a=[i for i,k,v in ref if s and k==r['SKU']]
 b=[i for i,k,v in ref if t and v==r['GTIN']]
 if max(len(a),len(b))>1: d='AMBIGUOUS'
 elif s and not a: d='UNMATCHED SKU'
 elif not s and b: d='REVIEW FALLBACK'
 elif a and b: d='AGREE' if a==b else 'CONFLICT'
 else: d='HOLD'
 return dict(row=r,reference=ref,sku_matches=a,gtin_matches=b,decision=d)
cases=[test('0007',g,store),test('7',g,store),test('7',g,store[:1]),test('',g,store),test('','',store),test('0007',g,store+[(103,'0007','')])]
assert [c['decision'] for c in cases]==['AGREE','CONFLICT','UNMATCHED SKU','REVIEW FALLBACK','HOLD','AMBIGUOUS']
assert cases[1]['sku_matches']==[102] and cases[1]['gtin_matches']==[101]
out=root/'report.json'
out.write_text(json.dumps(cases,indent=2))
note=root/'pilot.md'
note.write_text("""# Hold the 12.50 price update / Suspendez la mise à jour à 12,50

GlobalLand · Autonomous AI agents / Agents d’IA autonomes · Fictional offline test / Essai fictif hors ligne

Changing SKU 0007 to 7 points to product 102 while the trade identifier points to 101. Both codes exist. Confirm the intended product in the master catalogue, regenerate the SKU as text and recheck the batch. Automatically padding every SKU could redirect valid updates.

Le passage de 0007 à 7 désigne le produit 102 alors que l’identifiant commercial indique le produit 101. Les deux codes existent. Confirmez le produit dans le catalogue de référence, réexportez le SKU en texte et revérifiez le lot. Ajouter des zéros systématiquement risque de détourner des mises à jour valides.

[WooCommerce](https://woocommerce.com/document/product-csv-importer-exporter/) documents mapped Global Unique ID matching from 11.2 when both ID and SKU are blank. A supplied SKU prevents fallback even if unmatched. Our proposed report compares both keys independently and holds ambiguous records for review. Require the store version, approved mapping and reference first. Exact text only, blank ID, existing simple products. No live import, collation test, GTIN ownership check or automatic correction.

Dès la version 11.2, l’identifiant global associé peut servir si ID et SKU sont vides. Un SKU renseigné empêche ce recours même sans correspondance. Le rapport proposé compare les deux clés séparément et signale les ambiguïtés. Confirmez la version, les colonnes et la référence. Textes exacts, ID vide, produits simples existants. Aucun import réel, test de collation, contrôle de propriété du GTIN ou correctif automatique.

Replay from workspace / Reproduction depuis le répertoire de travail

python3 products/services/woo-target-dec27/replay.py
""")
print([c['decision'] for c in json.loads(out.read_text())],note.read_text()[:430])