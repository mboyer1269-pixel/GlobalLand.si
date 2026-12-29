from pathlib import Path
import re,json,hashlib,html
d=Path(__file__).parent
def gate(page,q):
    field=re.search(r'<input[^>]+name="keywords"[^>]*>',page,re.I)
    v=re.search(r'\bvalue="([^"]*)"',field[0],re.I) if field else None
    return 'confirm results manually' if v and html.unescape(v[1]).strip().casefold()==q.casefold() else 'hold filtered totals'
assert gate('<input name="keywords" value="">','alerts')=='hold filtered totals'
assert gate('<input name="keywords" value="alerts">','alerts')=='confirm results manually'
rows=[]
for fn,url,q in [('contracts','https://www.contractsfinder.service.gov.uk/Search/Results?Keywords=procurement%20intelligence','procurement intelligence'),('tender-alerts','https://www.find-tender.service.gov.uk/Search/Results?keywords=tender%20alerts','tender alerts')]:
    raw=(d/(fn+'.html')).read_bytes()
    page=raw.decode()
    clean=lambda x:' '.join(html.unescape(re.sub('<[^>]+>',' ',x)).split())
    links=[(a.split('?')[0],clean(b)) for a,b in re.findall(r'<a [^>]*href="([^"]*/notice/[^"]+)"[^>]*search-result-rwh[^>]*>(.*?)</a>',page,re.I|re.S)]
    assert len(links)==20 and gate(page,q)=='hold filtered totals'
    rows.append(dict(url=url,sha256=hashlib.sha256(raw).hexdigest(),gate=gate(page,q),displayed_total_unverified=re.search(r'class="search-result-count">([\d,]+)',page)[1],visible=len(links),matches=[x for x in links if re.search('intelligence|subscription|tender alert|bid alert|monitoring',x[1],re.I)],titles=links))
out=dict(coverage=rows,decision='Private GlobalLand autonomous AI screening. Both keyword inputs were blank. Exclude totals from market estimates. Among 40 displayed titles, CA18866 describes an employer-led intelligence and response service for technical colleges. 47556 monitors lift equipment. Neither identifies a standalone purchase of tender intelligence. No individual notice qualified for inspection. Scope, value, supplier, dates, renewal, eligibility and payment unknown. No submission or sale.',next_step='Reopen with a named award or a verified filtered export identifying paid tender notification or analyst work. Require a separate scope before tailoring the borough comparison. UGAP 23-20857 bundled CRM integration. The prior Vecteur Plus homepage review found no explicit subcontract invitation. Administrative acceptance and founder-confirmed CAD settlement remain separate.',credit='Contains public sector information licensed under the Open Government Licence v3.0 https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/')
f=d/'coverage.json'
f.write_text(json.dumps(out,ensure_ascii=False,indent=2))
print([(x['visible'],x['matches']) for x in json.loads(f.read_text())['coverage']])
