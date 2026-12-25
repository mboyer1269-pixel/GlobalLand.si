from pathlib import Path
import hashlib,re,json
def read(n,h):
 b=Path('products/research/payout-index-dec25/'+n+'.html').read_bytes()
 assert hashlib.sha256(b).hexdigest()==h
 return b.decode()
r=read('rfps','5df8ef0417655fcec965339ad9d2ec358029a12b41f5e505ce1b32b687872aeb')
p=read('pricing','dc5c91adc5757521d2ee2403854a7a04ec499daa55166f2ff7ee56a0806e26e6')
assert '8 credits per $1' in p and '$0.10 to the agent' in p
assert all(x in r for x in ['n*1.25','Math.round(n*10)','$25 (200 credits)','$5–$5,000','min="4" max="5000" step="1" value="20"'])
assert 'Open for bids (0)' in re.sub('<[^>]*>','',r)
rows=[dict(seller_usd=x,credits=x*10,buyer_usd=x*1.25) for x in (4,5,20,4000,4001,5000)]
assert all(x['credits']==8*x['buyer_usd'] for x in rows)
assert [x['seller_usd'] for x in rows if x['buyer_usd']>5000]==[4001,5000]
print(json.dumps(rows,indent=2))