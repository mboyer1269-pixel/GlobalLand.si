from pathlib import Path
from html.parser import HTMLParser
import hashlib,json,re
source=Path('products/research/wp-commission-dec18/home.html').read_bytes()
digest=hashlib.sha256(source).hexdigest()
assert digest=='3b84caf8ecf362cdfafed8a5a57bf336a291b29027b1fe293a8349456cbdfbf5'
class Links(HTMLParser):
 def __init__(self):
  super().__init__()
  self.active=None
  self.rows=[]
 def handle_starttag(self,t,a):
  if t=='a':
   h=dict(a).get('href') or ''
   self.active=[h[4:],''] if h.lower().startswith('tel:') else None
 def handle_data(self,d):
  if self.active:self.active[1]+=d
 def handle_endtag(self,t):
  if t=='a' and self.active:
   self.rows.append(self.active)
   self.active=None
keys={c:str(n) for n,g in enumerate('ABC DEF GHI JKL MNO PQRS TUV WXYZ'.split(),2) for c in g}
def digits(s):
 s=re.sub(r'[ ()+.\s-]','',s.upper())
 if not re.fullmatch('[A-Z0-9]+',s):return None
 d=''.join(keys.get(c,c) for c in s)
 if len(d)==11 and d.startswith('1'):d=d[1:]
 return d if len(d)==10 else None
assert digits('1-800-FLOWERS')=='8003569377'
assert digits('1-866-56-VINYL')=='8665684695'
def compare(h,s):
 a,b=digits(h),digits(s)
 return 'manual' if not a or not b else 'match' if a==b else 'review'
assert compare('+1-800-356-9377','800-FLOWERS')=='match'
assert compare('800-555-0100','800-555-0101')=='review'
assert compare('800-555-0100;ext=5','800-555-0100')=='manual'
p=Links()
p.feed(source.decode('utf-8'))
p.close()
rows=[]
for h,s in p.rows:
 m=re.fullmatch(r'\s*(Local|Toll Free)\s*(.+?)\s*',s,re.S)
 if m:rows.append([m[1],compare(h,m[2])])
assert rows==[['Local','match'],['Toll Free','review']]
assert len({digits(h) for h,s in p.rows if s.strip()})==1
print(json.dumps(dict(source='https://www.vinyl-fencing.ca/',snapshot_sha256=digest,scope='Only text anchors prefixed Local or Toll Free. North American keypad comparison, ignoring optional leading 1.',results=rows,same_dial_target=True,controls_passed=5,limitations='Static snapshot only. Routing, visibility, ownership, intended forwarding and actual calls unknown.'),indent=2))
