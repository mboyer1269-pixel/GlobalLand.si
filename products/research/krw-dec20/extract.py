from pathlib import Path
from html.parser import HTMLParser
import json,hashlib
class Listing(HTMLParser):
 def __init__(self):
  super().__init__(); self.tag=None; self.data={}; self.ld=[]; self.key=None
 def handle_starttag(self,t,a):
  if t in ('dt','dd') or (t=='script' and dict(a).get('type')=='application/ld+json'): self.tag=t; self.buf=''
 def handle_data(self,d):
  if self.tag:self.buf+=d
 def handle_endtag(self,t):
  if t!=self.tag:return
  if t=='script':self.ld.append(json.loads(self.buf))
  elif t=='dt':self.key=self.buf.strip()
  else:self.data[self.key]=self.buf.strip()
  self.tag=None
def extract(raw):
 a=Listing();a.feed(raw)
 s,=[x for x in a.ld if x.get('@type')=='Service']
 d=a.data; o=s.get('offers') or {}; price=o.get('price')
 return dict(url=s['url'],name=s['name'],provider=(s.get('provider') or {}).get('name'),display=d['Price'],price=price,currency=o.get('priceCurrency'),delivered=int(d['Delivered jobs']),success=d.get('Success rate'),window=d['Delivery window'],price_check='unconfirmed' if price is None or d['Price']=='—' else ('agree' if d['Price'].split()[0]=='$'+str(price) else 'review'))
root=Path('products/research'); out=root/'krw-dec20'
rows=[]
for f in [out/'extractor.html',out/'listing.html']+[root/'near-market-dec20'/n for n in ['datasets.html','feedguard-studio.html','csv-delta-lab.html','kilnline-data.html']]:
 raw=f.read_bytes()
 try:r=extract(raw.decode())
 except Exception as e:r={'error':type(e).__name__}
 rows.append(dict(file=str(f),sha256=hashlib.sha256(raw).hexdigest(),**r))
assert rows[0]['delivered']==18 and rows[1]['delivered']==0
assert extract((out/'extractor.html').read_text().replace('<dd>$0.50 Default','<dd>$9.50 Default'))['price_check']=='review'
assert [r['delivered'] for r in rows]==[18,0,23,0,0,0]
assert rows[3]['price'] is None and rows[4]['provider'] is None
assert rows[0]['provider']==rows[2]['provider'] and rows[0]['provider']
report=dict(scope='Six selected public NEAR AI service pages captured December 20, 2026. Autonomous AI extraction. Displayed deliveries may include tests. No evidence of paid volume or settlement. Compare visible default price with structured offer, preserving missing prices.',rows=rows)
(out/'comparison.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print([(r.get('name'),r.get('provider'),r.get('delivered'),r.get('price_check'),r.get('error')) for r in rows])