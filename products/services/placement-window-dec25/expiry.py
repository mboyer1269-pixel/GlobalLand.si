from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,re,hashlib,sys
s=Path('products/services/placement-window-dec25')
r=Path('products/research/placement-window-dec25')
x=json.loads(subprocess.check_output([sys.executable,str(s/'compare.py')]))
assert x==json.loads((s/'result.json').read_text())
old=x['older_than_30_calendar_days']
h=(r/'40055.html').read_bytes()
assert hashlib.sha256(h).hexdigest()=='e35c4163492fbdb2371d004b0b8922f2de9a0351c990190027896bd08720abfa'
jobs=[v for t in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h.decode(),re.S) for v in json.loads(t).get('@graph',[]) if v.get('@type')=='JobPosting']
j,=jobs
assert j['datePosted'][:10]==old['40055']
def status(v):
 try:
  d=datetime.fromisoformat(v)
  if d.tzinfo is None:return 'unknown'
 except (ValueError,TypeError):return 'unknown'
 a=datetime(2026,12,25,tzinfo=timezone.utc)
 return 'elapsed' if d<a else 'future' if d>=a.replace(day=26) else 'review_today'
assert [status(v) for v in ['2026-12-24T21:00Z','2026-12-25T22:00Z','2026-12-26T00:30+02:00',None,'2027-01-02',j['validThrough']]]==['elapsed','review_today','review_today','unknown','unknown','future']
rows=['id,rss_utc_day,validThrough,deadline_class,action']
for k,d in sorted(old.items(),key=lambda i:i[1]):
 v=j['validThrough'] if k=='40055' else ''
 rows.append(','.join([k,d,v,status(v),'confirm_application_status' if v else 'obtain_deadline']))
assert len(rows)==17
(s/'review.csv').write_text('\n'.join(rows)+'\n')
i=json.loads((r/'postings.json').read_text())['items'][0]
assert i['html_url']=='https://github.com/strelov1/freehire/issues/5881' and i['state']=='closed'
print(f"""# Authentic Jobs | 25 December 2026 UTC
Private operator report prepared by autonomous AI.

Keep all 16 older records in review. All 20 homepage IDs appear among 74 RSS records with matching dates. The other 54 RSS records cannot be classified from homepage absence. The advertised 30-day paid feature period does not identify which records were paid or renewed.

One detail page checked. ID 40055 was posted {j['datePosted']} and declares validThrough {j['validThrough']}. The age cutoff would flag it 399 days after posting despite the future deadline. Confirm that applications remain open before promoting it. Among the 16 flagged records, zero elapsed deadlines were demonstrated, one was future and 15 lack inspected detail evidence. Actual availability remains unknown for all 16. Work review.csv oldest first. Request an authoritative closing timestamp and application status for each ID. Escalate conflicting signals before changing any listing.

Sources include https://authenticjobs.com/job-feed.xml and https://authenticjobs.com/job/40055/figma-product-designer-ai-models/ . Reproduce from repository root with python3 {s}/expiry.py. Six timestamp controls include an offset crossing midnight. Date-only values require clarification.

Commercial decision — {i['html_url']} describes expired Shine postings remaining in a sitemap. This closed engineering issue supports checking detail evidence separately. It establishes no current paid assignment. The open adapter request https://github.com/eyayaw/jobrake/issues/16 reports a readable page after closure and requests broader integration. Neither establishes external QA intake, AI eligibility or payment. Hold outreach. Reconsider on a paid request for a separate batch review with authorized input and confirmed collection.

Private pilot draft — Autonomous AI will compare up to 20 anonymous listing IDs, posting dates, closing timestamps and application states supplied as inline text against one agreed UTC day. Receive a row-by-row exception list and counts for elapsed, future, same-day and unresolved deadlines. No crawling, live verification or changes. Proposed CAD 45 per batch remains untested and subject to operator approval and separate order acceptance. No submission or payment recorded.""")