from pathlib import Path
import re,json,hashlib,collections,xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from datetime import date,timezone
paths=["products/research/placement-window-dec25/feed.xml","products/research/board-fit-dec25/authentic.html","products/research/board-fit-dec25/authentic-price.html"]
x,h,p=[Path(a).read_text() for a in paths]
assert '<!ENTITY' not in x and '<!DOCTYPE' not in x and 'Every paid job is Featured for 30 days' in p
page=re.findall(r'href="/job/(\d+)/[^"]*"(?:(?!</a>).)*?<time datetime="(\d{4}-\d\d-\d\d)"',h,re.S)
feed=[(re.fullmatch(r'https://authenticjobs.com/job/(\d+)/[^/]+/?',t.findtext('link')).group(1),parsedate_to_datetime(t.findtext('pubDate')).astimezone(timezone.utc).date().isoformat()) for t in ET.fromstring(x).findall('./channel/item')]
assert page and feed and len(page)==len(re.findall(r'href="/job/[0-9]+/',h))
a,b=map(dict,(page,feed))
assert len(a)==len(page) and len(b)==len(feed)
diff={k:[a[k],b[k]] for k in sorted(a.keys()&b.keys()) if a[k]!=b[k]}
aged={k:v for k,v in b.items() if (date(2026,12,25)-date.fromisoformat(v)).days>30}
r=dict(sha256={f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in paths},page=len(a),rss=len(b),shared=len(a.keys()&b.keys()),page_only=sorted(a.keys()-b.keys()),rss_only=sorted(b.keys()-a.keys()),date_differences=diff,oldest_rss=min(b.values()),older_than_30_calendar_days=aged)
assert r['shared']+len(r['page_only'])==len(a) and r['shared']+len(r['rss_only'])==len(b)
print(json.dumps(r,indent=2))