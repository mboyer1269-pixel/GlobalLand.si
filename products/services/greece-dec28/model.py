import csv,sys
from decimal import Decimal as D, ROUND_CEILING
from pathlib import Path
keys='scenario ooh_eur creator_eur pr_eur tv_eur production_eur kept_margin_eur cancel_share cancel_loss_eur'.split()
def run(row):
    if len(row)!=len(keys) or not row[0].strip(): raise ValueError('Check scenario and column count')
    v=list(map(D,row[1:]))
    if any(not x.is_finite() or x<0 or x>100000000 or x.as_tuple().exponent < -4 for x in v): raise ValueError('Use finite nonnegative values up to 100 million with at most four decimal places')
    total=sum(v[:5]); margin,cancel,loss=v[5:]
    if cancel>1 or total<=0: raise ValueError('Check cancellation fraction and spend')
    net=margin*(1-cancel)-loss*cancel
    return [row[0],total,net,int((total/net).to_integral_value(rounding=ROUND_CEILING)) if net>0 else 'unreachable']
if __name__=='__main__':
    with Path(sys.argv[1]).open(newline='',encoding='utf-8-sig') as f:
        rows=csv.reader(f)
        if next(rows,None)!=keys: raise ValueError('Unexpected input header')
        results=[run(r) for r in rows]
    if not results: raise ValueError('No scenarios')
    w=csv.writer(sys.stdout);w.writerow(['scenario','total_eur','expected_contribution_per_incremental_booking_eur','break_even_incremental_bookings']);w.writerows(results)
