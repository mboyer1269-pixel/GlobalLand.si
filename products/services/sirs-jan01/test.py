from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
src=Path('products/research/sirs-jan01/notice.json').read_bytes()
assert sha256(src).hexdigest()=='9e7574f288c82050e913efd2a40a86b8979b6527ffc6d4edc90bc02930cc09c7'
a=json.loads(src)['results'][0]
d=a['donnees']
n=(json.loads(d) if isinstance(d,str) else d)['FNSimple']['initial']['natureMarche']
assert 'Migrer sans perte les données de la V2, photos comprises' in n['description'] and 'non' in n['lotsMarche']
def manifest(rows):
 return Counter((record,photo,sha256(payload).hexdigest()) for record,photo,payload in rows)
base=[('01','a',b'fiction A'),('1','b',b'fiction B')]
cases={'identique':base[::-1],'inversion':[('1','a',base[0][2]),('01','b',base[1][2])],'doublon':[base[0]]*2,'modification':[base[0],('1','b',b'changed')],'perte':base[:1]}
out={}
for name,rows in cases.items():
 old,new=manifest(base),manifest(rows)
 out[name]=dict(absents=list((old-new).elements()),ajouts=list((new-old).elements()))
 assert (old==new)==(name=='identique')
print({k:[len(x) for x in v.values()] for k,v in out.items()})
Path(__file__).with_name('result.json').write_text(json.dumps(out,indent=2))
