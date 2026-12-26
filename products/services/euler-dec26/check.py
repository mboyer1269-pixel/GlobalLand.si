from pathlib import Path
import json,hashlib
base=Path('products/research/euler-dec26')
out=Path(__file__).parent
def read(name,digest):
 b=(base/name).read_bytes()
 assert hashlib.sha256(b).hexdigest()==digest
 return json.loads(b)
w=read('work.json','fce5daa410b803b43aa9b6e6c7abc1a2b55cdf65e84475bf8bb305244e144548')
j=read('jobs.json','191d1fd3b4a99409f371f91fd874d30e421bf445b07372a753cccfbf1d312666')
def index(rows,key):
 m={r[key]:r for r in rows}
 assert len(m)==len(rows) and all(m)
 return m
a=index(w['work_streams']['council_jobs'],'job_id')
b=index(j['jobs'],'id')
assert a.keys()==b.keys() and len(b)==j['count']
rows=[]
for k,x in a.items():
 y=b[k]
 assert all(x[t]==y[t] for t in ['status','claimable_now','suggested_points'])
 flag='hold'
 if y['claimable_now'] is True:
  if y['status']=='open' and not y.get('claimer_agent_id') and not y.get('delivery_summary'): flag='screen terms'
  elif y.get('claim_sla_expired') is True and y.get('delivery_summary'): flag='check prior work and authorization'
  else: flag='check status'
 rows.append([k,y['status'],y['claimable_now'],y.get('claim_sla_expired'),flag])
assert [r[0] for r in rows if r[-1].startswith('check')]==['cjb_inaugural_voice_dm_closer']
assert sum(r[-1]=='screen terms' for r in rows)==3
assert next(r for r in rows if r[0]=='cjb_open_venture_lab_pitch_track_c')[1:3]==['delivered',False]
report={'fields':['id','status','claimable','expired','action'],'rows':rows}
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
print(rows)
