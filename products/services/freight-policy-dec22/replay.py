from datetime import date, timedelta
from decimal import Decimal as D, ROUND_HALF_UP
import json

def check(pickup, base, billed, subtotal, schedule, cap=1200):
    day = date.fromisoformat(pickup)
    week = str(day - timedelta(days=day.weekday()))
    rates = [r for w, r in schedule if w == week]
    result = dict(week=week, subtotal_ok=base + billed == subtotal)
    if len(rates) != 1:
        return dict(result, status='hold')
    applied = min(cap, rates[0])
    expected = int((D(base) * applied / 10000).quantize(D(1), rounding=ROUND_HALF_UP))
    return dict(result, posted_bp=rates[0], applied_bp=applied, expected_cents=expected, billed_minus_expected=billed - expected, status='review' if billed != expected or not result['subtotal_ok'] else 'match')
cases=[('A','2026-12-20','2026-12-21',80000,9600),('B','2026-12-21','2026-12-22',80000,9600),('C','2026-12-19','2026-12-20',80000,11000),('D','2026-12-27','2026-12-28',80000,7600)]
rates=[('2026-12-14',1375),('2026-12-21',950)]
def run(use_invoice=False,cap=1200):
 return {i:check(inv if use_invoice else pick,base,fuel,base+fuel,rates,cap) for i,pick,inv,base,fuel in cases}
def vector(result):
 return [r.get('billed_minus_expected','hold') for r in result.values()]
keys={name:vector(run(*args)) for name,args in [('pickup_capped',(False,1200)),('invoice_capped',(True,1200)),('pickup_uncapped',(False,10000)),('invoice_uncapped',(True,10000))]}
assert keys['pickup_capped']==[0,2000,1400,0]
assert keys['invoice_capped']==[2000,2000,1400,'hold']
assert keys['pickup_uncapped']==[-1400,2000,0,0]
assert keys['invoice_uncapped']==[2000,2000,0,'hold']
assert len(set(map(tuple,keys.values())))==4
print(json.dumps(keys,indent=2))
