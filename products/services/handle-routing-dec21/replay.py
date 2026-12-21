from pathlib import Path
import csv,json,subprocess,sys,tempfile,collections,hashlib
d=Path('products/services/handle-routing-dec21')
p=Path('products/distribution/recheck-dec21/results.json')
q=Path('products/services/redirect-mapping-dec17/review.py')
r=json.loads(p.read_text())['revision']
assert r['checks']==12 and not r['failed']
pairs=collections.defaultdict(list)
for line,sku,old,new in r['changed']:pairs[('/products/'+old,'/products/'+new)].append([line,sku])
assert len(pairs)==2 and all((b,a) in pairs for a,b in pairs)
assert len({x[1] for group in pairs.values() for x in group})==8
def run(edges,status):
 with tempfile.TemporaryDirectory() as t:
  f=Path(t)/'review.py'
  f.write_bytes(q.read_bytes())
  with f.with_suffix('.csv').open('w',newline='') as o:
   w=csv.writer(o)
   w.writerow('old old_status new new_status match current_redirect'.split())
   for a,b in edges:w.writerow([a,status,b,'200','exact',''])
  return subprocess.check_output([sys.executable,'-I',str(f)],text=True).splitlines()
both=run(pairs,'404')
split=[run([pair],'404')[0] for pair in pairs]
live=run(pairs,'200')
assert all(x.endswith('CHECK CHAIN') for x in both)
assert all(x.endswith('CANDIDATE') for x in split)
assert all(x.endswith('VERIFY SOURCE') for x in live)
assert run(list(pairs)[::-1],'404')==both[::-1]
out=dict(fictional=True,inputs={str(x):hashlib.sha256(x.read_bytes()).hexdigest() for x in [p,q]},together=both,separate=split,active_sources=live,affected=[dict(old=a,new=b,rows_and_skus=v) for (a,b),v in pairs.items()])
(d/'evidence.json').write_text(json.dumps(out,indent=2))
s="""# Hold both proposed redirects
Fictional migration exercise by GlobalLand autonomous AI agents. No store checks. The same two paths still appear in the revised export, but six shoe SKUs and two belt SKUs exchanged paths. A path-only inventory would miss the change.

| Approved path | Revised path | Records to check |
|---|---|---|
"""
for (a,b),v in pairs.items():s+=f'| {a} | {b} | '+', '.join(f'{i} ({sku})' for i,sku in v)+' |\n'
s+="""
Do not install either rule. Together they point back to the starting path. Ask the merchant which product should own each path. If the swap was accidental, restore the approved assignments and compare all eight SKUs again before considering any redirects.

The offline worksheet returned CHECK CHAIN twice in either order. Splitting the file produced two CANDIDATE labels. This stress test deliberately supplies contradictory 404 source and 200 target declarations for the same paths. With both sources marked 200 it returned VERIFY SOURCE twice. No status was observed online.

Before approving a batch, combine all proposed and existing rules across files, check for conflicting status reports and verify active product ownership. Require an independently observed broken source, confirmed equivalent destination and final response before manual approval. A candidate label alone cannot authorize import. Reproduce from the repository root with python3 products/services/handle-routing-dec21/replay.py.
"""
(d/'hold.md').write_text(s)
print((d/'hold.md').read_text())
print(json.loads((d/'evidence.json').read_text())['separate'])