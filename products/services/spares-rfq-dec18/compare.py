# Original fictional acceptance cases. Integer CAD cents, whole packs only.
def compare(qty, offers):
    if type(qty)!=int or qty<1 or not offers:
        raise ValueError('request')
    rows=[]
    seen=set()
    for vendor,part,currency,pack,price,minimum,freight in offers:
        if not vendor or vendor in seen or part!='007' or currency!='CAD' or any(type(x)!=int for x in (pack,price,minimum,freight)) or min(pack,price,minimum)<1 or freight<0:
            raise ValueError('confirm terms before ranking')
        seen.add(vendor)
        count=max(minimum,(qty+pack-1)//pack)
        rows.append((count*price+freight,vendor,count,count*pack-qty))
    return sorted(rows)
if __name__=='__main__':
    a=('A','007','CAD',12,960,1,500)
    b=('B','007','CAD',5,450,1,0)
    for n,want in [(13,[(1350,'B',3,2),(2420,'A',2,11)]),(60,[(5300,'A',5,0),(5400,'B',12,0)])]:
        assert compare(n,[a,b])==compare(n,[b,a])==want
        print(n,want)
    assert compare(13,[a,b[:5]+(6,0)])[0][1]=='A'
    print('13 with B minimum six packs',compare(13,[a,b[:5]+(6,0)]))
    for bad in [b[:3]+(0,)+b[4:],b[:-1]+(None,),('B','7')+b[2:],b[:2]+('USD',)+b[3:],a]:
        try: compare(13,[a,bad])
        except ValueError: continue
        raise AssertionError('unsafe ranking')
    print('5 invalid comparisons held')
