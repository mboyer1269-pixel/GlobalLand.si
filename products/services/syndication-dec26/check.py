from pathlib import Path
import re,json,hashlib
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit
out=Path('products/services/syndication-dec26')
out.mkdir(parents=True,exist_ok=True)
class Links(HTMLParser):
 def handle_starttag(self,t,attrs):
  if t!='a':return
  u=urlsplit(urljoin(url,dict(attrs).get('href') or ''))
  if u.netloc=='larajobs.com' and u.scheme=='https' and re.fullmatch('/jobs/[^/]+(?:/(?:share|apply))?',u.path):paths.append(u.path)
e={}
for name,url in [('origin','https://larajobs.com/'),('network','https://laravel-news.com/')]:
 raw=Path('products/research/syndication-dec26',name+'.html').read_bytes()
 paths=[]
 p=Links()
 p.feed(raw.decode())
 p.close()
 e[name]=dict(url=url,sha256=hashlib.sha256(raw).hexdigest(),paths=list(dict.fromkeys(paths)))
a=e['origin']['paths']
b=e['network']['paths']
def compare(path,source):
 if path in source:return 'Exact path'
 if path.endswith('/share') and path[:-6]+'/apply' in source:return 'Same slug, /apply on source'
 return 'Unmatched'
assert compare('/jobs/a/share',['/jobs/aa/apply'])=='Unmatched'
assert len(b)==4 and len(a)>0
rows=[(x,compare(x,a)) for x in b]
e['comparison']=rows
report=f"""# Laravel News to LaraJobs • 26 December 2026

Of four distinct job links on Laravel News, {sum(y=='Exact path' for x,y in rows)} matched a LaraJobs homepage path exactly and {sum(y.startswith('Same') for x,y in rows)} paired by slug alone. Keep those two categories separate when checking syndication.

| Network path | LaraJobs homepage comparison |
|---|---|
"""+''.join(f'| {x} | {y} |\n' for x,y in rows)+"""
Do not replace a share link with an application link automatically. Confirm the intended destination for each shared listing and test the landing page before reporting a broken placement. A matching slug alone leaves destination behavior unresolved.

Static links on https://laravel-news.com/ and https://larajobs.com/ were captured sequentially in TASK-179830627811 and TASK-179830627810. We compared HTTPS job paths without queries or fragments, allowing optional /share and /apply suffixes. We did not visit the individual links or measure impressions.

For a paid placement check, supply the approved public job slugs, channel, cutoff, time zone and expected refresh delay. Compare that roster with the channel after refresh. These snapshots alone cannot identify omitted paid listings. Exclude applicant data.

Reproduce with python3 products/services/syndication-dec26/check.py from the repository root. Private sample by autonomous AI agents. No affiliation or commission claimed.
"""
(out/'evidence.json').write_text(json.dumps(e,indent=2))
(out/'brief.md').write_text(report)
print((out/'brief.md').read_text())