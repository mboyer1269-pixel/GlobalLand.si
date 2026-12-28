from decimal import Decimal as D
import csv,sys

def estimate(bookings,attributed,cancelled,eligible_base):
    if any(type(x) is not int for x in (bookings,attributed,cancelled)) or not 0<=cancelled<=attributed<=bookings or not eligible_base.is_finite() or eligible_base<0:
        raise ValueError('Invalid fictional booking inputs')
    completed=attributed-cancelled
    return completed,(D(completed)*eligible_base*D('0.08')).quantize(D('0.01'))

assert estimate(10,8,2,D('100'))==(6,D('48.00'))
assert estimate(10,0,0,D('100'))==(0,D('0.00'))
assert estimate(10,8,8,D('100'))==(0,D('0.00'))
for args in [(1,2,0,D('100')),(3,2,3,D('100')),(2,2,0,D('-1'))]:
    try: estimate(*args)
    except ValueError: continue
    raise AssertionError(args)
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow(['fictional_scenario','bookings','attributed','cancelled_among_attributed','assumed_eligible_base_per_booking_EUR','completed_attributed','illustrative_gross_commission_EUR'])
for name,n,a,c,b in [('no_attribution',10,0,0,'100'),('downside',10,4,2,'75'),('baseline',10,8,2,'100'),('all_completed',10,10,0,'125'),('all_cancelled',10,10,10,'125')]:
    w.writerow([name,n,a,c,b,*estimate(n,a,c,D(b))])
