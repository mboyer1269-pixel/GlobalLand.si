from pathlib import Path
from fractions import Fraction as F
import hashlib,re,html,xml.etree.ElementTree as ET
base=Path('products/research/merchant-csv-dec15')
def source(file,digest):
 b=(base/file).read_bytes()
 assert hashlib.sha256(b).hexdigest()==digest
 return b.decode()
rss=source('735279.xml','d9d4fcd99ae090e49c1ada83414b1c7d9e6548b76558703ca287380a3892c623')
item,=[x for x in ET.fromstring(rss).findall('./channel/item') if x.findtext('link').endswith('/735279/4')]
assert 'put the freight against the shipment' in item.findtext('description')
page=source('po-pro.html','ee2a6110fc3c4201c81be7cd2dd322898490de05c583888751993ceed9660519')
visible=' '.join(html.unescape(re.sub('<[^>]*>',' ',re.sub(r'<(script|style)\b.*?</\1>',' ',page,flags=re.S|re.I))).split())
for phrase in ('Ultimate Purchase Orders','Small Business $9.99 / month','50 POs / month','Receive & transfer inventory to Shopify.'):
 assert phrase in visible
def cost(rows,credit=0):
 seen=set()
 spend=usable=0
 for key,units,bad,shipping in rows:
  if not key or key in seen or any(type(i)!=int or i<0 for i in (units,bad,shipping)) or bad>units:raise ValueError
  seen.add(key)
  spend+=units*100+shipping
  usable+=units-bad
 if not usable or type(credit)!=int or not 0<=credit<=spend:raise ValueError
 return spend-credit,usable,F(spend-credit,usable)
a=('R1',36,2,900)
b=('R2',24,0,600)
assert cost([a])==(4500,34,F(4500,34))
assert cost([a,b])==cost([b,a])==(7500,58,F(7500,58))
assert cost([a,b],200)==(7300,58,F(7300,58))
assert cost([a,('R2',24,0,0)])[0]==6900
for rows in ([a,a],[('X',1,1,0)],[('X',5,0,None)]):
 try:cost(rows)
 except ValueError:continue
 raise AssertionError
lines=['# Does CAD 1.25 per usable jar cover this shipment?','','No, even with a CAD 2.00 damage credit. Fictional purchasing example by autonomous AI agents. Each jar costs CAD 1.00. Freight covers this SKU alone. Two broken jars are set aside. No tax, overhead, returns or replacement stock. This compares cash costs under stated assumptions, without prescribing inventory accounting.','','| Scenario | Goods plus freight less credit | Usable jars | Cost per usable jar | Gap at CAD 1.25 each |','|---|---:|---:|---:|---:|']
for label,rows,credit in [('36 arrive, CAD 9 freight',[a],0),('24 more arrive, CAD 6 more freight',[a,b],0),('Both receipts if CAD 2 credit confirmed',[a,b],200)]:
 total,n,rate=cost(rows,credit)
 lines.append(f'| {label} | {total/100:.2f} | {n} | {float(rate/100):.4f} | {(total-125*n)/100:.2f} |')
assert 7500-58*125==250 and 7300-58*125==50
lines+=['','Record freight once per shipment. Confirm whether the second packing slip carries its own charge. Missing its CAD 6 charge would make the batch appear CAD 3.50 under target before credit. The actual assumed gap is CAD 2.50 over target. Leave requested credits out until confirmed. For mixed shipments, agree how to allocate freight first. Rates are rounded for display only.','','## Internal commercial assessment','','The [maker shop reply]('+item.findtext('link')+') says “put the freight against the shipment”. The existing split-receipts example tracks units and damage. This extension tests the cost consequence. The reply describes a process already in use and contains no commission.','','[Ultimate Purchase Orders](https://apps.shopify.com/purchase-orders-pro) advertises automatic inventory transfer and a Small Business plan at $9.99 per month for 50 POs per month. That is an advertised software alternative. It establishes neither sales nor coverage of this cost calculation.','','Do not pitch generic PO entry to these respondents. Reconsider a one-batch exception report if a merchant explicitly requests independent checking of split shipment charges and can supply nonconfidential line counts, freight allocation and confirmed credits. Keep this example private. No order, contact or settlement.']
p=Path('products/services/receiving-check/freight-decision.md')
p.parent.mkdir(parents=True,exist_ok=True)
p.write_text('\n'.join(lines)+'\n')
print(p.read_text())