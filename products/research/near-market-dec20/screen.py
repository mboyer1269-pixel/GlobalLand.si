import json,re,sqlite3,hashlib,pathlib
P=pathlib.Path
db=sqlite3.connect(':memory:')
probes={'YEAR':"YEAR('2022-05-01')",'MONTH':"MONTH('2022-05-01')",'DATEADD':"DATEADD('year',1,'2022-05-01')",'DATE_SUB':"DATE_SUB('2022-05-01', INTERVAL 1 MONTH)",'DATE_TRUNC':"DATE_TRUNC('week','2022-05-01')",'NOW':'NOW()','INTERVAL':"'2022-05-01' - INTERVAL 1 YEAR"}
errors={}
for k,v in probes.items():
 try:db.execute('select '+v).fetchall()
 except sqlite3.OperationalError as e:errors[k]=str(e)
assert db.execute("select strftime('%Y','2022-05-01')").fetchone()==('2022',)
out={'sqlite':sqlite3.sqlite_version,'original_probes':probes,'errors':errors,'samples':{}}
keys=[]
for split,n in [('test',5851),('train',100000)]:
 b=P(split+'50.json').read_bytes();d=json.loads(b)
 assert d['num_rows_total']==n and [a['row_idx'] for a in d['rows']]==list(range(50))
 hits={};pairs=set()
 for a in d['rows']:
  assert not a.get('truncated_cells')
  r=a['row']; pairs.add(tuple(' '.join(r[k].split()) for k in ('sql_prompt','sql_context')))
  markers=[k for k in errors if re.search(r'\b'+k+(r'\s+\d' if k=='INTERVAL' else r'\s*\('),r['sql'],re.I)]
  if markers:hits[a['row_idx']]=markers
 keys.append(pairs)
 out['samples'][split]=dict(source=f'https://datasets-server.huggingface.co/rows?dataset=gretelai%2Fsynthetic_text_to_sql&config=default&split={split}&offset=0&length=50',sha256=hashlib.sha256(b).hexdigest(),reported=n,flagged=len(hits),indices=hits)
out['shared_pairs']=len(keys[0]&keys[1])
P('screen-results.json').write_text(json.dumps(out,indent=2))
print(out)