import re,html,json,hashlib
from pathlib import Path
p=Path('products/research/bearing-jan01')
pages={}
for n in ['home','terms','trade']:
 raw=(p/(n+'.html')).read_bytes()
 h=raw.decode(errors='replace')
 t=' '.join(html.unescape(re.sub('<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ',h))).split())
 pattern=r'(?i)\b(?:affiliat\w*|referr\w*|publisher\w*|commission\w*|partners?hips?|cashback|influencer\w*|payout\w*|revenue shar\w*)\b'
 pages[n]=dict(sha256=hashlib.sha256(raw).hexdigest(),matches=[t[max(0,m.start()-35):m.end()+45] for m in re.finditer(pattern,t)],links=[s for s in re.findall(r'href=["\x27]([^"\x27]+)',h,re.I) if re.search(pattern,s)])
 print(n,str(pages[n])[:450])
 if n=='trade': assert 'Free UK delivery over £100' in t and '30-day net credit account' in t
assert all(not v['matches'] and not v['links'] for v in pages.values())
for k,u in zip(pages,['/','/info/terms-and-conditions-66','/info/trade-application-71']): pages[k]['url']='https://www.bearingboys.co.uk'+u
s=Path('products/services/uk-quantity-break')
assert '10+: £1.88 25+: £1.77' in (s/'retailer-delivery-evidence.json').read_text()
assert '£3.95' in (s/'threshold-window.md').read_text()
def total(b,q,threshold):
 goods=b+q*(188 if q==24 else 177)
 return goods+395*(goods<threshold)
changes={}
for minimum in (24,25):
 rows=[]
 for b in range(10001):
  a,c=[min(range(minimum,28),key=lambda q:total(b,q,t)) for t in (10000,10001)]
  if a!=c: rows.append([b,a,c,total(b,a,10000),total(b,c,10001)])
 changes[minimum]=rows
print(changes)
(p/'sensitivity.json').write_text(json.dumps(dict(captures=pages,columns=['other_pence','qty_at_least','qty_over','best_total_at_least_pence','best_total_over_pence'],changed_by_minimum=changes),indent=2,ensure_ascii=False))