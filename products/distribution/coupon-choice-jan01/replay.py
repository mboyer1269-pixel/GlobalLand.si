from pathlib import Path
import re,html,hashlib,json,csv
p=Path('products/research/coupon-partner-jan01/')
d=Path('products/distribution/coupon-choice-jan01/')
def clean(name):
 s=(p/name).read_text()
 return ' '.join(html.unescape(re.sub('<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?</\1>',' ',s))).split())
rows=list(csv.DictReader(open('products/distribution/octolize-editorial-jan01/staging.csv')))
assert len(rows)==12
cases={}
for r in rows:
 g,c=map(int,[r['goods_cents'],r['coupon_cents']])
 b=r['minimum_basis']
 assert b in ('before','after') and b not in cases.setdefault((g,c),{})
 ok=(g if b=='before' else g-c)>=10000
 assert r['expected_free_available']==('yes' if ok else 'no') and int(r['expected_total_cents'])==g-c+(0 if ok else 395)
 cases[g,c][b]=ok
assert len(cases)==6 and all(len(v)==2 for v in cases.values())
s=clean('conditions.html')
for phrase in ['Cart Subtotal Free Version','Cart Total Premium Version','after any price modifications','before discounts are taken off']: assert phrase in s
assert 'first order only' in clean('terms.html') and 'No minimum required for payout' in clean('affiliate.html')
d.mkdir(parents=True,exist_ok=True)
with (d/'second-coupon.csv').open('w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['goods_cents','prior_discount_cents','remaining_cents','subtotal_expected','total_expected','subtotal_observed','total_observed'])
 for (g,c),v in cases.items(): w.writerow([g,c,g-c,*['yes' if v[k] else 'no' for k in ('before','after')],'',''])
out=list(csv.DictReader((d/'second-coupon.csv').open()))
diff=[r['goods_cents'] for r in out if r['subtotal_expected']!=r['total_expected']]
assert diff==['10499']
assert [r['goods_cents'] for r in out if int(r['remaining_cents'])==10000 and r['total_expected']=='yes']==['10000','10500']
report=dict(source_hashes={n:hashlib.sha256((p/n).read_bytes()).hexdigest() for n in ['conditions.html','terms.html','affiliate.html']},shipping_rows_checked=len(rows),coupon_cases=len(out),wrong_basis_detected_at_goods_cents=diff,store_test=None,application_sent=False,commission=None)
(d/'checks.json').write_text(json.dumps(report,indent=2))
print((d/'checks.json').read_text(),(d/'second-coupon.csv').read_text())