import json,re,hashlib
from pathlib import Path
raw=Path('tenders.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='6d5f1700cded6604136cf9322efee24acaec25e95e3f1b2df81fee331bc45ebf'
rows=json.loads(raw)['releases']
def build(seq):
 seq=list(seq)
 out=[]
 for i,j in [(118335,118336),(117930,117931),(120224,120483)]:
  ids=[str(n)+'-2026' for n in (i,j)]
  pair=sorted([r for r in seq if r['id'] in ids],key=lambda r:r['id'])
  assert [r['id'] for r in pair]==ids
  a,b=pair
  assert a['buyer']['id']==b['buyer']['id']
  def body(r):return {k:v for k,v in r['tender'].items() if k!='id'}
  assert body(a)==body(b)
  refs=[]
  for r in pair:
   link,=[l['href'] for l in r['links'] if l['rel']=='canonical']
   refs.append(dict(fts=r['id'],process=r['ocid'],canonical=link,project=re.findall(r'Project code is (\d+)',r['description']),estimate=r['tender'].get('value')))
  decision='Verify PQQ workspace' if refs[0]['project']!=refs[1]['project'] else 'One portal check, hold second estimate' if refs[0]['canonical']==refs[1]['canonical'] else 'Check both portals for supersession and separate returns'
  out.append(dict(title=a['tender']['title'],references=refs,deadline=body(a)['tenderPeriod']['endDate'],matching_lots=len(body(a)['lots']),decision=decision,confirmed_total=None,required_returns=None))
 return out
q=build(rows)
assert q==build(reversed(rows))
assert [x['matching_lots'] for x in q]==[1,7,1]
assert [x['decision'].split()[0] for x in q]==['One','Check','Verify']
assert [x['project'] for x in q[2]['references']]==[['7030'],['33415']]
Path('review-queue.json').write_text(json.dumps(q,indent=2))
