import re,html,pathlib
from pathlib import Path
d=Path('products/research/county-monitor-dec28')
def clean(s):
 return ' '.join(html.unescape(re.sub('<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',s))).split())
import hashlib,json
o=Path('products/services/county-monitor-dec28')
o.mkdir(parents=True,exist_ok=True)
files=[Path('products/research/frantic-dec28/burlington.html')]+[d/(x+'.html') for x in ['dutchess','official-purchasing','highergov','demandstar-suppliers']]
b,e,p,h,j=[clean(f.read_text()) for f in files]
assert 'text message or email' in b and '$90 a year' in p and 'register for free' in p
assert 'Starter $ 500 /year 1 User' in h and 'Standard $ 2500 /year Up to 10 Users' in h and 'in all 50 states' in files[3].read_text() and 'enable JavaScript' in j
def decide(status,t):
 if status!=200:return 'access unresolved'
 if 'Error 404 - Page Not Found' in t:return 'repair link'
 if 'Empire State Purchasing Group' in t:return 'verify portal'
 if 'There are no open bid postings at this time.' in t:return 'empty message observed'
 return 'inspect manually'
tests=[decide(200,b),decide(200,e),decide(200,p),decide(403,b),decide(200,''),decide(200,e+b)]
assert tests==['empty message observed','repair link','verify portal','access unresolved','inspect manually','repair link']
(o/'checks.json').write_text(json.dumps(dict(hashes={str(f):hashlib.sha256(f.read_bytes()).hexdigest() for f in files},observed=tests[:3],synthetic=tests[3:]),indent=2))
print(tests)