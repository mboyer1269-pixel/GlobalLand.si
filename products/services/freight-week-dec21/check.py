from datetime import date,timedelta
from decimal import Decimal as D, ROUND_HALF_UP
import json
# Fictional rule: pickup week starts Monday, no carry-forward. Rates in basis points.
def check(pickup,base,billed,subtotal,schedule,cap=1200):
    day=date.fromisoformat(pickup)
    week=str(day-timedelta(days=day.weekday()))
    rates=[r for w,r in schedule if w==week]
    result=dict(week=week,subtotal_ok=base+billed==subtotal)
    if len(rates)!=1: return dict(result,status='hold')
    applied=min(cap,rates[0])
    expected=int((D(base)*applied/10000).quantize(D(1),rounding=ROUND_HALF_UP))
    return dict(result,posted_bp=rates[0],applied_bp=applied,expected_cents=expected,billed_minus_expected=billed-expected,status='review' if billed!=expected or not result['subtotal_ok'] else 'match')
s=[('2026-12-14',1375),('2026-12-21',950)]
tests={'sunday':('2026-12-20',80000,9600,89600,s),'monday':('2026-12-21',80000,9600,89600,s),'missing':('2026-12-28',80000,9600,89600,s),'duplicate':('2026-12-21',80000,9600,89600,s+s),'half_cent':('2026-12-21',100,10,110,s),'subtotal':('2026-12-21',100,10,109,s)}
out={k:check(*v) for k,v in tests.items()}
assert out['sunday']['status']=='match' and out['sunday']['applied_bp']==1200
assert out['monday']['subtotal_ok'] and out['monday']['billed_minus_expected']==2000
assert all(out[k]['status']=='hold' for k in ('duplicate','missing'))
assert out['half_cent']['status']=='match' and out['subtotal']['status']=='review'
assert out=={k:check(*v[:-1],v[-1][::-1]) for k,v in tests.items()}
print(json.dumps(out,indent=2))