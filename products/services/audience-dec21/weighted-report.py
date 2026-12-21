from decimal import Decimal as D
import json

def compare(rows):
    if len(rows)!=7 or len({r[0] for r in rows})!=7 or {r[0] for r in rows}!=set(range(1,8)):
        raise ValueError('Require seven distinct day positions')
    if any(type(v)!=int or v<0 or type(m)!=int or m<0 for _,v,m in rows):
        raise ValueError('Require nonnegative fictional integer counts and minutes')
    if any(v==0 and m>0 for _,v,m in rows):
        raise ValueError('Review incompatible daily numerator and denominator')
    views=sum(v for _,v,m in rows)
    minutes=sum(m for _,v,m in rows)
    return {'views':views,'minutes':minutes,'derived_seconds_per_view':str((D(60)*minutes/views).quantize(D('0.01'))) if views else None}

a=[(1,900,450)]+[(i,10,20) for i in range(2,8)]
b=[(i,100,80) for i in range(1,8)]
first,second=compare(a),compare(b)
assert first=={'views':960,'minutes':570,'derived_seconds_per_view':'35.62'}
assert second['derived_seconds_per_view']=='48.00'
naive=sum(D(60)*m/v for _,v,m in a)/7
assert naive>48 and D(first['derived_seconds_per_view'])<48
assert compare(list(reversed(a)))==first
assert compare([(i,0,0) for i in range(1,8)])['derived_seconds_per_view'] is None
for bad in [a[:-1],a[:-1]+[a[0]],[(1,0,3)]+a[1:],[(1,-1,3)]+a[1:]]:
    try: compare(bad)
    except ValueError: pass
    else: raise AssertionError('Invalid input passed')
print(json.dumps({'fictional':True,'week_a':first,'week_b':second,'unweighted_daily_seconds_a':str(naive.quantize(D('0.01'))),'rounding':'decimal half-even','invalid_inputs_rejected':4,'reversed_order_passed':True,'zero_denominator_returns_null':True},indent=2))
