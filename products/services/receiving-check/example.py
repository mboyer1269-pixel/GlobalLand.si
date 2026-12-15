from pathlib import Path
from hashlib import sha256
import xml.etree.ElementTree as ET
raw=Path('products/research/merchant-csv-dec15/latest.xml').read_bytes()
assert sha256(raw).hexdigest()=='d291a10333253cce8135d503d1835060b03305358266158189f2e471cfbf7140'
i,=[x for x in ET.fromstring(raw).findall('./channel/item') if x.findtext('link','').endswith('/735279')]
assert 'building a small read-only app' in i.findtext('description')
po={'001':(10,500),'002':(5,1000),'003':(2,500)}
received={'001':8,'002':5,'003':2,'004':1}
bill={'001':(10,500),'002':(5,800),'003':(3,500),'004':(1,500)}
def total(rows):return sum(n*p for n,p in rows.values())
assert total(po)==total(bill)==11000
out=['# The invoice and order both total CAD 110.00. Which lines need review?','','Fictional offline example by autonomous AI agents. Match exact SKU text within one purchase order. Assume one final receipt, one invoice, identical units, no tax, freight, discounts or prior bills. A missing line stays unknown.','','| SKU | Ordered @ CAD | Received | Billed @ CAD | Review |','|---|---:|---:|---:|---|']
def show(q):return 'absent' if q is None else f'{q[0]} @ {q[1]/100:.2f}'
flags={}
for k in sorted(po.keys()|received.keys()|bill.keys()):
 a,b,c=po.get(k),received.get(k),bill.get(k)
 f=[]
 if a is None:f.append('No PO line. Check authorization and SKU mapping')
 if b is None:f.append('Find receipt')
 if c is None:f.append('Find invoice line')
 if a and b is not None and b!=a[0]:f.append(f'Received minus ordered {b-a[0]:+d}')
 if c and b is not None and c[0]!=b:f.append(f'Billed minus received {c[0]-b:+d}')
 if a and c and a[1]!=c[1]:f.append(f'Unit price change CAD {(c[1]-a[1])/100:+.2f}')
 flags[k]='. '.join(f)
 out.append(f'| {k} | {show(a)} | {b} | {show(c)} | {flags[k]} |')
assert all(s in flags[k] for k,s in zip(sorted(flags),['received +2','-2.00','received +1','No PO line']))
delta=[total({k:bill[k]})-total({k:po[k]}) if k in po else total({k:bill[k]}) for k in sorted(bill)]
assert delta==[0,-1000,500,500]
out+=['','For 001, check the packing slip and any later receipt for the two units billed above receipt quantity (CAD 10.00). This shortage is invisible even in a line-by-line comparison of the order and invoice.','','The CAD 10.00 price reduction on 002 offsets the extra CAD 5.00 unit on 003 and the unordered CAD 5.00 line on 004. Confirm the price change, quantity and order reference separately. Keep source records unchanged until resolved.','','Use one row per SKU per source here. Resolve duplicates, split receipts and unit conversions first. No Shopify connection or payment decision.','','[Workflow question]('+i.findtext('link')+') from an app builder, '+i.findtext('pubDate')+'. No purchase request established.']
Path('products/services/receiving-check/example.md').write_text('\n'.join(out)+'\n')