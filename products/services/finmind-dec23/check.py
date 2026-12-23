from pathlib import Path
from datetime import date,timedelta
from statistics import pstdev,mean
import json,hashlib
p=Path('products/research/erp-payout-dec23')
f=(p/'files.json').read_bytes()
assert hashlib.sha256(f).hexdigest()=='c7d6fab3f8cd7d023ce8785d34f7ea5a5e4e23c49fade557ca379bd0cefb3404'
s=next(x['patch'] for x in json.loads(f) if x['filename'].endswith('/services/integrity.py'))
for token in ['months: int = 3','range(months + 3)','timedelta(days=30 * i)','/ len(monthly_nets)','z_score > 3.0']: assert token in s
for n in (6,10,11):
 a=[10000]+[100]*(n-1)
 z=abs(a[0]-mean(a))/pstdev(a)
 assert abs(z*z-(n-1))<1e-10 and (z>3)==(n>10)
 print(n,round(z,6),z>3)
months=[(date(2026,3,31)-timedelta(days=30*i)).strftime('%Y-%m') for i in range(6)]
assert months[:3]==['2026-03','2026-03','2026-01']
print(months)