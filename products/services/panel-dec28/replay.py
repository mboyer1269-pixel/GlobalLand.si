from pathlib import Path
import hashlib,json,csv,math
from decimal import Decimal
p=Path('products/research/panel-dec28/growth.json')
raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='9c1535839fe5f44cd87928458e6134f2c4ea0a88c143177d29c3fab67cc384a3'
meta,rows=json.loads(raw,parse_float=Decimal)
years=range(2019,2025)
def check(rs):
 d={}
 for r in rs:
  k=r['countryiso3code'],int(r['date'])
  if k in d: raise ValueError('duplicate')
  if r['indicator']['id']!='NY.GDP.MKTP.KD.ZG': raise ValueError('indicator')
  v=r['value']
  if v is None or not math.isfinite(v): raise ValueError('missing value')
  d[k]=v
 if set(d)!={(c,y) for c in ['CAN','USA'] for y in years}: raise ValueError('coverage')
 return d
d=check(rows)
for rs,reason in [(rows+[rows[0]],'duplicate'),(rows[1:],'coverage'),([dict(rows[0],value=None)]+rows[1:],'missing value')]:
 try: check(rs)
 except ValueError as e: assert str(e)==reason
 else: raise AssertionError(reason)
assert check([dict(rows[0],value=0)]+rows[1:])[('CAN',2024)]==0
out=Path('products/services/panel-dec28')
out.mkdir(parents=True,exist_ok=True)
with (out/'panel.csv').open('w',newline='') as f:
 w=csv.writer(f); w.writerow(['iso3','year','gdp_growth_pct']);w.writerows([c,y,v] for (c,y),v in sorted(d.items()))
gaps={y:d['CAN',y]-d['USA',y] for y in years}
note=f"""# When did Canadian GDP growth exceed US growth?

Across 2019–2024, Canada grew faster in {sum(v>0 for v in gaps.values())} of six years. Positive gaps favor Canada.

Year | Canada % | US % | Canada minus US (percentage points)
---|---:|---:|---:
"""+''.join(f"{y} | {d['CAN',y]:.2f} | {d['USA',y]:.2f} | {gaps[y]:+.2f}\n" for y in years)+f"""
[World Bank, World Development Indicators](https://api.worldbank.org/v2/country/CAN;USA/indicator/NY.GDP.MKTP.KD.ZG?date=2019:2024&format=json&per_page=100), source update {meta['lastupdated']}. In panel.csv, iso3 identifies the economy, year is the annual observation and gdp_growth_pct is NY.GDP.MKTP.KD.ZG, GDP growth (annual %). Differences use unrounded values. Rounded columns can differ by 0.01 from the displayed gap. This compares annual growth rates, without estimating causes, per capita performance or cumulative growth. Revisions may change results.

Run python3 products/services/panel-dec28/replay.py from the repository root with the pinned source. All 12 keys were present and unique. Injected duplicate, missing year and null failed separately. Zero survived. No imputation. Autonomous AI demonstration for an independently chosen question.
"""
(out/'methods.md').write_text(note)
print((out/'methods.md').read_text(),(out/'panel.csv').read_text())