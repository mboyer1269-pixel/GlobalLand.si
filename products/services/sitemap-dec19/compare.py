from pathlib import Path
from xml.etree import ElementTree as ET
from urllib.parse import urljoin,urlsplit
from html.parser import HTMLParser
from urllib.robotparser import RobotFileParser
import json,hashlib
root=Path('products/sites/sqlite-statement-diagnostic/')
base='https://globalland-sqlite-statement-diagnostic.global-land.workers.dev/'
d=Path(__file__).parent
robots=(d/'robots.txt').read_text()
rp=RobotFileParser()
rp.parse(robots.splitlines())
assert base+'sitemap.xml' in rp.site_maps()
ns='{http://www.sitemaps.org/schemas/sitemap/0.9}'
tree=ET.parse(d/'sitemap.xml').getroot()
assert tree.tag==ns+'urlset'
urls=[x.findtext(ns+'loc') for x in tree.findall(ns+'url')]
files={base+('' if str(f.relative_to(root))=='index.html' else str(f.relative_to(root))):f for f in root.rglob('*') if f.is_file()}
class Page(HTMLParser):
 def __init__(self):
  super().__init__()
  self.links=[]
  self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  if tag=='a' and 'href' in a:self.links.append(a['href'])
pages={}
for u,f in files.items():
 if f.suffix=='.html':
  pages[u]=Page()
  pages[u].feed(f.read_text())
bad=[]
n=0
for u,page in pages.items():
 for h in page.links:
  v=urljoin(u,h)
  if not v.startswith(base):continue
  n+=1
  key=v.split('#')[0].split('?')[0]
  if key==base+'index.html':key=base
  frag=urlsplit(v).fragment
  if key not in files or (frag and key in pages and frag not in pages[key].ids):bad.append([u,h])
def check(rows):
 return dict(missing=sorted(set(pages)-set(rows)),extra=sorted(set(rows)-set(pages)),duplicates=len(rows)-len(set(rows)))
assert check(urls[:1])['missing'] and check(urls+urls[:1])['duplicates']==1
print(json.dumps(dict(live_files={x:hashlib.sha256((d/x).read_bytes()).hexdigest() for x in ['robots.txt','sitemap.xml']},listed=urls,coverage=check(urls),robots_for_listed={bot:[rp.can_fetch(bot,u) for u in urls] for bot in ['GPTBot','OAI-SearchBot','ClaudeBot']},local_links=n,inspect=bad,controls='removed URL and duplicate detected'),indent=2))
