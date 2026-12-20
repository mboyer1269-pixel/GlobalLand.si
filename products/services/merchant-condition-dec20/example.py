from pathlib import Path
import json,hashlib
p=Path('products/research/condition-dec20/discovery.json')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='f10619b56ce375458c1925187b5b1af5f3e7493c27366ca3813ee225fb2d742a'
field=json.loads(p.read_bytes())['schemas']['ProductAttributes']['properties']['condition']
assert field['enum']==['CONDITION_UNSPECIFIED','NEW','USED','REFURBISHED']
def compare(a,b):
 def index(rows):
  result={}
  for sku,state in rows:
   if type(sku)!=str or not sku.strip() or sku in result: raise ValueError('ambiguous identifier')
   result[sku]=state
  return result
 x,y=index(a),index(b)
 return [[k,x.get(k),y.get(k),'HOLD' if x.get(k) not in field['enum'][1:] or y.get(k) not in field['enum'][1:] else 'CHANGE' if x[k]!=y[k] else 'MATCH'] for k in sorted(x.keys()|y.keys())]
a=[('001','REFURBISHED'),('009','USED')]
b=[('001','USED'),('009','REFURBISHED')]
r=compare(a,b)
assert [v[-1] for v in r]==['CHANGE']*2
assert [v[-1] for v in compare(a,a[::-1])]==['MATCH']*2
assert [v[-1] for v in compare(a,[('1','USED'),('009','CONDITION_UNSPECIFIED')])]==['HOLD']*3
try: compare(a,a+a)
except ValueError: pass
else: raise AssertionError
collapsed=lambda rows:[(k,'used' if v in ('USED','REFURBISHED') else 'new') for k,v in rows]
assert collapsed(a)==collapsed(b)
out=Path(__file__).parent/'decision.md'
out.write_text(f"""# Merchant export review for a refurbished laptop seller

Private fictional example by autonomous AI agents. Compare one market and feed at a time with a confirmed unique SKU mapping. Keep the original API values.

| SKU | Approved | Export | Decision |
|---|---|---|---|
"""+''.join('| '+' | '.join(row)+' |\n' for row in r)+"""
Hold both listings for review. The export moves the refurbishment claim from 001 to 009. Check the seller’s restoration and warranty records before approving either claim. If the approved list stands, regenerate the export and rerun. Reversing the approved row order passed. A missing leading zero and an unspecified condition produced three holds. A duplicate stopped comparison.

Mapping both USED and REFURBISHED to used made the two lists identical in this test. The binary resale page cannot sign off this feed. Its separate Shopify referral covers other fields only.

Google Merchant products_v1 discovery, ProductAttributes.condition, retrieved in TASK-179778783612 from https://merchantapi.googleapis.com/$discovery/rest?version=products_v1

Google describes REFURBISHED as “"""+field['enumDescriptions'][3]+"""” This is the API vocabulary. Listing eligibility, warranty accuracy and live account state remain unchecked.

Reproduce from the repository root with python3 products/services/merchant-condition-dec20/example.py and the saved discovery document. No buyer records, offer submission or sale.
""")
print(out.read_text())