import csv,json,hashlib
from pathlib import Path
src=Path('products/research/merchant-id-dec26/inputs.html')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='8c34f75acfe0cd294d773c52ded9cc1578c03901d376e6ef8b882672472528bf'
def ids(path):
 with open(path,newline='',encoding='utf8') as f:return [r['sku'] for r in csv.DictReader(f)]
a=ids('products/services/marketplace-formats-dec26/productos.csv')
b=ids('products/services/schema-fit-dec26/changed.csv')
assert a==['0007','0012'] and b==['7','0012']
def norm(x):return 'es~ES~'+' '.join(t for t in x.split(' ') if t)
def compare(old,new):
 left={norm(x) for x in old}
 groups={}
 for x in new:groups.setdefault(norm(x),[]).append(x)
 return dict(absent=sorted(left-groups.keys()),unexpected=sorted(groups.keys()-left),ambiguous={k:v for k,v in groups.items() if len(v)>1})
cases={'reordered':compare(a,a[::-1]),'zeros':compare(a,b),'spaces':compare(['A B'],[' A B ','A  B']),'padded':compare(a,[' 0007 ',a[1]])}
assert cases['zeros']==dict(absent=['es~ES~0007'],unexpected=['es~ES~7'],ambiguous={})
assert cases['spaces']['ambiguous']=={'es~ES~A B':[' A B ','A  B']}
assert all(not any(cases[k].values()) for k in ('padded','reordered'))
print(json.dumps(cases,indent=2))
