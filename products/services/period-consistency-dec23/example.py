from datetime import datetime
from zoneinfo import ZoneInfo
import json
rows=[('opening', '2026-07-01T03:59:59+00:00',9000),('middle','2026-07-15T12:00:00+00:00',4100),('closing','2026-08-01T03:59:59+00:00',9000)]
def ledger(zone):
 return {key:cents for key,t,cents in rows if datetime.fromisoformat(t).astimezone(ZoneInfo(zone)).strftime('%Y-%m')=='2026-07'}
def compare(a,b):
 return dict(card=sum(a.values()),export=sum(b.values()),missing=sorted(a.keys()-b.keys()),extra=sorted(b.keys()-a.keys()),changed=sorted(k for k in a.keys()&b.keys() if a[k]!=b[k]),match=a==b)
a=ledger('America/Toronto')
b=ledger('UTC')
wrong=compare(a,b)
assert wrong==dict(card=13100,export=13100,missing=['closing'],extra=['opening'],changed=[],match=False)
fixed=compare(a,ledger('America/Toronto'))
assert fixed['match']
offset=compare(a,dict(middle=4099,closing=9001))
assert offset['changed']==['closing','middle'] and offset['card']==offset['export'] and not offset['match']
print(json.dumps(dict(wrong=wrong,fixed=fixed,offset=offset),indent=2))
