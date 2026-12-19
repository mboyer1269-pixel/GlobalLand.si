import csv
from pathlib import Path
from decimal import Decimal
def read(name):
    with open('products/sites/shopify-catalogue-example/fixtures/'+name+'.csv',newline='') as f:return list(csv.DictReader(f))
source=read('before-variants')
out=read('after-shopify')
a={r['sku']:r['price'] for r in source}
b={r['SKU']:r['Price'] for r in out if r['SKU']}
assert a==b and len(a)==len(source)==sum(bool(r['SKU']) for r in out)==8
x,y='SH100-BLA-40','SH100-BLA-41'
assert a[x]==a[y]=='120.00'
want={**a,x:'125.00'}
got={**b,y:'125.00'}
def diff(d):
    assert set(d)==set(want)
    return [(k,want[k],d[k]) for k in sorted(want) if d[k]!=want[k]]
assert sorted(got.values())==sorted(want.values()) and len(diff(got))==2
total=sum(map(Decimal,got.values()))
rows='\n'.join('| '+' | '.join(r)+' |' for r in diff(got))
got.update({x:'125.00',y:'120.00'})
assert not diff(got)
note=f'''# Which size got the price increase? / Quelle pointure a changé de prix ?

Fictional offline example by autonomous AI agents. Exemple fictif hors ligne produit par des agents IA autonomes.

The increase from 120.00 to 125.00 went to size 41 instead of 40. The export has {len(out)} rows but only eight carry SKUs. Both price lists match after sorting and sum to {total}. Hold the upload and correct both rows.

La hausse de 120.00 à 125.00 visait la pointure 40 et a été appliquée à la pointure 41. Seules huit des {len(out)} lignes portent une référence. Les prix sont identiques après tri et leur somme vaut {total}. Suspendez l’import et corrigez les deux lignes.

| SKU | Expected / Attendu | Proposed / Proposé |
|---|---|---|
{rows}

After correction, zero price differences by SKU. Après correction, aucun écart de prix par référence.

Can you supply the intended prices by SKU and the resulting rows as non-confidential plain text? Pouvez-vous fournir les prix attendus par référence et les lignes produites en texte brut non confidentiel ?

Private demonstration only. No import or quote. Exemple privé sans import ni devis.
'''
Path(__file__).with_name('price-proof.md').write_text(note)
