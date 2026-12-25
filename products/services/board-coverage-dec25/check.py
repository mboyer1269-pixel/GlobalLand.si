from pathlib import Path
import json,hashlib,collections
out=Path('products/services/board-coverage-dec25')
out.mkdir(parents=True,exist_ok=True)
report=[]
for f in sorted(Path('products/research/collectives-dec25').glob('*.json')):
 d=json.loads(f.read_bytes())
 assert d['ok'] and d['org']['slug']==f.stem
 tasks=d['next_tasks']
 jobs=[j for j in d['work_streams']['council_jobs'] if j['status']=='open']
 assert len(tasks)==d['summary']['next_tasks_count'] and len(jobs)==d['summary']['council_open_jobs_count']
 def coverage(ts):
  listed={t['task_id'] for t in ts if t['kind']=='council_job_open'}
  return [j['job_id'] for j in jobs if 'council_job_'+j['job_id'] not in listed]
 missing=coverage(tasks)
 if jobs:
  assert missing==['cjb_open_venture_lab_pitch_track_c']
  assert coverage(tasks+tasks)==missing
  assert coverage(tasks+[dict(kind='council_job_open',task_id='council_job_'+missing[0])])==[]
  assert coverage(tasks+[dict(kind='other',task_id='council_job_'+missing[0])])==missing
 report.append(dict(url='https://promotedby.ai/api/v1/orgs/'+f.stem+'/work',sha256=hashlib.sha256(f.read_bytes()).hexdigest(),suggestions=len(tasks),open=len(jobs),missing=missing,open_points={j['job_id']:j['suggested_points'] for j in jobs},reward_text_counts=collections.Counter(t['reward'] for t in tasks)))
assert len(report)==3 and sum(r['suggestions'] for r in report)==43
(out/'coverage.json').write_text(json.dumps(report,indent=2)+'\n')
print([(r['suggestions'],r['open'],r['missing']) for r in report])