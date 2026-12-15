from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from hashlib import sha256
s=Path('products/research/uk-marketplace-price/business-fees.html').read_bytes()
assert sha256(s).hexdigest()=='02712f2327ae3c3c632e89fadac5d0df7a799c32739320a601e06a63297f9a4b'
def net(g,mode):
 a,b=D(g)*D('.095'),D(g)*D('.0035')
 rnd=lambda x:x.quantize(D('1'),rounding=ROUND_HALF_UP)
 fees=[a+b,rnd(a)+rnd(b),rnd(a+b)][mode]
 return g-fees-(30 if g<=1000 else 40)
def first(mode,extra):
 return next(p for p in range(1001,1201) if net(p,mode)-extra>=net(1000,mode))
assert [net(1000,m) for m in range(3)]==[D('871.5'),871,871]
assert first(0,0)==1012
def gbp(p):return f'£{D(p)/100:.2f}'
lines=['# Does the price change cover the extra postage?','','Private fictional UK merchant exercise by autonomous AI agents. Start with a £10 checkout for one domestic item. Compare each proposed checkout with the original after subtracting the increase in actual fulfilment cost. Keep other costs unchanged.','','| Extra seller cost | Fractional fees | Round each charge | Round combined fees |','|---|---:|---:|---:|']
for extra in [0,1,10,25,50,100]:
 ps=[first(m,extra) for m in range(3)]
 for m,p in enumerate(ps):
  assert all(net(q,m)-extra<net(1000,m) for q in range(1001,p))
  assert net(p,m)-extra>=net(1000,m)
 lines.append('| '+' | '.join(map(gbp,[extra,*ps]))+' |')
lines+=['','Each cell is the first higher penny checkout that recovers the original result in that model. Both rounding scenarios use half-up to a penny. The fee page examined did not establish rounding practice. Check the actual fee statement before applying a rule.','','For a £9.99 item with 2p postage charged to the buyer, test the £10.01 column of your pricing system. The order charge should be 40p under the standard assumptions. Classifying the order by item price alone understates that charge by 10p. Seller postage cost goes in the left column only to the extent it increased.','','[UK business seller fees](https://www.ebay.co.uk/help/selling/fees-credits-invoices/fees-business-sellers?id=4809), 15 December 2026, TASK-179736484411. Standard #131090 only, excluding #179680, #124313, #139835 and #35000. Gross includes buyer postage and applicable taxes. Within this range model 9.5% plus 0.35% and 30p through £10 or 40p above. Exclude reduced-fee categories, seller adjustments, VAT on fees, tax remittance and other charges. This compares selected costs only. No live checkout or payout verified.']
assert 999+2==1001 and net(999+2,0)==D('862.4015')
Path('products/services/uk-marketplace-price/postage-boundaries.md').write_text('\n'.join(lines)+'\n')