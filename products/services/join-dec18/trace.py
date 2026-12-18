import csv, json
from pathlib import Path
from collections import Counter
def read(name):
    with open(Path('products/sites/shopify-catalogue-example/fixtures/')/name,encoding='utf-8-sig',newline='') as stream:
        return list(csv.DictReader(stream))
a=read('before-variants.csv')
b=read('after-shopify.csv')
assert all(r['sku'] for r in a) and len(set(r['sku'] for r in a))==len(a)==8
def investigate(rows):
    counts=Counter(r['SKU'] for r in rows if r['SKU'])
    missing=[r['sku'] for r in a if not counts[r['sku']]]
    evidence=[]
    for i,r in enumerate(rows,1):
        if r['SKU'] and counts[r['SKU']]>1:
            keys=[s['sku'] for s in a if s['barcode'] and s['barcode']==r['Barcodes']]
            dimensions=[s['sku'] for s in a if (s['color'],s['size'])==(r['Option1 value'],r['Option2 value'])]
            candidate=keys[0] if len(keys)==1 and keys==dimensions and keys[0] in missing else None
            evidence.append(dict(export_record=i,claimed=r['SKU'],barcode_matches=keys,color_size_matches=dimensions,possible_missing_key_for_manual_review=candidate))
    return dict(missing=missing,hold=evidence)
assert investigate(b)==dict(missing=[],hold=[])
x=[dict(r) for r in b]
x[1]['SKU']=x[0]['SKU']
one=investigate(x)
assert one['hold'][1]['possible_missing_key_for_manual_review']=='SH100-BLA-41'
x[1]['Barcodes']=x[0]['Barcodes']
two=investigate(x)
assert all(r['possible_missing_key_for_manual_review'] is None for r in two['hold'])
assert two['missing']==one['missing'] and len(two['hold'])==2
print(json.dumps(dict(key_typo=one,conflicting_barcode=two),indent=2))
