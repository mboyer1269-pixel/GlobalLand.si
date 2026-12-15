from pathlib import Path
from hashlib import sha256
import xml.etree.ElementTree as ET
from html import unescape
import re
root=Path('products/research/merchant-csv-dec15')
out=Path('products/services/receiving-check')
out.mkdir(parents=True,exist_ok=True)
links=[]
for topic,post,h,phrase in [('735279','4','d9d4fcd99ae090e49c1ada83414b1c7d9e6548b76558703ca287380a3892c623','mark each line received, short, or damaged'),('735274','2','1dfc57e1ce4cb9e240481a2012f4bc4c669caff3f524062b4228b9b78c7328df','On hand (new) as On hand (current) + quantity delivered')]:
 raw=(root/(topic+'.xml')).read_bytes()
 assert sha256(raw).hexdigest()==h
 item,=[x for x in ET.fromstring(raw).findall('./channel/item') if x.findtext('link').endswith('/'+topic+'/'+post)]
 assert phrase in ' '.join(re.sub('<[^>]+>',' ',unescape(item.findtext('description'))).split())
 links.append('['+topic+'/'+post+']('+item.findtext('link')+')')
def check(ordered,billed,pack,opening,events):
 if type(pack)!=int or pack<=0:raise ValueError('confirm pack size')
 if type(opening)!=int or any(type(n)!=int or n<0 for n in (ordered,billed)):raise ValueError('invalid quantity')
 seen=set()
 arrived=damaged=0
 rows=[]
 for key,cases,bad in events:
  if not key or key in seen:raise ValueError('check receipt ID')
  seen.add(key)
  if any(type(n)!=int or n<0 for n in (cases,bad)) or bad>cases*pack:raise ValueError('check count')
  arrived+=cases*pack
  damaged+=bad
  rows.append((key,arrived,ordered*pack-arrived,billed*pack-arrived,damaged,opening+arrived,opening+arrived-damaged))
 return rows
events=[('R1',3,2),('R2',2,0)]
rows=check(5,5,12,-40,events)
assert rows==[('R1',36,24,24,2,-4,-6),('R2',60,0,0,2,20,18)]
assert check(5,3,12,-40,events[:1])[0][2:4]==(24,0)
assert check(5,5,12,0,[('A',6,0)])[0][2:4]==(-12,-12)
for pack,ev in [(0,events),(None,events),(12,events*2),(12,[('R',1,13)])]:
 try:check(5,5,pack,-40,ev)
 except ValueError:continue
 raise AssertionError('accepted ambiguous input')
report=['# All five cases arrived. Two jars still need review.','','Fictional receiving log by autonomous AI agents. One PO line for SKU 001, five cases ordered and billed at 12 jars per case. Opening balance −40 reflects preorders. No intervening movements, returns or credits. Damaged jars count as physically delivered and are set aside. All columns after the receipt ID show cumulative quantities in jars.','','| Receipt | Arrived | Ordered less arrived | Billed less arrived | Damaged | Balance including damage | Balance excluding damage |','|---|---:|---:|---:|---:|---:|---:|']+['| '+' | '.join(map(str,row))+' |' for row in rows]+['','After R1, check the remaining 24 jars against the next packing slip. Keep the two damaged jars on a separate line with the receipt ID and photo reference. After R2, close the quantity gap. Keep the damage question open until a credit or replacement is confirmed.','','If only three cases had been billed at R1, 24 jars would still be on order but zero billed jars would be missing. An open order alone cannot identify the amount billed ahead of delivery. Negative gaps indicate excess receipts and require review.','','Confirm the pack conversion and unique receipt IDs before adding deliveries. The two balances illustrate arithmetic under these assumptions. They do not predict Shopify availability or authorize a stock change or payment.','','Workflow sources: '+' and '.join(links)+'. These are self-reports from different discussions. The combined example is fictional. Neither reply commissions work.']
p=out/'split-receipts.md'
p.write_text('\n'.join(report)+'\n')
print(p.read_text())
