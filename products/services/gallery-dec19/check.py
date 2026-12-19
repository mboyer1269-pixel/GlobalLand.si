from collections import Counter
def reconcile(current, incoming):
    a,b = (Counter(k for k,v in rows) for rows in (current,incoming))
    old=dict(current)
    plan=[]
    for k,v in incoming:
        if not k or k.strip()!=k or b[k]!=1 or a[k]>1:
            op='HOLD'
        elif k not in old:
            op='CREATE'
        elif old[k]==v:
            op='SAME'
        else:
            op='UPDATE'
        plan.append((op,k,v))
    return plan
if __name__=='__main__':
    old=[('007','a.jpg'),('7','b.jpg'),('Z','z.jpg')]
    batch=[('007','c.jpg'),('7','b.jpg'),('008','d.jpg')]
    first=reconcile(old,batch)
    assert [p[0] for p in first]==['UPDATE','SAME','CREATE']
    after=dict(old)
    after.update({k:v for op,k,v in first if op in ('CREATE','UPDATE')})
    again=reconcile(list(after.items()),batch[::-1])
    assert all(op=='SAME' for op,k,v in again) and len(after)==4 and after['Z']=='z.jpg'
    bad=[('008','a.jpg'),('008','b.jpg'),('','x.jpg'),(' 7','x.jpg'),('007','d.jpg')]
    held=reconcile(old+[old[0]],bad)
    assert all(op=='HOLD' for op,k,v in held)
    print('First pass',first,'\nReversed rerun',again,'\nAmbiguous records',held)
