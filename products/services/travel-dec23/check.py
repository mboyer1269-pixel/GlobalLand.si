from pathlib import Path
import re, html, json, hashlib
from decimal import Decimal as D
from datetime import date
root=Path('products/research/travel-dec23')
sources=[]
for name,version,effective in [('oct',1563,'October 1, 2026'),('jan',1573,'January 1, 2027')]:
 raw=(root/(name+'.html')).read_bytes()
 t=' '.join(html.unescape(re.sub('<[^>]+>',' ',raw.decode())).split())
 section=t.split('Effective Date: '+effective)[1].split('For convenience')[0]
 assert 'Cents/km (taxes included)' in section and 'registration of the vehicle' in section
 rate=D(re.search(r'Ontario (\d+\.\d+) Prince Edward Island',section)[1])
 sources.append(dict(url=f'https://www.njc-cnm.gc.ca/directive/d10/v328/s1025/sv{version}/en',sha256=hashlib.sha256(raw).hexdigest(),effective=effective,cents_per_km=str(rate)))
assert [D(s['cents_per_km']) for s in sources]==[66,67]
def check(day,registration,km,export_cents):
 if day not in ('2026-12-31','2027-01-01') or registration!='ON' or type(km)!=int or km<=0 or type(export_cents)!=int: return {'status':'manual'}
 rate=D(sources[int(date.fromisoformat(day).year==2027)]['cents_per_km'])
 expected=int(km*rate)
 return dict(day=day,registration=registration,km=km,expected_cents=expected,export_cents=export_cents,variance_cents=export_cents-expected,status='match' if export_cents==expected else 'review')
rows=[check('2026-12-31','ON',200,13400),check('2027-01-01','ON',200,13200)]
assert [r['variance_cents'] for r in rows]==[200,-200]
assert sum(r['expected_cents'] for r in rows)==sum(r['export_cents'] for r in rows)==26600
clean=[check(r['day'],'ON',200,r['expected_cents']) for r in rows]
assert all(r['status']=='match' for r in clean)
holds=[check(*args) for args in [('2027-01-01','',200,13400),('2027-04-01','ON',200,13400),('2027-01-01','ON',-1,0)]]
assert all(r['status']=='manual' for r in holds)
print(json.dumps(dict(fictional=True,sources=sources,swapped=rows,corrected=clean,holds=holds),indent=2))