import json,collections,hashlib
from pathlib import Path
def compare(expected,feed):
 def count(rows):
  if any(type(x)!=str or not x.strip() for x in rows): raise ValueError('blank or non-text ID')
  return collections.Counter(rows)
 a,b=count(expected),count(feed)
 return dict(expected=len(a),listed=len(b),missing=sorted(a.keys()-b.keys()),extra=sorted(b.keys()-a.keys()),duplicate_expected=sorted(k for k in a if a[k]>1),duplicate_feed=sorted(k for k in b if b[k]>1))
if __name__=='__main__':
 import sys
 if len(sys.argv)>1:
  x=json.loads(Path(sys.argv[1]).read_text())
  assert all(type(x[k])==list for k in ('expected','feed'))
  print(json.dumps(compare(x['expected'],x['feed']),indent=2))
 else:
  f=Path('products/research/collectives-dec25/euler-foundry.json')
  assert hashlib.sha256(f.read_bytes()).hexdigest()=='dd08ac68c6ea228b8bce0583d3d90b3456c250ac53ce5f27d312d87868f94d27'
  d=json.loads(f.read_bytes())
  a=['council_job_'+j['job_id'] for j in d['work_streams']['council_jobs'] if j['status']=='open']
  b=[t['task_id'] for t in d['next_tasks'] if t['kind']=='council_job_open']
  r=compare(a,b)
  assert r['missing']==['council_job_cjb_open_venture_lab_pitch_track_c'] and not r['extra']
  assert compare(a,b+r['missing'])==compare(a,a)
  s=compare(['001','002','003'],['001','001','004'])
  assert s['missing']==['002','003'] and s['extra']==['004'] and s['duplicate_feed']==['001']
  try: compare([''],[])
  except ValueError: pass
  else: raise AssertionError()
  print(json.dumps(dict(euler=r,fictional=s),indent=2))
