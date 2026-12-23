from datetime import datetime
from zoneinfo import ZoneInfo
from decimal import Decimal
import json
rows=[('A','t1','2026-08-01T03:59:59+00:00','100.00'),('A','t2','2026-08-01T03:59:59+00:00','-10.00'),('B','t3','2026-08-01T04:00:00+00:00','60.00')]
def july(zone,data):
    z=ZoneInfo(zone)
    start,end=[datetime(2026,m,1,tzinfo=z) for m in (7,8)]
    seen=set()
    times={}
    totals={}
    for key,tx,stamp,net in data:
        d=datetime.fromisoformat(stamp)
        if not key or not tx or tx in seen or d.utcoffset() is None or times.setdefault(key,d)!=d:
            raise ValueError('check identity or timing')
        seen.add(tx)
        if start<=d<end:
            totals[key]=totals.get(key,Decimal(0))+Decimal(net)
    return {k:str(v) for k,v in totals.items()}
a=july('UTC',rows)
b=july('America/Toronto',rows)
assert a=={} and b=={'A':'90.00'}
for bad in [rows[0],('A','t4',rows[2][2],'1.00'),('','t5',rows[0][2],'1.00')]:
    try: july('America/Toronto',rows+[bad])
    except ValueError: continue
    raise AssertionError(bad)
print(json.dumps(dict(JulyUTC=a,JulyToronto=b,held=['duplicate transaction','conflicting payout time','missing payout key'])))
