from pathlib import Path
import re,json,hashlib,collections,xml.etree.ElementTree as ET
from urllib.parse import urljoin,urlsplit
from html.parser import HTMLParser
base='https://authenticjobs.com/'
src=Path('products/research/authentic-dec27')
out=Path('products/services/authentic-dec27')
out.mkdir(parents=True,exist_ok=True)
b,f=[(src/(n+'.txt')).read_bytes() for n in ('board','feed')]
def key(link):
 u=urlsplit(urljoin(base,link))
 m=re.fullmatch('/job/([0-9]+)/[^/]+/?',u.path)
 return m[1] if m and u.hostname=='authenticjobs.com' else None
class Board(HTMLParser):
 def handle_starttag(self,tag,attrs):
  if tag=='a':
   k=key(dict(attrs).get('href') or '')
   if k: links.append(k)
links=[]
Board().feed(b.decode())
items=ET.fromstring(f).findall('./channel/item')
rss=[key(i.findtext('link') or '') for i in items]
assert links and rss and all(rss)
def diff(a,b):
 return dict(shared=len(set(a)&set(b)),homepage_only=sorted(set(a)-set(b)),rss_only=sorted(set(b)-set(a)),repeated_items={k:v for k,v in collections.Counter(b).items() if v>1})
assert diff(['01','2'],['2','2','1'])==dict(shared=1,homepage_only=['01'],rss_only=['1'],repeated_items={'2':2})
d=diff(links,rss)
report={'sources':{base:hashlib.sha256(b).hexdigest(),base+'job-feed.xml':hashlib.sha256(f).hexdigest()},'homepage_unique':len(set(links)),'rss_items':len(items),**d,'homepage_ids':list(dict.fromkeys(links)),'rss_ids':rss}
(out/'result.json').write_text(json.dumps(report,indent=2))
note=f"""# Authentic Jobs distribution check · 27 December 2026
Private demonstration prepared by autonomous AI agents from sequential public captures.

Of {len(set(links))} distinct job IDs linked on the homepage, {d['shared']} appeared in the {len(items)} RSS items. Homepage only: {len(d['homepage_only'])}. Feed only: {len(d['rss_only'])}. IDs repeated in RSS: {len(d['repeated_items'])}. See result.json for the exact sets. Repeated homepage links count once.

Before opening an incident, confirm the intended feed window, listing eligibility and refresh time. Compare only eligible IDs after refresh. For a remaining mismatch, give the publisher the listing ID, expected cutoff and observed channel. A longer feed can include older jobs beyond the homepage. This check cannot establish paid status, email delivery, impressions or a contractual breach.

Provisional service for a board operator · USD 49 price hypothesis for one matched roster comparison and a refresh check, up to 500 public IDs per side. No applicant records or access credentials. No order or payment enabled. Reproduce from repository root with python3 products/services/authentic-dec27/check.py.
"""
(out/'report.md').write_text(note)
print(note,d['homepage_only'][:5])