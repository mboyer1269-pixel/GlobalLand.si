"""Private fictional single-product-row control. Literal values only."""
from vendor_guard import compare

def check(old,new):
    try:
        vendor=compare(old,new)
    except ValueError:
        return ['confirm handle or vendor']
    for rows in (old,new):
        for r in rows:
            if set(r)!={'Handle','Price','Vendor'} or any(type(v)!=str or not v.strip() or v.strip()!=v for v in r.values()):
                return ['confirm row']
    a,b=({r['Handle']:r for r in rows} for rows in (old,new))
    if set(a)!=set(b) or 'shoe-01' not in a or len({k.casefold() for k in a})!=len(a):
        return ['confirm product set']
    holds=[k+' Vendor' for k,_ in vendor]
    for k in sorted(a):
        pair=a[k]['Price'],b[k]['Price']
        if k=='shoe-01':
            if pair[0]!='39.00': holds.append('stale source')
            if pair[1]!='42.00': holds.append('wrong target')
        elif pair[0]!=pair[1]: holds.append(k+' Price')
    return sorted(holds)

if __name__=='__main__':
    import json
    a=[dict(Handle='shoe-01',Price='39.00',Vendor='Example A'),dict(Handle='belt-02',Price='18.00',Vendor='Example B')]
    b=[dict(a[0],Price='42.00'),a[1]]
    cases={'approved':(a,b,[]),'wrong':(a,[dict(b[0],Price='420.00'),a[1]],['wrong target']),'stale':([dict(a[0],Price='38.00'),a[1]],b,['stale source']),'belt':(a,[b[0],dict(a[1],Price='19.00',Vendor='Other')],['belt-02 Price','belt-02 Vendor']),'duplicate':(a,b+b[:1],['confirm handle or vendor']),'missing':(a,b[:1],['confirm product set']),'blank':([dict(a[0],Handle=' '),a[1]],b,['confirm handle or vendor']),'omitted':(a,a,['wrong target']),'reordered':(a,b[::-1],[])}
    out={}
    for name,(x,y,expected) in cases.items():
        result=check(x,y)
        assert result==expected,(name,result)
        out[name]=result
    print(json.dumps(out,indent=2))
