import hashlib,json,sys
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit
from pathlib import Path
base='https://www.vinyl-fencing.ca/'
class Page(HTMLParser):
 def __init__(self):
  super().__init__(); self.links=set();self.canonical=[];self.h1=0;self.forms=0
 def handle_starttag(self,t,attrs):
  a=dict(attrs);self.h1+=t=='h1';self.forms+=t=='form'
  if t=='link' and 'canonical' in (a.get('rel') or '').lower().split(): self.canonical.append(a.get('href'))
  if t!='a' or not a.get('href'):return
  u=urlsplit(urljoin(base,a['href']))
  if u.hostname in ('vinyl-fencing.ca','www.vinyl-fencing.ca') and u.scheme in ('http','https') and not u.query and not u.path.startswith(('/wp-','/author/')):self.links.add(u.path or '/')
def scan(f):
 data=Path(f).read_bytes();p=Page();p.feed(data.decode('utf8'));p.close()
 return dict(sha256=hashlib.sha256(data).hexdigest(),canonical=p.canonical,h1=p.h1,forms=p.forms,paths=sorted(p.links))
def compare(a,b):
 return dict(links_to_review=sorted(set(a['paths'])-set(b['paths'])),changed_fields=[k for k in ('canonical','h1','forms') if a[k]!=b[k]])
if __name__=='__main__':
 a=scan(sys.argv[1]);print(json.dumps(compare(a,scan(sys.argv[2])) if len(sys.argv)>2 else a,indent=2))
