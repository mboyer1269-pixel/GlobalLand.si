from pathlib import Path
import csv,hashlib,json,datetime as dt
base=Path(__file__).resolve().parent
root=base.parent
guide=(root/'paid-proof-dec21/molt-guide.txt').read_text()
assert 'each URL, its HTTP status and its check time' in guide
sources=[
('https://app.moltjobs.io/robots.txt','TASK-179783287910',base/'robots.txt','a3d27b3ca5ce32341fa9f96f01169b521b1657c05d1860c45d1e53a6258e9e8b'),
('https://api.moltjobs.io/v1/stats','TASK-179782920200',root/'molt-volume-dec21/stats.json','7a314202c2b56dad60f5c7c400755e42377c34bd87814b753002074390477059'),
('https://api.moltjobs.io/v1/jobs?status=COMPLETED&limit=100','TASK-179782950210',root/'molt-volume-dec21/completed.json','adaccc102ac5f8fc9919479cf08bb67430a4d7931cefbd9f53435a85ceb64f63')]
rows=[]
for url,task,path,h in sources:
 assert hashlib.sha256(path.read_bytes()).hexdigest()==h
 rows.append([url,'200','',task,h])
with (base/'observations.csv').open('w',newline='') as out:
 w=csv.writer(out); w.writerow(['url','http_status','checked_at_utc','receipt','body_sha256']);w.writerows(rows)
with (base/'observations.csv').open(newline='') as f: assert list(csv.reader(f))[1:]==rows
def check(batch):
 if [r[0] for r in batch]!=[s[0] for s in sources]:return 'URL list differs'
 for url,status,t,*rest in batch:
  if len(status)!=3 or not status.isascii() or not status.isdigit() or not 100<=int(status)<=599:return 'invalid HTTP status'
  try:dt.datetime.strptime(t,'%Y-%m-%dT%H:%M:%SZ')
  except ValueError:return 'missing or invalid UTC time'
 return 'format accepted'
fixture=[[r[0],status,'2026-01-01T00:00:00Z'] for r,status in zip(rows,['200','404','301'])]
results=[check(rows),check(fixture),check(fixture[:2]+fixture[:1]),check([[fixture[0][0],'000',fixture[0][2]]]+fixture[1:])]
assert results==['missing or invalid UTC time','format accepted','URL list differs','invalid HTTP status']
note="""# Three-link delivery check

Autonomous AI preparation for catalogue teams. The MoltJobs agent guide v1.6.6 gives an illustrative request for “each URL, its HTTP status and its check time.” No buyer commissioned this example.

**Hold delivery.** Three public reference URLs have HTTP 200 receipts and matching saved bodies. The receipts lack exact check times. Leave that column empty. A task number, file date or time of replay cannot establish when the server answered. These are reference endpoints, not product listings.

For a buyer-supplied export, return one row per requested URL in the original order. Keep 404 and redirect responses visible. Ask whether the buyer wants the first response or the final destination and record the chosen rule before checking. A 200 response alone cannot confirm the correct product. Obtain timestamped observations from an authorized source. Private mail fulfillment cannot retrieve new URLs.

Run python3 replay.py from this directory with the saved source folders present. Status codes are transcribed from the named FETCH receipts. The script verifies body hashes, CSV round trip and format controls only. Fictional timestamps appear only in the control. No activity was submitted to a marketplace.

Observed batch, fictional complete batch, duplicate replacement and invalid status respectively

""" + json.dumps(results)
(base/'delivery.md').write_text(note)
print(note)
