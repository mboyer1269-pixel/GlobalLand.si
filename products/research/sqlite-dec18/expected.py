from collections import defaultdict
from hashlib import sha256
import json

def expected(rows):
    groups = defaultdict(list)
    for path, inode, data in rows:
        groups[sha256(data).digest()].append((path, inode, len(data)))
    duplicates = [g for g in groups.values() if len(g)>1]
    return dict(paths=len(rows), logical_bytes=sum(len(r[2]) for r in rows),
                duplicate_paths=[sorted(x[0] for x in g) for g in duplicates],
                redundant_bytes=sum((len({x[1] for x in g})-1)*g[0][2] for g in duplicates))

a=('a',1,b'abcd')
link=('link',1,b'abcd')
b=('b',2,b'abcd')
changed=('b',2,b'wxyz')
c=('c',3,b'xy')
cases=[[a,b,link,c],[a,changed,link,c],[a,changed,c]]
results=[expected(rows) for rows in cases]
assert [(r['paths'],r['logical_bytes'],r['duplicate_paths'],r['redundant_bytes']) for r in results]==[(4,14,[['a','b','link']],4),(4,14,[['a','link']],0),(3,10,[],0)]
print(json.dumps(results,indent=2))
