"""Fictional QA exercise. Amounts are total integer cents for the stated period."""
from collections import Counter
fields=('currency','months','due_cents','ram_mib','order_code')
def compare(reference,display):
    tables=[]
    for rows in (reference,display):
        counts=Counter(r[0] for r in rows)
        if any(not k or n!=1 for k,n in counts.items()):return ['HOLD ambiguous plan ID']
        if any(len(r)!=6 for r in rows):return ['HOLD unexpected columns']
        tables.append({r[0]:r[1:] for r in rows})
    a,b=tables
    result=[]
    for key in sorted(a.keys()|b.keys()):
        if key not in b:result.append(key+' missing from display')
        elif key not in a:result.append(key+' absent from reference')
        else:
            for name,x,y in zip(fields,a[key],b[key]):
                if x!=y:result.append(f'{key} {name} expected {x} displayed {y}')
    return result
if __name__=='__main__':
    base=[('001','CAD',1,1200,2048,'M1'),('002','CAD',12,12000,4096,'Y2')]
    changed=[('002','CAD',1,1000,4096,'M1'),('001','CAD',1,1200,2048,'Y2')]
    assert compare(base,base[::-1])==[]
    assert compare(base,base+[base[0]])==['HOLD ambiguous plan ID']
    assert compare(base,base[:1])==['002 missing from display']
    assert compare(base[:1],base)==['002 absent from reference']
    issues=compare(base,changed)
    assert [s.split()[:2] for s in issues]==[['001','order_code'],['002','months'],['002','due_cents'],['002','order_code']]
    print(*issues,sep=chr(10))
