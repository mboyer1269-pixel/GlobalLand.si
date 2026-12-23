import csv,json,hashlib
from pathlib import Path
src=Path('products/research/wp-contract-dec23')
out=Path(__file__).parent
raw=(src/'cutover.csv').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='9f4ed6879825692703dae87a873db3d3153563b37b999c323dee59fac9a6ed5b'
rows=list(csv.DictReader((src/'cutover.csv').open()))
expected={r['old_url']:r['proposed_url'] for r in rows}
assert len(expected)==len(rows)==43 and all(k==v for k,v in expected.items())
a,b=[r['old_url'] for r in rows if r['observed_self_canonical_title']]
def check(records):
 groups={}
 for old,final,canonical in records: groups.setdefault(old,[]).append((final,canonical))
 issues=[]
 for old in sorted(set(groups)|set(expected)):
  pairs=groups.get(old,[])
  if old not in expected: reason='unexpected source'
  elif not pairs: reason='missing observation'
  elif len(pairs)>1: reason='ambiguous observations'
  elif pairs[0][0]!=expected[old]: reason='wrong destination'
  elif pairs[0][1]!=expected[old]: reason='check canonical'
  else: continue
  issues.append(dict(source=old,expected=expected.get(old),observations=pairs,reason=reason))
 return issues
base=[(u,u,u) for u in expected]
swap=[(u,v,v) for u in expected for v in [{a:b,b:a}.get(u,u)]]
assert sorted(v for _,v,_ in swap)==sorted(expected)
tests={'unchanged':base,'crossed':swap,'canonical_only':[(u,u,b if u==a else u) for u in expected],'repeat':base+[base[0]],'incomplete':base[1:]}
results={name:check(data) for name,data in tests.items()}
assert [[r['reason'] for r in x] for x in results.values()]==[[],['wrong destination']*2,['check canonical'],['ambiguous observations'],['missing observation']]
(out/'controls.json').write_text(json.dumps(results,indent=2)+'\n')
print((out/'controls.json').read_text())