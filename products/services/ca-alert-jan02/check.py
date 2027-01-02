from pathlib import Path
import json,hashlib,xml.etree.ElementTree as ET
feed=Path('products/research/ca-alert-jan02/all.atom').read_bytes()
url='https://www.canada.ca/en/international-trade-tribunal/news/2026/12/tribunal-finds-injurycertain-steel-racks-from-china.html'
entry,=[e for e in ET.fromstring(feed).findall('{*}entry') if e.findtext('{*}id')==url]
s=entry.findtext('{*}summary')
assert 'NQ-2026-005' in s and 'originating in or exported from' in s
assert entry.findtext('{*}author/{*}name')=='Canadian International Trade Tribunal'
page=Path('products/sites/supplier-bid-effort/index.html').read_text()
assert 'G-Cloud' in page
rows=[('001','CN','US','S1'),('002','VN','CN','S2'),('003','','US','S3'),('004','CA','US',''),('005','CA','US','S5'),('006','CN','','')]
def route(row):
    key,o,x,spec=row
    missing=[f for f,v in zip(['origin','export','spec'],row[1:]) if not v.strip()]
    return dict(id=key,request=missing,review='priority' if 'CN' in (o,x) else 'incomplete' if missing else 'routine')
out=list(map(route,rows))
assert [r['review'] for r in out]==['priority','priority','incomplete','incomplete','routine','priority']
assert [r['request'] for r in out]==[[],[],['origin'],['spec'],[],['export','spec']]
assert route(('002','VN','US','S2'))['review']=='routine'
print(json.dumps(dict(feed_sha256=hashlib.sha256(feed).hexdigest(),source=url,updated=entry.findtext('{*}updated'),source_scope='Tribunal-authored Atom summary only',candidate_mailto_count=page.lower().count('mailto:'),fictional_rows=rows,answer=out,changed_002='routine'),indent=2))
