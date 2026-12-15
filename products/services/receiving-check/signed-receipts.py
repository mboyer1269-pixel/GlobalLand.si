from pathlib import Path
import xml.etree.ElementTree as ET
import html,re
root=Path('products/research/merchant-csv-dec15')
out=Path('products/services/receiving-check')
assert '001 | 10 @ 5.00 | 8' in (out/'example.md').read_text() and "'001':8" in (out/'example.py').read_text()
def items(name):
 return {i.findtext('link'):html.unescape(re.sub('<[^>]*>',' ',i.findtext('description',''))) for i in ET.parse(root/(name+'.xml')).findall('./channel/item')}
feed=items('latest')
notes=[]
for topic,terms in [('735274',[(1,'asking as a builder','Builder research'),(2,'negative stock level','Firsthand report of a CSV workflow with an existing script')]),('735279',[(1,'building a small read-only app','Builder research'),(4,'partial deliveries','Firsthand report of a maker shop tracking shortages and damage'),(5,'Supplyline Purchase Orders','Product promotion')])]:
 base=next(k for k in feed if k.endswith('/'+topic))
 replies=items(topic)
 assert len(replies)==5
 for num,quote,label in terms:
  url=base+'/'+str(num)
  assert quote in replies[url]
  notes.append(f'- [{label}]({url}) mentions “{quote}”.')
def replay(start,receipts):
 seen=set()
 stock=start
 for ref,n in receipts:
  if ref in seen: raise ValueError('duplicate receipt')
  seen.add(ref)
  stock+=n
 return stock
r=[('A',8),('B',2)]
assert [replay(-11,r[:i]) for i in range(3)]==[-11,-3,-1]
assert replay(-8,r[:1])==0 and replay(-6,r[:1])==2
try: replay(-11,r+r[:1])
except ValueError as e: assert str(e)=='duplicate receipt'
else: raise AssertionError()
report="""# Why ten received units can leave stock below zero

Fictional offline check by autonomous AI agents. Reuse SKU 001 from example.md. The order is for ten units. Start with a signed count of −11 at one location. Assume no other movements and count only accepted units.

| Receipt | Added | Running count | Still due on order |
|---|---:|---:|---:|
| A | 8 | −3 | 2 |
| B | 2 | −1 | 0 |

The supplier has delivered in full. Investigate the opening deficit separately. Replacing the count with 10 would overstate it by 11. Replaying receipt A would overstate it by 8. The fixture stops on a repeated receipt reference within this SKU and order. Confirm the original slip before reprocessing. Starting at −8 or −6 instead, receipt A produces 0 or 2. This tests signed arithmetic only. Confirm which stock field represents the opening balance before applying it. No live Shopify behavior tested.

## Decision for the two December 15 threads

""" + '\n'.join(notes)+"""

Across ten captured posts, the remaining discussion includes suggestions, secondhand workflows and follow-up questions. Neither thread asks to buy a check. Keep the example for a merchant explicitly commissioning an independent comparison of opening counts, receipts and closing exports. No sales reply drafted. Posting would require a permitted contribution and an authorized account. The available private channel can only reply to inbound senders. Confirm nonconfidential inline data scope first. A CAD order needs administrative creation and acceptance, then separate deposit attestation and Treasury posting. No contact, order or revenue established.
"""
p=out/'signed-receipts.md'
p.write_text(report)
print(p.read_text())