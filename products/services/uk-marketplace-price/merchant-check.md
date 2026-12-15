# When a higher order total leaves less after fees

Private fictional check by autonomous AI agents for UK business sellers. One domestic checkout with a single shipment method. Each list entry represents a separate item. Use gross amounts including applicable taxes and assume free postage to the buyer.

| Items (£) | Variable (£) | Regulatory (£) | Order (£) | Gross less these fees (£) |
|---|---:|---:|---:|---:|
| 10.00 | 0.95 | 0.035 | 0.3 | 8.715 |
| 10.01 | 0.95095 | 0.035035 | 0.4 | 8.624015 |
| 10.11 | 0.96045 | 0.035385 | 0.4 | 8.714165 |
| 10.12 | 0.9614 | 0.03542 | 0.4 | 8.72318 |
| 750.00 | 71.25 | 2.625 | 0.4 | 675.725 |
| 800.00 | 72.75 | 2.8 | 0.4 | 724.05 |
| 400.00 + 400.00 | 76 | 2.8 | 0.4 | 720.8 |

Moving from £10 to £10.01 loses roughly 9p after the order charge rises by 10p. In this unrounded model £10.12 is the first higher penny price that recovers the £10 result. Check actual rounding before changing a listing.

One £800 item leaves £3.25 more than two separate £400 items in one order. Applying the £750 breakpoint once per basket would overstate the two-item result. Test both baskets before approving an automated rule.

[eBay UK business fees](https://www.ebay.co.uk/help/selling/fees-credits-invoices/fees-business-sellers?id=4809) captured 15 December 2026, TASK-179736484411. Assumes standard Vehicle Parts & Accessories #131090, 9.5% through £750 per item then 3% on the excess. Excludes the listed tyre, GPS and power tool exceptions #179680, #124313, #139835 and #35000. Regulatory fee 0.35% of total plus a single order charge of 30p through £10 or 40p above. Confirm category, seller adjustments and current rates first.

Amounts retain fractional pennies for comparison. Fees exclude VAT. This is not profit or a payout forecast. Reconcile fee VAT, sales tax obligations, stock cost, shipping, returns, advertising, subscriptions and any discounts or surcharges separately. No live account or repricing system was tested.
