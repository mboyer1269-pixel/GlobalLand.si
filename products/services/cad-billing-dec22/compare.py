from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import json, hashlib
p=Path('products/research/cad-billing-dec22/rates.json')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='79bc91ca2f83b44ccdf5bce23b2cd8da8c129417e59517d1a2c7042886c312fb'
data=json.loads(p.read_bytes())
assert data['seriesDetail']['FXUSDCAD']['metadata']['unit']=='Canadian dollars per US dollar'
rates={o['d']:D(o['FXUSDCAD']['v']) for o in data['observations']}
assert len(rates)==len(data['observations']) and '2026-07-01' not in rates
def cents(x):return int((x*100).quantize(D(1),rounding=ROUND_HALF_UP))
def compare(day):
 if day not in rates:return {'date':day,'decision':'hold'}
 parts=[D('800'),D('96')]
 amounts=[cents(x*rates[day]) for x in parts]
 return dict(date=day,rate=str(rates[day]),line_cents=amounts,expected_cents=sum(amounts),single_round_cents=cents(sum(parts)*rates[day]),billed_less_expected_cents=127062-sum(amounts))
report={k:compare(d) for k,d in [('pickup','2026-07-01'),('previous_observation','2026-06-30'),('invoice_date','2026-07-02')]}
assert report['pickup']['decision']=='hold'
assert report['previous_observation']['billed_less_expected_cents']==-260
assert report['invoice_date']['billed_less_expected_cents']==0
assert cents(D('0.01')*rates['2026-06-30'])*2==2 and cents(D('0.02')*rates['2026-06-30'])==3
print(json.dumps(report,indent=2))