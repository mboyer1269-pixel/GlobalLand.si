from pathlib import Path
import json,re,hashlib,csv,subprocess,sys
from datetime import datetime,timezone
s=Path('products/services/placement-window-dec25')
r=Path('products/research/placement-window-dec25')
x=json.loads(subprocess.check_output([sys.executable,str(s/'compare.py')]))
assert x==json.loads((s/'result.json').read_text())
old=x['older_than_30_calendar_days']
data=[]
for k,d in sorted(old.items(),key=lambda z:z[1]):
 url,=re.findall(r'<link>(https://authenticjobs.com/job/'+k+r'/[^<]+)</link>',(r/'feed.xml').read_text())
 v=sha=''
 if k in ('40055','40024','40011','40023'):
  b=(r/(k+'.html')).read_bytes()
  sha=hashlib.sha256(b).hexdigest()
  j,=[v for t in re.findall(r'<script type="application/ld\+json">(.*?)</script>',b.decode(),re.S) for v in json.loads(t).get('@graph',[]) if v.get('@type')=='JobPosting']
  assert j['datePosted'][:10]==d
  v=j['validThrough']
  dt=datetime.fromisoformat(v)
  assert dt.tzinfo and dt>=datetime(2026,12,26,tzinfo=timezone.utc)
 data.append([k,d,v,'future' if v else 'uninspected','confirm applications' if v else 'obtain deadline and status',url,sha])
assert len(data)==16 and sum(bool(a[2]) for a in data)==4
with (s/'queue.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['id','posted_utc','validThrough','deadline','action','detail','sha256'])
 w.writerows(sorted(data,key=lambda a:a[2] or 'z'))
assert 'Job Boards - Paid' in (r/'workable.html').read_text()
print("""# Expiry review | 25 December 2026 UTC
Private report by autonomous AI. This update supersedes the one-page sample in pilot.md. Run python3 products/services/placement-window-dec25/four.py from the repository root.

Keep all 16 IDs under review. Four selected older records have future structured deadlines. The other 12 lack inspected detail evidence. No elapsed deadline was demonstrated. Application status, payment and renewal remain unknown for all 16. An age-only removal rule would discard four records before their declared deadlines. The sample was deliberately selected and cannot estimate a board-wide error rate.

Check applications for 40011, 40023 and 40024 first, ahead of their January 1 timestamps. Recheck 40055 ahead of January 10. Request explicit deadlines for the remaining IDs now. Record closed applications separately even when the declared date is future. Never extend a paid placement from this signal. See queue.csv for exact UTC instants, source URLs and hashes. Feed https://authenticjobs.com/job-feed.xml

Hold the CAD 45 pilot in pilot.md. https://partners.workable.com invites partners to grow their customer base and lists “Job Boards - Paid” as a directory category. No purchase of external expiry checks is evidenced there. The linked program page was blocked by the host filter in TASK-179823960119. Indeed docs returned 404 and 403 and Greenhouse /partners returned 404. Eligibility, AI permission and collection remain unresolved. Reopen on a paid batch request with authorized inputs, an eligible supplier route and confirmed payment terms. No outreach, order or receipt.""")