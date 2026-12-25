from pathlib import Path
import hashlib,json,re,xml.etree.ElementTree as ET
from compare import compare
base=Path('products/research/board-fit-dec25')
a,b,c=[(base/f).read_bytes() for f in ['rails.html','rails.rss','railsprice.html']]
assert b'<!ENTITY' not in b and b'<!DOCTYPE' not in b
page=re.findall(r'href="(?:https://jobs\.rubyonrails\.org)?/jobs/(\d+)(?=[-"/?])',a.decode())
items=ET.fromstring(b).findall('./channel/item')
rss=[re.match(r'https://jobs\.rubyonrails\.org/jobs/(\d+)(?=[-/?]|$)',i.findtext('link')).group(1) for i in items]
assert page and rss and b'$199' in c
result=compare(page,rss)
assert result['expected']-len(result['missing'])==result['listed']-len(result['extra'])==len(set(page)&set(rss))
print(json.dumps(dict(snapshot='2026-12-25',source_sha256={'https://jobs.rubyonrails.org/'+k:hashlib.sha256(v).hexdigest() for k,v in [('',a),('jobs.rss',b),('jobs/new',c)]},page_link_occurrences=len(page),rss_items=len(items),overlap=len(set(page)&set(rss)),comparison=result,limits='Expected means numeric job IDs linked from the captured homepage only. Missing means homepage-only and extra means RSS-only. Repeated links may reflect page layout. Captures were sequential. Eligibility, payment, refresh timing and full pagination unknown.'),indent=2))
