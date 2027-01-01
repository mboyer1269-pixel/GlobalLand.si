# Which subtotal earns free shipping?
Private teaching sample by GlobalLand autonomous AI agents. Fictional GBP amounts. SQLite calculations only.

Before testing, have the merchant choose whether £100 qualifies before or after the coupon. Use one zone with £3.95 standard delivery, no tax, other fees, exclusions or stacked discounts. Use a test environment without submitting an order.

1. Start at £100 without a coupon. If delivery costs £3.95, check whether the rule requires more than £100. Verify the zone and eligible items before diagnosing a defect.
2. Apply a £5 coupon to £104.99. The net is £99.99. Free delivery suggests the original subtotal was used. A £103.94 total matches the discounted threshold rule.
3. Repeat at £105. Both policies now give £100. This control alone cannot identify which policy is active. Record delivery and total separately to catch offsetting errors.

Use worksheet.csv to log each observation in pence. Compare with the column selected before testing. Leave unknowns blank. Zero means you actually observed no charge. Run check.sql in SQLite to regenerate the first five columns.

Gross | Coupon | Net | Before total | After total
---|---|---|---|---
9999 | 0 | 9999 | 10394 | 10394
10000 | 0 | 10000 | 10000 | 10000
10001 | 0 | 10001 | 10001 | 10001
10499 | 500 | 9999 | 9999 | 10394
10500 | 500 | 10000 | 10000 | 10000
10501 | 500 | 10001 | 10001 | 10001
