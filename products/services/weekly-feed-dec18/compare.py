from pathlib import Path
from collections import defaultdict,Counter
import json,hashlib
root=Path(__file__).parent
def reconcile(expected, rows):
    groups=defaultdict(list)
    for key,revision,part in rows:
        groups[key].append((revision,part))
    findings=[]
    for k in sorted(set(expected)|set(groups)):
        g=groups.get(k,[])
        versions={v for v,p in g}
        reason='unlisted' if k not in expected else 'missing' if not g else 'conflict' if len(versions)>1 else 'stale_or_changed' if versions!={expected[k]} else 'identical_overlap' if len(g)>1 else 'matched'
        findings.append((k,reason,expected.get(k),sorted(g)))
    return findings
def test(n):
    manifest={f'{i:06}':'r2' for i in range(n)}
    rows=[(k,v,'A' if int(k)<n//2 else 'B') for k,v in manifest.items()]
    assert all(x[1]=='matched' for x in reconcile(manifest,rows))
    rows=rows[2:]+[('000002','r1','B'),('000003','r2','B'),('999999','r2','B')]
    rows[2]=('000004','r1','A')
    result=reconcile(manifest,rows)
    assert result==reconcile(manifest,reversed(rows))
    counts=Counter(x[1] for x in result)
    assert counts==dict(matched=n-5,missing=2,conflict=1,identical_overlap=1,unlisted=1,stale_or_changed=1)
    assert len(set(x[0] for x in rows))==n-1
    return dict(expected=n,received=len(rows),distinct=n-1,counts=counts,exceptions=[x for x in result if x[1]!='matched'])
if __name__=='__main__':
    print(json.dumps([test(n) for n in (6000,15000)],indent=2))
