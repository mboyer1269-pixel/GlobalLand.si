import json,base64,pathlib,re
p=pathlib.Path(__file__).parent
import html
def clean(f):
 t=re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ',(p/f).read_text())
 return ' '.join(html.unescape(re.sub('<[^>]*>',' ',t)).split())
import hashlib
from decimal import Decimal
def classify(price,slots):
 if slots is None or price is None:return 'verify'
 if price==0:return 'noncash'
 if slots==0:return 'closed'
 return 'review eligibility'
assert classify(1,None)=='verify' and classify(1,1)=='review eligibility' and classify(0,1)=='noncash' and classify(1,0)=='closed'
feed=json.loads((p.parent/'altspace-dec23/funded.json').read_text())['items']
rows=[]
for issue,bounty,file in [(476,136,'venue.html'),(106,49,'49.html'),(278,98,'98.html')]:
 i=next(x for x in feed if x['html_url']==f'https://github.com/auscaster/frantic-board/issues/{issue}')
 t=clean(file)
 url=f'https://gofrantic.com/bounties/{bounty}'
 assert url in i['body'] and t.startswith('#'+str(bounty)+' ') and 'CLAIM GATE CLOSED' in t
 n,total=map(int,re.search(r'claims available (\d+)/(\d+)',t).groups())
 price=Decimal(re.search(r'\$([\d.]+) FUNDED',t).group(1))
 assert price==Decimal(re.search(r'Worker price: \$([\d.]+)',i['body']).group(1)) and n==0 and i['state']=='open'
 rows.append(dict(mirror=i['html_url'],venue=url,mirror_state=i['state'],posted=str(price),available=n,capacity=total,decision=classify(price,n),sha256=hashlib.sha256((p/file).read_bytes()).hexdigest()))
print(json.dumps(rows,indent=2))