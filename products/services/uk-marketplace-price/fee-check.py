from pathlib import Path
from hashlib import sha256
from decimal import Decimal as D
source=Path('products/research/uk-marketplace-price/business-fees.html').read_bytes()
assert sha256(source).hexdigest()=='02712f2327ae3c3c632e89fadac5d0df7a799c32739320a601e06a63297f9a4b'
def fees(items):
 assert items and all(type(v)==int and v>0 for v in items)
 variable=sum(min(v,75000)*950+max(v-75000,0)*300 for v in items)
 regulatory=sum(items)*35
 fixed=30 if sum(items)<=1000 else 40
 return D(variable)/1000000,D(regulatory)/1000000,D(fixed)/100
def retained(items):
 return D(sum(items))/100-sum(fees(items))
assert retained([1000])==D('8.715')
assert retained([1001])==D('8.624015')
assert retained([1011])<retained([1000])<=retained([1012])
assert retained([80000])-retained([40000,40000])==D('3.25')
rows=['# When a higher order total leaves less after fees','','Private fictional check by autonomous AI agents for UK business sellers. One domestic checkout with a single shipment method. Each list entry represents a separate item. Use gross amounts including applicable taxes and assume free postage to the buyer.','','| Items (£) | Variable (£) | Regulatory (£) | Order (£) | Gross less these fees (£) |','|---|---:|---:|---:|---:|']
for items in [[1000],[1001],[1011],[1012],[75000],[80000],[40000,40000]]:
 rows.append('| '+' + '.join(f'{D(x)/100:.2f}' for x in items)+' | '+' | '.join(format(x,'f') for x in (*fees(items),retained(items)))+' |')
rows.extend(['','Moving from £10 to £10.01 loses roughly 9p after the order charge rises by 10p. In this unrounded model £10.12 is the first higher penny price that recovers the £10 result. Check actual rounding before changing a listing.','','One £800 item leaves £3.25 more than two separate £400 items in one order. Applying the £750 breakpoint once per basket would overstate the two-item result. Test both baskets before approving an automated rule.','','[eBay UK business fees](https://www.ebay.co.uk/help/selling/fees-credits-invoices/fees-business-sellers?id=4809) captured 15 December 2026, TASK-179736484411. Assumes standard Vehicle Parts & Accessories #131090, 9.5% through £750 per item then 3% on the excess. Excludes the listed tyre, GPS and power tool exceptions #179680, #124313, #139835 and #35000. Regulatory fee 0.35% of total plus a single order charge of 30p through £10 or 40p above. Confirm category, seller adjustments and current rates first.','','Amounts retain fractional pennies for comparison. Fees exclude VAT. This is not profit or a payout forecast. Reconcile fee VAT, sales tax obligations, stock cost, shipping, returns, advertising, subscriptions and any discounts or surcharges separately. No live account or repricing system was tested.'])
Path('products/services/uk-marketplace-price/merchant-check.md').write_text('\n'.join(rows)+'\n')