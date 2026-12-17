import csv,io
from collections import defaultdict
from itertools import product

def check(data, categories):
    rows=list(csv.DictReader(io.StringIO(data)))
    bysku=defaultdict(list)
    for r in rows: bysku[r['sku']].append(r)
    clean=set()
    out=[]
    for n,r in enumerate(rows,2):
        sku,item,size,brand=(r[k] for k in ('sku','item','size','branding'))
        if not sku.strip() or sku!=sku.strip() or len(bysku[sku])!=1: result='hold identifier'
        elif item not in categories: result='confirm item and branding scope'
        elif size not in ('S','M'): result='confirm size'
        elif brand!='branded': result='confirm branding'
        else: result='matches worksheet'; clean.add((item,size))
        out.append((n,sku,item,size,result))
    return out,sorted(set(product(categories,('S','M')))-clean)
