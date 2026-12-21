from datetime import date,timedelta
from pathlib import Path
import json,hashlib
base=Path(__file__).parent
pricing=Path('products/research/podcast-dec21/pricing.html')
assert hashlib.sha256(pricing.read_bytes()).hexdigest()=='4594f8067b49b3eba11b3667109cbbddaa1e9ebfc2eb8c65b6541c14c402b4a8'
def plan(start,end,day,minutes,extras=0):
    assert start<end and 0<=day<7 and minutes>0 and extras>=0
    dates=[start+timedelta(days=i) for i in range((end-start).days) if (start.weekday()+i)%7==day]
    assert all(d.weekday()==day and start<=d<end for d in dates)
    total=len(dates)*minutes+extras
    return dict(start=str(start),renewal_excluded=str(end),first=str(dates[0]),last=str(dates[-1]),count=len(dates),minutes=minutes,extras=extras,total=total,balance=4320-total)
rows=[plan(date(y,1,d),date(y+1,1,d),4,m,x) for y,d,m,x in [(2027,1,83,0),(2027,2,83,0),(2027,1,81,0),(2027,2,83,5),(2028,1,83,0)]]
assert [r['balance'] for r in rows]==[-79,4,27,-1,4]
assert rows[0]['last']=='2027-12-31' and rows[1]['first']=='2027-01-08'
for y in (2027,2028):
    counts=[plan(date(y,1,1),date(y+1,1,1),i,83)['count'] for i in range(7)]
    assert sum(counts)==(date(y+1,1,1)-date(y,1,1)).days
out=base/'fridays.json'
out.write_text(json.dumps(rows,indent=2)+'\n')
print(out.read_text())